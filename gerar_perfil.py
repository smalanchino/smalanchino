"""
Gera as imagens (SVG) do perfil do GitHub da Sara.

Como usar:
    python gerar_perfil.py

Ele cria a pasta "profile/" com 4 arquivos .svg.
Para mudar um texto, edite só o dicionário DADOS logo abaixo e rode de novo.
"""
from html import escape
from pathlib import Path

# =====================================================================
# 1) SEUS DADOS — é só aqui que você mexe no dia a dia
# =====================================================================
DADOS = {
    "usuario": "smalanchino",
    "nome": "Sara",
    "sobrenome": "Malanchino",
    "subtitulo": "Graduanda em Análise e Desenvolvimento de Sistemas",
    "frase": "criando máquinas virtuais no Linux",
    "tags": ["LINUX", "BANCO DE DADOS", "AWS", "PYTHON"],

    # linhas da "janela de código" do header (chave, valor)
    "codigo": [
        ("curso", '"ADS · 3º semestre"'),
        ("agora", '"Assistente de projetos"'),
        ("estudando", '["Linux", "VMs", "AWS"]'),
        ("evoluindo", "True"),
    ],

    # cartão do "whoami"
    "sobre": (
        "Graduanda em Análise e Desenvolvimento de Sistemas, em constante evolução "
        "e aprendizado. Tenho curiosidade pelo que roda por trás das telas, como "
        "servidores, máquinas virtuais e bancos de dados, e gosto de transformar "
        "cada conceito novo em prática."
    ),
    "linhas": [
        ("AGORA", "Assistente de projetos"),
        ("ESTUDO", "Análise e Desenvolvimento de Sistemas · 3º semestre"),
        ("CONSTRUINDO", "Projetos em Linux no bootcamp da DIO"),
        ("APRENDENDO", "Máquinas virtuais, bancos de dados e AWS"),
        ("IDIOMAS", "Português nativo · Inglês básico"),
    ],
}

# =====================================================================
# 2) CORES E FONTES — a paleta inteira fica aqui
# =====================================================================
FUNDO = "#0d0b14"         # quase preto, puxado pro roxo
PAINEL = "#14111d"        # fundo dos cartões
BORDA = "#2a2438"
TEXTO = "#ece8f5"
APAGADO = "#8a83a0"       # texto secundário
ESCURO = "#57516a"        # texto bem discreto

ROXO = "#8b5cf6"
ROXO_CLARO = "#c4b5fd"
VERMELHO = "#ef4444"
VERMELHO_CLARO = "#ff6b6b"

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


# =====================================================================
# 3) FUNÇÕES DE APOIO
# =====================================================================
def esc(texto):
    """Troca < > & " por códigos seguros — senão o SVG quebra."""
    return escape(str(texto), quote=True)


