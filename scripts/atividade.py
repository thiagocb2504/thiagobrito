"""Desenha a atividade do GitHub no mesmo traço do retrato: cada linha é um dia da semana e engorda onde houve mais contribuições.

Roda duas vezes por dia no GitHub Actions (.github/workflows/atividade.yml). Local: GITHUB_TOKEN=... python3 scripts/atividade.py
"""
import json
import os
import urllib.request
from datetime import date, datetime, timedelta, timezone
from xml.sax.saxutils import escape

from estilo import APOIO, BORDA, FUNDO, LIMA, TEXTO, fontes, salvar

USUARIO = "thiagocb2504"
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
BRASILIA = timezone(timedelta(hours=-3))
L, X0, X1, Y0, PASSO = 1280, 118, 1232, 150, 30

CONSULTA = """query($u:String!){user(login:$u){
 contributionsCollection{contributionCalendar{totalContributions weeks{firstDay contributionDays{weekday contributionCount}}}}
 repositories(first:30,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER,orderBy:{field:PUSHED_AT,direction:DESC}){nodes{name
  defaultBranchRef{target{... on Commit{history(first:4){nodes{messageHeadline committedDate author{user{login}}}}}}}}}}}"""


def buscar() -> dict:
    pedido = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": CONSULTA, "variables": {"u": USUARIO}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
    )
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        dados = json.load(resposta)
    if dados.get("errors"):
        raise SystemExit(dados["errors"])
    return dados["data"]["user"]


def linha(valores: list[float], y: float) -> str:
    """Contorno suave: a espessura passa de uma semana para a outra sem degrau."""
    passo = (X1 - X0) / (len(valores) - 1)
    pontos = []
    for i, (a, b) in enumerate(zip(valores, valores[1:] + valores[-1:])):
        for k in range(4 if i < len(valores) - 1 else 1):
            t = k / 4
            t = t * t * (3 - 2 * t)
            pontos.append((X0 + (i + k / 4) * passo, 0.7 + (a + (b - a) * t) * PASSO * 0.42))
    cima = " ".join(f"{x:.1f} {y - m:.1f}" for x, m in pontos)
    baixo = " ".join(f"{x:.1f} {y + m:.1f}" for x, m in reversed(pontos))
    return f"M{cima} {baixo}Z"


def main() -> None:
    usuario = buscar()
    calendario = usuario["contributionsCollection"]["contributionCalendar"]
    semanas = calendario["weeks"]
    dias = [[0] * len(semanas) for _ in range(7)]
    for i, semana in enumerate(semanas):
        for dia in semana["contributionDays"]:
            dias[dia["weekday"]][i] = dia["contributionCount"]
    # um dia fora da curva não pode apagar os outros: o teto é o percentil 95 dos dias com atividade
    ativos = sorted(c for d in dias for c in d if c) or [1]
    teto = ativos[int((len(ativos) - 1) * 0.95)]
    altura_grafico = Y0 + 7 * PASSO

    desenho = "".join(
        f'<path class="l" style="animation-delay:{i * .09:.2f}s" d="{linha([min(1, c / teto) ** .5 for c in d], Y0 + PASSO / 2 + i * PASSO)}"/>'
        for i, d in enumerate(dias)
    )
    nomes = "".join(f'<text x="48" y="{Y0 + PASSO / 2 + i * PASSO + 5}">{n}</text>' for i, n in enumerate("dom seg ter qua qui sex sáb".split()))
    passo, anterior, rotulos = (X1 - X0) / (len(semanas) - 1), None, []
    for i, semana in enumerate(semanas):
        mes = date.fromisoformat(semana["firstDay"]).month
        if mes != anterior and anterior is not None and i < len(semanas) - 2:
            rotulos.append(f'<path d="M{X0 + i * passo:.1f} {Y0 - 8}V{altura_grafico + 6}" stroke="{BORDA}"/><text x="{X0 + i * passo + 6:.1f}" y="{altura_grafico + 22}">{MESES[mes - 1]}</text>')
        anterior = mes

    commits = []
    for repo in usuario["repositories"]["nodes"]:
        ramo = repo["defaultBranchRef"]
        if repo["name"] == USUARIO or not ramo:  # este repositório só tem commits do próprio perfil
            continue
        for c in ramo["target"]["history"]["nodes"]:
            if (c["author"]["user"] or {}).get("login") == USUARIO:
                quando = datetime.fromisoformat(c["committedDate"].replace("Z", "+00:00")).astimezone(BRASILIA)
                commits.append((quando, repo["name"], c["messageHeadline"]))
    commits.sort(reverse=True)
    y = altura_grafico + 84
    lista = [f'<text class="m" x="48" y="{y - 14}" font-size="16" fill="{APOIO}">Últimos commits</text>']
    for quando, repo, mensagem in commits[:4]:
        curta = mensagem if len(mensagem) <= 74 else mensagem[:73].rstrip() + "…"
        lista.append(
            f'<path d="M48 {y}H1232" stroke="{BORDA}"/><text class="m" x="48" y="{y + 31}" font-size="16" fill="{APOIO}">{quando.day:02d} {MESES[quando.month - 1]}</text>'
            f'<text class="g" x="{X0 + 22}" y="{y + 32}" font-size="19" font-weight="500" fill="{TEXTO}">{escape(repo)}</text>'
            f'<text class="g" x="470" y="{y + 32}" font-size="18" fill="{APOIO}">{escape(curta)}</text>'
        )
        y += 48
    estilo = fontes("Grotesk", "Plex") + ".l{animation:abre 1.6s cubic-bezier(.2,.8,.2,1) both}@keyframes abre{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}"
    total = f"{calendario['totalContributions']:,}".replace(",", ".")
    altura = y + 28
    corpo = (
        f'<rect width="{L}" height="{altura}" fill="{FUNDO}"/>'
        f'<text class="g" x="46" y="98" font-size="72" font-weight="700" letter-spacing="-3" fill="{TEXTO}">{total}<tspan fill="{LIMA}">.</tspan></text>'
        f'<text class="m" x="1232" y="96" font-size="16" text-anchor="end" fill="{APOIO}">contribuições nos últimos 12 meses</text>'
        f'<g class="m" font-size="14" fill="{APOIO}">{nomes}{"".join(rotulos)}</g><g fill="{LIMA}">{desenho}</g>{"".join(lista)}'
    )
    salvar("atividade.svg", L, altura, f"{total} contribuições no GitHub nos últimos 12 meses", estilo, corpo)


if __name__ == "__main__":
    main()
