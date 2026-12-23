"""Cores, fontes e utilidades dos desenhos do perfil: a mesma identidade de https://thiagobrito.is-a.dev"""
import base64
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "assets"
FUNDO, TEXTO, APOIO, APAGADO, LIMA, RETICULA = "#101010", "#f2f2ef", "#858585", "#555555", "#c5f467", "#6c6c69"
BORDA = "rgba(242,242,239,.14)"


def fontes(*nomes: str) -> str:
    """As fontes vão dentro do SVG: numa imagem do README nada pode vir de fora."""
    arquivos = {"Grotesk": ("space-grotesk", "300 700"), "Plex": ("ibm-plex-mono", "400")}
    regras = []
    for nome in nomes:
        arquivo, peso = arquivos[nome]
        dados = base64.b64encode((ASSETS / "fontes" / f"{arquivo}.woff2").read_bytes()).decode()
        regras.append(f"@font-face{{font-family:{nome};font-weight:{peso};src:url(data:font/woff2;base64,{dados}) format('woff2')}}")
    return "".join(regras) + ".g{font-family:Grotesk,Arial,sans-serif}.m{font-family:Plex,ui-monospace,monospace}"


PARADO = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def salvar(nome: str, largura: int, altura: int, titulo: str, estilo: str, corpo: str) -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" width="{largura}" height="{altura}" role="img">'
        f"<title>{titulo}</title><style>{estilo}{PARADO}</style>{corpo}</svg>\n"
    )
    (ASSETS / nome).write_text(svg, encoding="utf-8")
    print(nome, f"{len(svg) / 1024:.0f} KB")
