"""Desenha o banner e os botões do README. Só precisa rodar de novo se o desenho mudar.

O retrato sai do mapa de luz do site: cada linha engorda onde a foto é clara. Precisa do Pillow.
Uso: python3 scripts/banner.py
"""
from PIL import Image

from estilo import APOIO, ASSETS, BORDA, FUNDO, LIMA, RETICULA, TEXTO, fontes, salvar

L, A = 1280, 560
ESCALA, ROSTO_X, TOPO, RAIO = 1.16, 0.77, -0.085, 138
FACE_X, FACE_Y = 0.445, 0.385  # centro do rosto no mapa

mapa = Image.open(ASSETS / "retrato-mapa.webp").convert("L")
px = mapa.load()
cx, cy = ROSTO_X * L, (TOPO + FACE_Y * ESCALA) * A


def luz(x: float, y: float) -> float:
    k = A * ESCALA / mapa.height
    u = (x - cx) / k + FACE_X * mapa.width
    v = (y - TOPO * A) / k
    if v < 0 or v >= mapa.height - 1:
        return 0
    u = min(max(u, 0), mapa.width - 2)
    i, j = int(u), int(v)
    fx, fy = u - i, v - j
    return ((px[i, j] * (1 - fx) + px[i + 1, j] * fx) * (1 - fy) + (px[i, j + 1] * (1 - fx) + px[i + 1, j + 1] * fx) * fy) / 255


def linhas(passo: float, gama: float, x0: float, x1: float, y0: float, y1: float, dx: float) -> list[str]:
    saida, y = [], y0 + passo / 2
    while y < y1:
        xs = [x0 + i * dx for i in range(int((x1 - x0) / dx) + 2)]
        meia = [luz(x, y) ** gama * passo * 0.46 for x in xs]
        cima = " ".join(f"{x:.0f} {y - m:.1f}" for x, m in zip(xs, meia))
        baixo = " ".join(f"{x:.0f} {y + m:.1f}" for x, m in zip(reversed(xs), reversed(meia)))
        saida.append(f"M{cima} {baixo}Z")
        y += passo
    return saida


