"""Campo Minado jogado pelo README.

Cada casa do tabuleiro é um link que abre uma issue com o título "campo-minado|abrir|C4".
O workflow .github/workflows/campo-minado.yml chama este script com o título e o usuário da issue,
salva o novo estado, atualiza o README e responde a issue.

Uso:
    TITULO="campo-minado|abrir|C4" USUARIO="fulano" python3 scripts/campo_minado.py jogar
    python3 scripts/campo_minado.py desenhar     # só redesenha o README a partir do estado
"""

import json
import os
import random
import re
import sys
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
ESTADO = RAIZ / "campo-minado" / "estado.json"
README = RAIZ / "campo-minado" / "README.md"
RESPOSTA = RAIZ / "campo-minado" / "resposta.md"

REPO = "thiagocb2504/thiagocb2504"
LINHAS, COLUNAS, MINAS = 8, 8, 10
LETRAS = "ABCDEFGH"[:COLUNAS]
INICIO, FIM = "<!-- CAMPO-MINADO:INICIO -->", "<!-- CAMPO-MINADO:FIM -->"
JOGADA = re.compile(rf"^\s*campo-minado\|abrir\|([{LETRAS}])([1-{LINHAS}])\s*$", re.IGNORECASE)
LOGIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")

FECHADA, ABERTA, MINA, EXPLOSAO, BANDEIRA = "🟥", "▫️", "💣", "💥", "🚩"
NUMEROS = ["", "1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣"]


def estado_novo(partida: int = 1, placar: dict | None = None, jogadas: list | None = None) -> dict:
    return {
        "partida": partida, "status": "novo", "minas": [], "abertas": [], "explosao": None,
        "jogadas": jogadas or [], "placar": placar or {"vitorias": 0, "derrotas": 0},
    }


def carregar() -> dict:
    if ESTADO.exists():
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    return estado_novo()


def salvar(e: dict) -> None:
    ESTADO.parent.mkdir(parents=True, exist_ok=True)
    ESTADO.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def vizinhos(l: int, c: int):
    for dl in (-1, 0, 1):
        for dc in (-1, 0, 1):
            nl, nc = l + dl, c + dc
            if (dl or dc) and 0 <= nl < LINHAS and 0 <= nc < COLUNAS:
                yield nl, nc


def contar(e: dict, l: int, c: int) -> int:
    minas = {tuple(m) for m in e["minas"]}
    return sum((v in minas) for v in vizinhos(l, c))


def sortear_minas(l: int, c: int) -> list:
    """A primeira jogada nunca explode: a casa clicada e as vizinhas ficam sem mina."""
    proibidas = {(l, c), *vizinhos(l, c)}
    livres = [(i, j) for i in range(LINHAS) for j in range(COLUNAS) if (i, j) not in proibidas]
    return [list(p) for p in random.SystemRandom().sample(livres, MINAS)]


def abrir(e: dict, l: int, c: int) -> None:
    minas = {tuple(m) for m in e["minas"]}
    abertas = {tuple(a) for a in e["abertas"]}
    fila = deque([(l, c)])
    while fila:
        atual = fila.popleft()
        if atual in abertas or atual in minas:
            continue
        abertas.add(atual)
        if contar(e, *atual) == 0:
            fila.extend(v for v in vizinhos(*atual) if v not in abertas)
    e["abertas"] = sorted(list(a) for a in abertas)


def nome_casa(l: int, c: int) -> str:
    return f"{LETRAS[c]}{l + 1}"


