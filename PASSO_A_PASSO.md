# Como esse perfil foi feito (e como colocar no ar)

## Parte 1 — Entendendo o que foi feito

### 1. Um SVG é só texto

Uma imagem `.svg` não é feita de pixels. Ela é um arquivo de texto que **descreve** o desenho.

**Exemplo:** este texto desenha um retângulo roxo com uma palavra escrita dentro:

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="200" height="60">
  <rect width="200" height="60" rx="10" fill="#8b5cf6"/>
  <text x="20" y="38" font-size="20" fill="white">Olá!</text>
</svg>
```

- `<rect>` é um retângulo: `rx` arredonda os cantos e `fill` define a cor
- `<text>` é um texto: `x` e `y` dizem onde ele fica (o ponto 0,0 é o canto **de cima à esquerda**)

👉 **Teste:** cole esse código num arquivo `teste.svg` e abra no navegador. Depois troque a cor e o texto.

### 2. O Python só escreve esse texto num arquivo

Em vez de escrever o SVG na mão, o Python monta o texto usando **f-strings**
(o `f"..."` com `{variáveis}` dentro).

**Exemplo:**

```python
nome = "Sara"
cor = "#8b5cf6"

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="60">
  <rect width="200" height="60" rx="10" fill="{cor}"/>
  <text x="20" y="38" font-size="20" fill="white">Olá, {nome}!</text>
</svg>'''

open("teste.svg", "w", encoding="utf-8").write(svg)
```

O `gerar_perfil.py` faz exatamente isso, só que com desenhos maiores. Cada parte do perfil
tem uma função própria:

| Função            | Gera                       |
|-------------------|----------------------------|
| `header()`        | o topo com o nome e a janela `sara.py` |
| `botao()`         | o botão do LinkedIn        |
| `titulo_whoami()` | a barra `smalanchino@github:~$ whoami` |
| `cartao_sobre()`  | o cartão com o texto e os losangos |

E todos os textos ficam no dicionário `DADOS`, lá no começo do arquivo. Para mudar
alguma coisa, você não precisa mexer no desenho, só nos dados.

### 3. Degradês e brilhos ficam no `<defs>`

O `<defs>` guarda coisas que você **define uma vez e usa depois** pelo nome.

**Exemplo:** o degradê do seu sobrenome:

```xml
<defs>
  <linearGradient id="degradeNome" x1="0" x2="1">
    <stop offset="0" stop-color="#c4b5fd"/>   <!-- roxo claro no começo -->
    <stop offset="1" stop-color="#8b5cf6"/>   <!-- roxo forte no fim -->
  </linearGradient>
</defs>

<text fill="url(#degradeNome)">Malanchino</text>
```

Os brilhos do fundo usam a mesma ideia: são `radialGradient`, que vão de uma cor até ficar transparente.

### 4. As animações

São duas:

- **Piscar** (a bolinha verde e o cursor) é feita com **CSS**, igual num site:
  ```css
  @keyframes piscar { 50% { opacity: 0 } }
  .piscar { animation: piscar 1s steps(1) infinite }
  ```
- **"Digitando"** é um retângulo invisível (`clipPath`) que esconde a frase. A largura dele vai
  de 0 até 340 e volta para 0, e só aparece a parte da frase que está "dentro" do retângulo:
  ```xml
  <animate attributeName="width" values="0;340;340;0" dur="6s" repeatCount="indefinite"/>
  ```

### 5. O README junta tudo

O GitHub mostra o `README.md` do repositório especial (aquele com o mesmo nome do seu usuário)
na sua página de perfil. O README só chama as imagens:

```html
<img src="profile/header.svg" width="100%">
```

---

## Parte 2 — Colocando no GitHub (pelo navegador, sem terminal)

1. Entre em **github.com**, clique no **+** (canto de cima) → **New repository**
2. Em *Repository name*, escreva **smalanchino** (igual ao seu usuário).
   O GitHub vai avisar: *"smalanchino/smalanchino is a ✨special✨ repository"*. É isso que a gente quer.
3. Marque **Public** e **Add a README file** → **Create repository**
4. Descompacte o zip no seu computador
5. No repositório, clique em **Add file** → **Upload files**
6. Arraste o **README.md**, o **gerar_perfil.py** e a **pasta profile** inteira
7. Embaixo, clique em **Commit changes**
8. Abra **github.com/smalanchino**. O perfil novo já vai estar lá 🎉

### Colocando o link do LinkedIn

1. No LinkedIn, abra o seu perfil e copie o endereço que aparece no navegador
   (algo como `https://www.linkedin.com/in/sara-malanchino-xxxx/`)
2. No GitHub, abra o **README.md** → clique no **lápis** ✏️
3. Troque o link antigo pelo novo → **Commit changes**

---

## Parte 3 — Mudando alguma coisa depois

1. Abra o `gerar_perfil.py` no VS Code e mude o que quiser dentro de `DADOS`
2. No terminal, dentro da pasta: `python gerar_perfil.py`
3. Suba de novo a pasta **profile** (Add file → Upload files). Os arquivos com o mesmo nome são substituídos.

Para mudar as cores, mexa nas variáveis `ROXO`, `VERMELHO` etc. (seção 2 do script).