def montar_svg(largura, altura, conteudo, descricao, css=""):
    """Coloca o conteúdo dentro da 'moldura' <svg> que todo arquivo precisa."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
        f'viewBox="0 0 {largura} {altura}" role="img" aria-label="{esc(descricao)}">'
        f"<title>{esc(descricao)}</title>"
        f"<style>"
        f"text{{font-family:{SANS}}} .mono{{font-family:{MONO}}}"
        # animação de piscar (cursor e bolinha "online")
        f"@keyframes piscar{{50%{{opacity:0}}}} .piscar{{animation:piscar 1s steps(1) infinite}}"
        f"{css}"
        f"</style>{conteudo}</svg>"
    )


def largura_mono(texto, tamanho, espaco=0):
    """Fonte monoespaçada: toda letra tem ~0,61 do tamanho. Dá pra calcular a largura."""
    return len(texto) * (tamanho * 0.61 + espaco)


def quebrar_linhas(texto, max_letras):
    """Divide um parágrafo em linhas de até `max_letras` caracteres."""
    linhas, atual = [], ""
    for palavra in texto.split():
        if len(atual) + len(palavra) + 1 > max_letras and atual:
            linhas.append(atual)
            atual = palavra
        else:
            atual = f"{atual} {palavra}".strip()
    linhas.append(atual)
    return linhas


# =====================================================================
# 4) HEADER
# =====================================================================
def header():
    L, A = 900, 280

    # --- <defs>: coisas que a gente define uma vez e usa depois (degradês, padrões) ---
    defs = f"""
    <defs>
      <radialGradient id="brilhoRoxo" cx="0.15" cy="0" r="0.7">
        <stop offset="0" stop-color="{ROXO}" stop-opacity="0.35"/>
        <stop offset="1" stop-color="{ROXO}" stop-opacity="0"/>
      </radialGradient>
      <radialGradient id="brilhoVermelho" cx="0.95" cy="1" r="0.6">
        <stop offset="0" stop-color="{VERMELHO}" stop-opacity="0.22"/>
        <stop offset="1" stop-color="{VERMELHO}" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="degradeNome" x1="0" x2="1">
        <stop offset="0" stop-color="{ROXO_CLARO}"/>
        <stop offset="1" stop-color="{ROXO}"/>
      </linearGradient>
      <pattern id="pontinhos" width="22" height="22" patternUnits="userSpaceOnUse">
        <circle cx="2" cy="2" r="1" fill="#ffffff" fill-opacity="0.05"/>
      </pattern>
      <clipPath id="cantos"><rect width="{L}" height="{A}" rx="14"/></clipPath>
      <clipPath id="digitando">
        <rect x="58" y="172" height="26" width="0">
          <animate attributeName="width" values="0;340;340;0" keyTimes="0;0.35;0.85;1"
                   dur="6s" repeatCount="indefinite"/>
        </rect>
      </clipPath>
    </defs>"""

    # --- lado esquerdo: textos ---
    tags = "  ·  ".join(DADOS["tags"])
    esquerda = f"""
    <circle cx="44" cy="40" r="4" fill="#4ade80" class="piscar"/>
    <text x="56" y="44" class="mono" font-size="12" fill="{APAGADO}">~/{esc(DADOS['usuario'])}  ·  online</text>

    <text x="38" y="118" font-size="58" font-weight="800" letter-spacing="-2">
      <tspan fill="#ffffff">{esc(DADOS['nome'])}</tspan>
      <tspan fill="url(#degradeNome)">{esc(DADOS['sobrenome'])}</tspan>
    </text>

    <rect x="40" y="134" width="120" height="4" rx="2" fill="{ROXO}"/>
    <rect x="166" y="134" width="34" height="4" rx="2" fill="{VERMELHO}"/>

    <text x="40" y="164" class="mono" font-size="10.5" fill="{ROXO_CLARO}" letter-spacing="1.8">{esc(DADOS['subtitulo'].upper())}</text>

    <text x="40" y="192" class="mono" font-size="15" font-weight="700" fill="{VERMELHO}">›</text>
    <text x="62" y="192" class="mono" font-size="15" fill="{TEXTO}" clip-path="url(#digitando)">{esc(DADOS['frase'])}</text>

    <text x="40" y="236" class="mono" font-size="10" fill="{ESCURO}" letter-spacing="2.5">{esc(tags)}</text>"""

    # --- lado direito: janela de código ---
    jx, jy, jl = 530, 52, 345          # posição e largura da janela
    linhas_codigo = [f'<tspan fill="{VERMELHO_CLARO}">sara</tspan><tspan fill="{APAGADO}"> = {{</tspan>']
    for i, (chave, valor) in enumerate(DADOS["codigo"]):
        virgula = ","
        linhas_codigo.append(
            f'<tspan fill="{APAGADO}">    </tspan>'
            f'<tspan fill="{ROXO_CLARO}">"{esc(chave)}"</tspan>'
            f'<tspan fill="{APAGADO}">: </tspan>'
            f'<tspan fill="{TEXTO}">{esc(valor)}</tspan>'
            f'<tspan fill="{APAGADO}">{virgula}</tspan>'
        )
    linhas_codigo.append(f'<tspan fill="{APAGADO}">}}</tspan>')

    altura_janela = 50 + len(linhas_codigo) * 22
    janela = f"""
    <rect x="{jx}" y="{jy}" width="{jl}" height="{altura_janela}" rx="10" fill="#0a0810" fill-opacity="0.85" stroke="{BORDA}"/>
    <rect x="{jx}" y="{jy}" width="{jl}" height="30" rx="10" fill="#16121f"/>
    <rect x="{jx}" y="{jy + 20}" width="{jl}" height="10" fill="#16121f"/>
    <circle cx="{jx + 18}" cy="{jy + 15}" r="5" fill="#ff5f57"/>
    <circle cx="{jx + 34}" cy="{jy + 15}" r="5" fill="#febc2e"/>
    <circle cx="{jx + 50}" cy="{jy + 15}" r="5" fill="#28c840"/>
    <text x="{jx + jl / 2}" y="{jy + 19}" text-anchor="middle" class="mono" font-size="11" fill="{APAGADO}">sara.py</text>"""
    for n, linha in enumerate(linhas_codigo):
        y = jy + 54 + n * 22
        janela += (
            f'<text x="{jx + 16}" y="{y}" class="mono" font-size="11" fill="{ESCURO}">{n + 1}</text>'
            f'<text x="{jx + 36}" y="{y}" class="mono" font-size="11.5" xml:space="preserve">{linha}</text>'
        )

    conteudo = f"""{defs}
    <g clip-path="url(#cantos)">
      <rect width="{L}" height="{A}" fill="{FUNDO}"/>
      <rect width="{L}" height="{A}" fill="url(#pontinhos)"/>
      <rect width="{L}" height="{A}" fill="url(#brilhoRoxo)"/>
      <rect width="{L}" height="{A}" fill="url(#brilhoVermelho)"/>
      {esquerda}
      {janela}
    </g>
    <rect x="0.5" y="0.5" width="{L - 1}" height="{A - 1}" rx="14" fill="none" stroke="{BORDA}"/>"""

    return montar_svg(L, A, conteudo, f"{DADOS['nome']} {DADOS['sobrenome']} — {DADOS['subtitulo']}")


# =====================================================================
# 5) BOTÃO (LinkedIn, Currículo...)
# =====================================================================
def botao(texto, cor_fundo, cor_texto):
    texto = texto.upper()
    L = int(largura_mono(texto, 12, 2.5) + 44)
    conteudo = f"""
    <rect width="{L}" height="40" rx="4" fill="{cor_fundo}"/>
    <text x="{L / 2}" y="25" text-anchor="middle" class="mono" font-size="12" font-weight="700"
          fill="{cor_texto}" letter-spacing="2.5">{esc(texto)}</text>"""
    return montar_svg(L, 40, conteudo, texto)


# =====================================================================
# 6) BARRA "sara@github:~$ whoami"
# =====================================================================
def titulo_whoami():
    L, A = 900, 52
    prompt = f"{DADOS['usuario']}@github"
    x_cmd = 60 + largura_mono(prompt + ":~$ ", 14)
    x_cursor = x_cmd + largura_mono("whoami ", 14)
    conteudo = f"""
    <rect x="0.5" y="0.5" width="{L - 1}" height="{A - 1}" rx="10" fill="{PAINEL}" stroke="{BORDA}"/>
    <rect x="0" y="12" width="4" height="28" rx="2" fill="{ROXO}"/>
    <text x="22" y="31" class="mono" font-size="13" font-weight="700" fill="{ROXO}">01</text>
    <text x="60" y="31" class="mono" font-size="14">
      <tspan fill="{VERMELHO_CLARO}">{esc(prompt)}</tspan><tspan fill="{APAGADO}">:~$ </tspan><tspan fill="{TEXTO}" font-weight="700">whoami</tspan>
    </text>
    <rect x="{x_cursor:.0f}" y="18" width="9" height="17" fill="{ROXO}" class="piscar"/>
    <text x="{L - 24}" y="31" text-anchor="end" class="mono" font-size="11" fill="{ESCURO}" letter-spacing="3">SOBRE</text>"""
    return montar_svg(L, A, conteudo, "01 / Sobre")


# =====================================================================
# 7) CARTÃO "SOBRE"
# =====================================================================
def cartao_sobre():
    L = 900
    conteudo, y = "", 62

    # parágrafo
    for linha in quebrar_linhas(DADOS["sobre"], 90):
        conteudo += f'<text x="44" y="{y}" font-size="17" fill="{TEXTO}">{esc(linha)}</text>'
        y += 28

    # divisória: pedacinho roxo + linha fina
    y += 10
    conteudo += (f'<rect x="44" y="{y}" width="56" height="3" rx="1.5" fill="{ROXO}"/>'
                 f'<rect x="100" y="{y + 1}" width="{L - 144}" height="1" fill="{BORDA}"/>')
    y += 42

    # linhas com losango colorido (alterna roxo e vermelho)
    cores = [ROXO, VERMELHO, ROXO_CLARO, VERMELHO_CLARO]
    for i, (rotulo, valor) in enumerate(DADOS["linhas"]):
        cor = cores[i % len(cores)]
        conteudo += (
            f'<rect x="46" y="{y - 10}" width="9" height="9" fill="{cor}" transform="rotate(45 50.5 {y - 5.5})"/>'
            f'<text x="70" y="{y}" class="mono" font-size="11.5" font-weight="700" fill="{cor}" letter-spacing="2.2">{esc(rotulo)}</text>'
            f'<text x="236" y="{y}" font-size="15" fill="{TEXTO}">{esc(valor)}</text>'
        )
        y += 34

    A = y + 4
    # cantoneiras nos 4 cantos
    cantos = ""
    for cx, cy, dx, dy in ((14, 14, 1, 1), (L - 14, 14, -1, 1), (14, A - 14, 1, -1), (L - 14, A - 14, -1, -1)):
        cantos += f'<path d="M{cx} {cy + 12 * dy}V{cy}H{cx + 12 * dx}" fill="none" stroke="{ESCURO}" stroke-width="1.5"/>'

    fundo = (f'<rect x="0.5" y="0.5" width="{L - 1}" height="{A - 1}" rx="12" fill="{PAINEL}" stroke="{BORDA}"/>'
             f'<rect x="1" y="1" width="{L - 2}" height="44" rx="12" fill="#ffffff" fill-opacity="0.015"/>')
    return montar_svg(L, A, fundo + cantos + conteudo, DADOS["sobre"])


# =====================================================================
# 8) SALVAR TUDO
# =====================================================================
if __name__ == "__main__":
    pasta = Path("profile")
    pasta.mkdir(exist_ok=True)

    arquivos = {
        "header.svg": header(),
        "botao-linkedin.svg": botao("LinkedIn", "#0a0810", TEXTO),
        "titulo-sobre.svg": titulo_whoami(),
        "sobre.svg": cartao_sobre(),
    }
    for nome, conteudo in arquivos.items():
        (pasta / nome).write_text(conteudo, encoding="utf-8")
        print(f"✓ profile/{nome}")