def banner() -> None:
    margem, base = 48, 452
    colunas = "".join(f'<path d="M{margem + i * (L - 2 * margem) / 12:.0f} 0V{base}"/>' for i in range(13))
    grossas = "".join(
        f'<path class="l" style="animation-delay:{i / 60 * .7 + i % 2 * .12:.2f}s" d="{d}"/>'
        for i, d in enumerate(linhas(9, 1, 380, L, 0, base, 6))
    )
    finas = "".join(linhas(3.5, 0.62, cx - RAIO, cx + RAIO, cy - RAIO, cy + RAIO, 3))
    regua = "".join(f"M0 {y}H{14 if y % 90 == 0 else 7}" for y in range(18, base, 18))
    cruzes = "".join(f"M{x - 7} {base}h14M{x} {base - 7}v14" for x in (margem, 344, 640, 936, L - margem))
    painel = "".join(
        f'<path d="M344 {40 + i * 34}h284" stroke="{BORDA}"/><text x="356" y="{62 + i * 34}" fill="{APOIO}">{a}</text><text x="430" y="{62 + i * 34}" fill="{TEXTO}">{b}</text>'
        for i, (a, b) in enumerate([("Local", "Brasília, DF"), ("Coord.", "15.7939° S 47.8828° W"), ("Hoje", "CDS Solutions")])
    )
    estilo = fontes("Grotesk", "Plex") + (
        ".l{animation:abre 1.4s cubic-bezier(.2,.8,.2,1) both}@keyframes abre{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}"
        ".s{animation:sobe .9s cubic-bezier(.2,.8,.2,1) both}@keyframes sobe{from{transform:translateY(110%)}}"
        ".o{animation:surge .7s .9s ease-out both}@keyframes surge{from{opacity:0}}"
        ".p{animation:pulsa 2.8s infinite}@keyframes pulsa{50%{opacity:.35}}"
    )
    corpo = f"""<defs><linearGradient id="f" x1="380" x2="800" gradientUnits="userSpaceOnUse"><stop stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>
<mask id="k" maskUnits="userSpaceOnUse" x="0" y="0" width="{L}" height="{A}"><rect width="{L}" height="{A}" fill="url(#f)"/></mask>
<clipPath id="c"><circle cx="{cx}" cy="{cy}" r="{RAIO}"/></clipPath>
<clipPath id="t1"><rect y="140" width="{L}" height="152"/></clipPath><clipPath id="t2"><rect y="292" width="{L}" height="152"/></clipPath></defs>
<rect width="{L}" height="{A}" fill="{FUNDO}"/><g stroke="{BORDA}">{colunas}</g><path d="{regua}" stroke="{APOIO}"/>
<g mask="url(#k)" fill="{RETICULA}">{grossas}</g>
<g class="o"><path d="M0 {cy:.0f}H{cx - RAIO:.0f}M{cx + RAIO:.0f} {cy:.0f}H{L}M{cx:.0f} 0V{cy - RAIO:.0f}M{cx:.0f} {cy + RAIO:.0f}V{base}" stroke="{LIMA}" opacity=".6"/>
<circle cx="{cx}" cy="{cy}" r="{RAIO}" fill="{FUNDO}" stroke="{LIMA}" stroke-width="1.5"/><path clip-path="url(#c)" fill="{TEXTO}" d="{finas}"/></g>
<rect x="334" y="32" width="304" height="112" fill="{FUNDO}"/><g class="m" font-size="15">
<text x="{margem}" y="56" fill="{TEXTO}">Software Developer /</text><text x="{margem}" y="77" fill="{TEXTO}">Digital Creator</text>{painel}<path d="M344 142h284" stroke="{BORDA}"/></g>
<g class="g" font-weight="700" font-size="186" letter-spacing="-9" fill="{TEXTO}">
<g clip-path="url(#t1)"><text class="s" x="{margem - 6}" y="284">THIAGO</text></g>
<g clip-path="url(#t2)"><text class="s" style="animation-delay:.12s" x="{L - margem - 50}" y="436" text-anchor="end">BRITO</text></g></g>
<circle class="o" cx="{L - margem - 20}" cy="416" r="19" fill="{LIMA}"/>
<rect y="{base}" width="{L}" height="{A - base}" fill="{FUNDO}"/><path d="M0 {base}H{L}" stroke="{TEXTO}" stroke-opacity=".4"/><path d="{cruzes}" stroke="{TEXTO}"/>
<g class="g" font-size="24" fill="{TEXTO}"><text x="{margem}" y="502">Desenvolvendo soluções digitais através de tecnologia,</text><text x="{margem}" y="533">criatividade e pensamento estratégico.</text></g>
<text class="m" x="{L - margem}" y="518" text-anchor="end" font-size="17" fill="{TEXTO}">thiagobrito.is-a.dev <tspan fill="{LIMA}">↗</tspan></text>"""
    salvar("banner.svg", L, A, "Thiago Brito, desenvolvedor de software em Brasília", estilo, corpo)


def botao(nome: str, texto: str, cheio: bool = False) -> None:
    largura = round(len(texto) * 10.2 + 66)
    cor, fundo, traco = (FUNDO, LIMA, LIMA) if cheio else (TEXTO, FUNDO, "#3c3c3b")
    corpo = (
        f'<rect x=".5" y=".5" width="{largura - 1}" height="47" fill="{fundo}" stroke="{traco}"/>'
        f'<text class="g" x="18" y="30" font-size="17" font-weight="500" fill="{cor}">{texto}</text>'
        f'<path d="M{largura - 29} 29l10-10m-8 0h8v8" fill="none" stroke="{cor if cheio else LIMA}" stroke-width="1.75"/>'
    )
    salvar(f"{nome}.svg", largura, 48, texto, fontes("Grotesk"), corpo)


if __name__ == "__main__":
    banner()
    botao("botao-portfolio", "Portfólio", cheio=True)
    botao("botao-curriculo", "Currículo")
    botao("botao-linkedin", "LinkedIn")
    botao("botao-email", "E-mail")