def jogar(titulo: str, usuario: str) -> str:
    m = JOGADA.match(titulo or "")
    if not m or not LOGIN.match(usuario or ""):
        return ("Não entendi essa jogada. 🤔\n\nVolte ao [tabuleiro](https://github.com/thiagocb2504/thiagocb2504/tree/main/campo-minado) "
                "e clique numa casa do tabuleiro do Campo Minado.")

    c, l = LETRAS.index(m.group(1).upper()), int(m.group(2)) - 1
    casa = nome_casa(l, c)
    e = carregar()

    if e["status"] in ("ganhou", "perdeu"):
        e = estado_novo(e["partida"] + 1, e["placar"], e["jogadas"])
    if e["status"] == "novo":
        e["minas"] = sortear_minas(l, c)
        e["status"] = "jogando"

    if [l, c] in e["abertas"]:
        return f"A casa **{casa}** já estava aberta. Escolha outra lá no [tabuleiro](https://github.com/thiagocb2504/thiagocb2504/tree/main/campo-minado)! 🙂"

    e["jogadas"] = ([{"usuario": usuario, "casa": casa,
                      "quando": datetime.now(timezone.utc).isoformat(timespec="seconds")}] + e["jogadas"])[:5]

    if [l, c] in e["minas"]:
        e["status"], e["explosao"] = "perdeu", [l, c]
        e["placar"]["derrotas"] += 1
        resposta = (f"💥 **Boom!** Tinha uma mina em **{casa}**. A partida #{e['partida']} acabou.\n\n"
                    "Quer revanche? Clique em qualquer casa no [tabuleiro](https://github.com/thiagocb2504/thiagocb2504/tree/main/campo-minado) "
                    "para começar outra.")
    else:
        abrir(e, l, c)
        if len(e["abertas"]) == LINHAS * COLUNAS - MINAS:
            e["status"] = "ganhou"
            e["placar"]["vitorias"] += 1
            resposta = (f"🏆 **Você venceu a partida #{e['partida']}!** A jogada em **{casa}** abriu a última casa livre.\n\n"
                        "Veja como ficou no [tabuleiro](https://github.com/thiagocb2504/thiagocb2504/tree/main/campo-minado).")
        else:
            faltam = LINHAS * COLUNAS - MINAS - len(e["abertas"])
            resposta = (f"✅ Você abriu **{casa}**. Ainda faltam {faltam} casas livres.\n\n"
                        "Sua jogada já está no [tabuleiro](https://github.com/thiagocb2504/thiagocb2504/tree/main/campo-minado). "
                        "Pode fazer a próxima jogada!")

    salvar(e)
    desenhar(e)
    return resposta + "\n\n<sub>Esta issue foi fechada automaticamente. Obrigado por jogar!</sub>"


def link_jogada(l: int, c: int) -> str:
    titulo = quote(f"campo-minado|abrir|{nome_casa(l, c)}")
    corpo = quote("Só clicar em **Create** (ou *Submit new issue*). Em uns 30 segundos o tabuleiro "
                  "se atualiza sozinho e eu respondo aqui. Não precisa escrever nada!")
    return f"https://github.com/{REPO}/issues/new?title={titulo}&body={corpo}"


def celula(e: dict, l: int, c: int) -> str:
    fim = e["status"] in ("ganhou", "perdeu")
    eh_mina = [l, c] in e["minas"]
    if e["explosao"] == [l, c]:
        return EXPLOSAO
    if fim and eh_mina:
        return BANDEIRA if e["status"] == "ganhou" else MINA
    if [l, c] in e["abertas"]:
        n = contar(e, l, c)
        return NUMEROS[n] if n else ABERTA
    return f"[{FECHADA}]({link_jogada(l, c)})"


def secao(e: dict) -> str:
    livres = LINHAS * COLUNAS - MINAS
    if e["status"] == "perdeu":
        topo = f"💥 **A partida #{e['partida']} explodiu!** Clique em qualquer casa para começar a #{e['partida'] + 1}."
    elif e["status"] == "ganhou":
        topo = f"🏆 **A partida #{e['partida']} foi vencida!** Clique em qualquer casa para começar a #{e['partida'] + 1}."
    else:
        topo = (f"**Partida #{e['partida']}** · {livres - len(e['abertas'])} casas livres para abrir · "
                f"{MINAS} minas escondidas")

    cabecalho = "| |" + "|".join(f" **{x}** " for x in LETRAS) + "|"
    alinhamento = "|:-:|" + "|".join(":-:" for _ in LETRAS) + "|"
    linhas = [f"| **{l + 1}** |" + "|".join(f" {celula(e, l, c)} " for c in range(COLUNAS)) + "|"
              for l in range(LINHAS)]

    jogadas = " · ".join(f"[@{j['usuario']}](https://github.com/{j['usuario']}) abriu **{j['casa']}**"
                         for j in e["jogadas"]) or "ninguém jogou ainda. Seja a primeira pessoa!"
    placar = e["placar"]

    return "\n".join([
        INICIO,
        '<div align="center">',
        "",
        topo,
        "",
        cabecalho, alinhamento, *linhas,
        "",
        f"<sub>Últimas jogadas: {jogadas}</sub><br/>",
        f"<sub>Placar de quem passou por aqui: 🏆 {placar['vitorias']} vitórias · 💥 {placar['derrotas']} derrotas</sub>",
        "",
        "</div>",
        FIM,
    ])


def desenhar(e: dict) -> None:
    texto = README.read_text(encoding="utf-8")
    padrao = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIM), re.S)
    if not padrao.search(texto):
        raise SystemExit("marcadores do Campo Minado não encontrados no README")
    README.write_text(padrao.sub(lambda _: secao(e), texto), encoding="utf-8")


def main() -> None:
    acao = sys.argv[1] if len(sys.argv) > 1 else "desenhar"
    if acao == "jogar":
        resposta = jogar(os.environ.get("TITULO", ""), os.environ.get("USUARIO", ""))
        RESPOSTA.write_text(resposta + "\n", encoding="utf-8")
        print(resposta)
    else:
        e = carregar()
        salvar(e)
        desenhar(e)
        print("README redesenhado")


if __name__ == "__main__":
    main()
