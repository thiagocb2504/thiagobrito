"""Gera as imagens fixas do README: o banner e os cards dos projetos.

Uso: python3 scripts/svgs.py
As cores seguem o portfólio (thiagobrito.is-a.dev): fundo quase preto e neon vermelho.
"""

from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "assets"

PAPEL, PAPEL_2 = "#0b0909", "#141010"
TINTA, TINTA_2 = "#f2ebe6", "#b9aea8"
LINHA = "#2a2222"
NEON, DESTAQUE = "#ff0000", "#ff3b3b"

SERIF = "'Instrument Serif', 'Iowan Old Style', Georgia, 'Times New Roman', serif"
SANS = "'Geist', 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
MONO = "'Geist Mono', ui-monospace, 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"


def banner() -> str:
    faiscas = []
    trajetos = [
        "M300 150 q40 -60 90 -20", "M880 120 q50 30 30 80", "M420 210 q-30 40 -80 30",
        "M760 220 q40 30 90 0", "M600 90 q30 -40 70 -30", "M520 200 q20 50 -20 70",
    ]
    for i, d in enumerate(trajetos):
        atraso = i * 0.55
        faiscas.append(
            f'<circle r="2.2" fill="{DESTAQUE}" filter="url(#brilho)" opacity="0">'
            f'<animateMotion path="{d}" dur="1.6s" begin="{atraso}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="1.6s" begin="{atraso}s" repeatCount="indefinite"/>'
            "</circle>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="Thiago Brito, desenvolvedor fullstack em Brasília">
  <title>Thiago Brito · desenvolvedor fullstack</title>
  <defs>
    <radialGradient id="luz" cx="50%" cy="55%" r="55%">
      <stop offset="0" stop-color="{NEON}" stop-opacity=".22"/>
      <stop offset="1" stop-color="{NEON}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grade" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="{LINHA}" stroke-width="1"/>
    </pattern>
    <linearGradient id="desbota" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity=".9"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="mascara-grade"><rect width="1200" height="300" fill="url(#desbota)"/></mask>
    <filter id="eletrico" x="-5%" y="-30%" width="110%" height="160%">
      <feTurbulence type="turbulence" baseFrequency="0.02 0.09" numOctaves="2" seed="3" result="ruido">
        <animate attributeName="baseFrequency" dur="0.9s" repeatCount="indefinite" calcMode="discrete"
          values="0.02 0.09;0.03 0.07;0.015 0.1;0.025 0.08;0.035 0.06;0.018 0.11"/>
      </feTurbulence>
      <feDisplacementMap in="SourceGraphic" in2="ruido" scale="7" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <filter id="brilho" x="-20%" y="-50%" width="140%" height="200%">
      <feGaussianBlur stdDeviation="6" result="b1"/>
      <feGaussianBlur in="SourceGraphic" stdDeviation="2" result="b2"/>
      <feMerge><feMergeNode in="b1"/><feMergeNode in="b2"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <style>
    .neon {{ animation: piscar 5s infinite; }}
    @keyframes piscar {{
      0%, 18%, 22%, 25%, 53%, 57%, 100% {{ opacity: 1; }}
      20%, 24%, 55% {{ opacity: .35; }}
    }}
    .cursor {{ animation: cursor 1s steps(1) infinite; }}
    @keyframes cursor {{ 50% {{ opacity: 0; }} }}
    .varredura {{ animation: varrer 6s linear infinite; }}
    @keyframes varrer {{ from {{ transform: translateY(-20px); }} to {{ transform: translateY(320px); }} }}
    .entrar {{ opacity: 0; animation: entrar .9s ease-out .3s forwards; }}
    @keyframes entrar {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
  </style>

  <rect width="1200" height="300" rx="18" fill="{PAPEL}"/>
  <rect width="1200" height="300" rx="18" fill="url(#grade)" mask="url(#mascara-grade)" opacity=".7"/>
  <rect width="1200" height="300" rx="18" fill="url(#luz)"/>
  <rect class="varredura" x="0" y="0" width="1200" height="2" fill="{DESTAQUE}" opacity=".08"/>

  <g font-family="{MONO}" font-size="14" letter-spacing="1.5">
    <text x="40" y="44" fill="{TINTA_2}"><tspan fill="{DESTAQUE}">●</tspan> ~/thiagocb2504</text>
    <text x="1160" y="44" fill="{TINTA_2}" text-anchor="end">estagiário @ cds solutions</text>
    <text x="44" y="262" fill="{TINTA_2}" opacity=".7">brasília, df · utc−3</text>
    <text x="1156" y="262" fill="{TINTA_2}" opacity=".7" text-anchor="end">thiagobrito.is-a.dev</text>
  </g>
  <g fill="none" stroke="{DESTAQUE}" stroke-width="2" opacity=".8">
    <path d="M22 70 V22 H70"/><path d="M1130 22 H1178 V70"/>
    <path d="M22 230 V278 H70"/><path d="M1130 278 H1178 V230"/>
  </g>

  <g class="entrar" font-family="{SERIF}" font-style="italic" font-size="124" text-anchor="middle">
    <text class="neon" x="600" y="178" fill="none" stroke="{NEON}" stroke-width="4" filter="url(#brilho)" opacity=".9">Thiago Brito</text>
    <text x="600" y="178" fill="none" stroke="{DESTAQUE}" stroke-width="1.6" filter="url(#eletrico)">Thiago Brito</text>
    <text x="600" y="178" fill="{TINTA}">Thiago Brito</text>
  </g>

  <g class="entrar" font-family="{MONO}" font-size="20" letter-spacing="5" fill="{TINTA_2}">
    <text x="600" y="228" text-anchor="middle">DESENVOLVEDOR FULLSTACK<tspan fill="{DESTAQUE}" class="cursor"> ▌</tspan></text>
  </g>

  {''.join(faiscas)}
</svg>
"""


PROJETOS = [
    {
        "arquivo": "pagamentos", "titulo": "Sistema de Pagamentos", "linguagem": ("Java · TypeScript", "#b07219"),
        "status": "demo no ar",
        "descricao": "PIX, cartão, boleto e PayPal com Strategy, Factory, Chain of Responsibility e Adapter. API em Spring Boot e simulador em React.",
        "chips": ["Java 21", "Spring Boot", "React", "Design Patterns"],
    },
    {
        "arquivo": "ponto-eletronico", "titulo": "Ponto Eletrônico", "linguagem": ("Java · TypeScript", "#b07219"),
        "status": "demo no ar",
        "descricao": "Ponto multiempresa com login facial no navegador, painel do RH e arquivos da Portaria 671. Spring Boot, PostgreSQL e React.",
        "chips": ["Spring Boot", "PostgreSQL", "React", "LGPD"],
    },
    {
        "arquivo": "portfolio", "titulo": "Portfólio", "linguagem": ("JavaScript", "#f1e05a"),
        "status": "no ar",
        "descricao": "Site pessoal sem framework e sem build: nome elétrico em WebGL, crachá 3D com física e versão em inglês gerada por script.",
        "chips": ["JavaScript", "WebGL", "Three.js", "GSAP"],
    },
    {
        "arquivo": "doces-da-manu", "titulo": "Doces da Manu", "linguagem": ("TypeScript", "#3178c6"),
        "status": "no ar",
        "descricao": "Site de uma confeitaria refeito em 3D: a câmera passeia pela barraca com a rolagem, do pôr do sol à noite de São João.",
        "chips": ["Next.js", "React Three Fiber", "Blender", "Playwright"],
    },
    {
        "arquivo": "perfumai", "titulo": "Perfumaí", "linguagem": ("JavaScript", "#f1e05a"),
        "status": "no ar",
        "descricao": "Perfumaria de nicho em 3D: 11 frascos modelados por código no Blender e uma borrifada em partículas que segue a rolagem.",
        "chips": ["React", "Three.js", "Blender", "GSAP"],
    },
    {
        "arquivo": "vini-vinhos", "titulo": "Vini Vinhos", "linguagem": ("JavaScript", "#f1e05a"),
        "status": "cliente real",
        "descricao": "Site e catálogo da loja de vinhos do meu pai. Ele cadastra os vinhos sozinho por um painel que eu fiz; os pedidos vão pelo WhatsApp.",
        "chips": ["JavaScript", "Apps Script", "Cloudflare"],
    },
    {
        "arquivo": "cadastro-usuario", "titulo": "Cadastro de Usuário", "linguagem": ("Java", "#b07219"),
        "status": "api no ar",
        "descricao": "API REST de CRUD em camadas, com Swagger, testes de integração e deploy com Docker no Render.",
        "chips": ["Spring Boot", "JPA", "H2", "Docker"],
    },
    {
        "arquivo": "calculadora", "titulo": "Calculadora MAC", "linguagem": ("Java", "#b07219"),
        "status": "desktop",
        "descricao": "Calculadora em Swing com a cara da do macOS. O visor se atualiza pelo padrão Observer, sem a lógica conhecer a tela.",
        "chips": ["Java", "Swing", "Observer"],
    },
]


def card(p: dict) -> str:
    largura, altura = 600, 190
    linguagem, cor = p["linguagem"]
    linhas = wrap(p["descricao"], 74)
    assert len(linhas) <= 2, f"descrição longa demais: {p['titulo']}"
    descricao = "".join(
        f'<tspan x="28" dy="{0 if i == 0 else 21}">{escape(t)}</tspan>' for i, t in enumerate(linhas)
    )

    chips, x = [], 28
    for c in p["chips"]:
        w = len(c) * 7.3 + 20
        chips.append(
            f'<rect x="{x}" y="148" width="{w:.0f}" height="24" rx="12" fill="none" stroke="{DESTAQUE}" stroke-opacity=".45"/>'
            f'<text x="{x + w / 2:.0f}" y="164" text-anchor="middle">{escape(c)}</text>'
        )
        x += w + 8

    perimetro = 2 * (largura - 2 + altura - 2)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" width="{largura}" height="{altura}" role="img" aria-label="{escape(p['titulo'])}">
  <title>{escape(p['titulo'])}</title>
  <defs>
    <linearGradient id="fundo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{PAPEL_2}"/><stop offset="1" stop-color="{PAPEL}"/>
    </linearGradient>
    <filter id="brilho" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <style>
    .raio {{ stroke-dasharray: 140 {perimetro - 140}; animation: correr 4s linear infinite; }}
    @keyframes correr {{ to {{ stroke-dashoffset: -{perimetro}; }} }}
    .pulso {{ animation: pulso 1.6s ease-in-out infinite; }}
    @keyframes pulso {{ 50% {{ opacity: .25; }} }}
  </style>
  <rect x="1" y="1" width="{largura - 2}" height="{altura - 2}" rx="14" fill="url(#fundo)" stroke="{LINHA}" stroke-width="1.5"/>
  <rect class="raio" x="1" y="1" width="{largura - 2}" height="{altura - 2}" rx="14" fill="none" stroke="{DESTAQUE}" stroke-width="2" filter="url(#brilho)"/>

  <g font-family="{MONO}" font-size="12" letter-spacing=".5">
    <circle cx="34" cy="32" r="6" fill="{cor}"/>
    <text x="48" y="36" fill="{TINTA_2}">{escape(linguagem)}</text>
    <circle class="pulso" cx="{largura - 28 - len(p['status']) * 7.3 - 12:.0f}" cy="32" r="4" fill="{DESTAQUE}"/>
    <text x="{largura - 28}" y="36" fill="{DESTAQUE}" text-anchor="end">{escape(p['status'])}</text>
  </g>
  <text x="28" y="80" font-family="{SERIF}" font-style="italic" font-size="34" fill="{TINTA}">{escape(p['titulo'])}</text>
  <text x="28" y="108" font-family="{SANS}" font-size="14.5" fill="{TINTA_2}">{descricao}</text>
  <g font-family="{MONO}" font-size="12" fill="{DESTAQUE}">{''.join(chips)}</g>
</svg>
"""


COMANDOS = ["whoami", "projetos", "experiencia", "stack", "contato"]


def comando(nome: str) -> str:
    """Botão com cara de comando; no README, cada um abre o terminal do portfólio rodando o comando."""
    texto = f"$ {nome}"
    largura, altura = len(texto) * 9 + 64, 40
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" width="{largura}" height="{altura}" role="img" aria-label="rodar {nome}">
  <style>
    .seta {{ animation: piscar 1.4s steps(1) infinite; }}
    @keyframes piscar {{ 50% {{ opacity: .2; }} }}
  </style>
  <rect x="1" y="1" width="{largura - 2}" height="{altura - 2}" rx="8" fill="{PAPEL}" stroke="{DESTAQUE}" stroke-opacity=".55" stroke-width="1.5"/>
  <g font-family="{MONO}" font-size="15">
    <text x="18" y="25.5" fill="{DESTAQUE}" textLength="{len(texto) * 9}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">$ <tspan fill="{TINTA}">{escape(nome)}</tspan></text>
    <text class="seta" x="{largura - 18}" y="25.5" fill="{DESTAQUE}" text-anchor="end">↵</text>
  </g>
</svg>
"""


def main() -> None:
    (ASSETS / "comandos").mkdir(parents=True, exist_ok=True)
    for nome in COMANDOS:
        (ASSETS / "comandos" / f"{nome}.svg").write_text(comando(nome), encoding="utf-8")
    (ASSETS / "cards").mkdir(parents=True, exist_ok=True)
    (ASSETS / "banner.svg").write_text(banner(), encoding="utf-8")
    for p in PROJETOS:
        (ASSETS / "cards" / f"{p['arquivo']}.svg").write_text(card(p), encoding="utf-8")
    print("banner.svg e", len(PROJETOS), "cards gerados em", ASSETS)


if __name__ == "__main__":
    main()
