# 🎨 Assets — `scripts/gerar_assets.py`

## Responsabilidade

O script `gerar_assets.py` gera programaticamente todas as imagens PNG dos botões da calculadora usando a biblioteca **Pillow**. Cada botão é uma imagem com fundo colorido, cantos arredondados e texto centralizado em branco.

---

## Por que imagens PNG nos botões?

O tkinter por padrão usa o estilo visual do sistema operacional, que varia entre Windows, macOS e Linux. Usar imagens PNG garante:

- Aparência **consistente** em qualquer sistema
- Controle total sobre **cores, bordas e tipografia**
- Cantos arredondados (não disponíveis nativamente no tkinter)
- Fácil personalização sem alterar o código da View

---

## Constantes

### `OUTPUT_DIR`

```python
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
```

Caminho de saída relativo ao script, sempre apontando para `calculadora/assets/`.

---

### `BUTTONS`

```python
BUTTONS = [
    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
    "+", "-", "*", "/", "(", ")", ".", "=", "C", "⌫"
]
```

Lista de todos os 20 botões que serão gerados.

---

### `COLORS`

Define a cor de fundo de cada botão especial. Botões não listados usam `DEFAULT_COLOR`.

```python
COLORS = {
    "=":  ("#FF6B35", "#FF8C5A"),   # laranja
    "C":  ("#E74C3C", "#FF6B6B"),   # vermelho
    "⌫": ("#E74C3C", "#FF6B6B"),   # vermelho
    "+":  ("#3498DB", "#5DADE2"),   # azul
    "-":  ("#3498DB", "#5DADE2"),   # azul
    "*":  ("#3498DB", "#5DADE2"),   # azul
    "/":  ("#3498DB", "#5DADE2"),   # azul
    "(":  ("#9B59B6", "#BB8FCE"),   # roxo
    ")":  ("#9B59B6", "#BB8FCE"),   # roxo
}
DEFAULT_COLOR = ("#2C3E50", "#3D5166")  # azul escuro (números)
```

Cada entrada é uma tupla `(cor_normal, cor_hover)`. A cor hover está reservada para uso futuro (efeito ao passar o mouse).

---

### `SIZE` e `RADIUS`

```python
SIZE   = (80, 70)   # largura x altura em pixels
RADIUS = 14         # raio dos cantos arredondados
```

---

## Funções

### `rounded_rect(draw, xy, radius, fill, outline=None)`

Desenha um retângulo com cantos arredondados usando o método nativo do Pillow.

```python
def rounded_rect(draw, xy, radius, fill, outline=None):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill)
```

| Parâmetro | Descrição |
|-----------|-----------|
| `draw` | Objeto `ImageDraw` da imagem atual |
| `xy` | Tupla `(x0, y0, x1, y1)` com os cantos do retângulo |
| `radius` | Raio do arredondamento dos cantos |
| `fill` | Cor de preenchimento em hex |

---

### `make_button(label)`

Gera e salva a imagem PNG de um único botão.

**Fluxo:**

```
label (ex: "+")
      │
      ▼
COLORS.get("+") → ("#3498DB", "#FF8C5A")
      │
      ▼
Image.new("RGBA", (80,70))     ← cria canvas transparente
      │
      ▼
rounded_rect(...)              ← desenha fundo colorido
      │
      ▼
ImageFont.truetype("arial.ttf", 22)
      │                        ← tenta carregar Arial
      └── falha → load_default()
      │
      ▼
draw.textbbox(...)             ← mede o tamanho do texto
      │
      ▼
centraliza texto (tx, ty)
      │
      ▼
draw.text(..., fill="white")   ← escreve rótulo em branco
      │
      ▼
converte label para nome de arquivo seguro
      │
      ▼
img.save("assets/btn_plus.png")
```

**Conversão do rótulo para nome de arquivo:**

```python
name = label
    .replace("/",  "div")
    .replace("*",  "mul")
    .replace("+",  "plus")
    .replace("-",  "minus")
    .replace("(",  "lpar")
    .replace(")",  "rpar")
    .replace(".",  "dot")
    .replace("=",  "equal")
    .replace("⌫", "back")
```

| Rótulo | Nome do arquivo gerado |
|--------|------------------------|
| `0`–`9` | `btn_0.png` … `btn_9.png` |
| `+` | `btn_plus.png` |
| `-` | `btn_minus.png` |
| `*` | `btn_mul.png` |
| `/` | `btn_div.png` |
| `(` | `btn_lpar.png` |
| `)` | `btn_rpar.png` |
| `.` | `btn_dot.png` |
| `=` | `btn_equal.png` |
| `C` | `btn_C.png` |
| `⌫` | `btn_back.png` |

---

## Como Executar

```bash
python scripts/gerar_assets.py
```

Os arquivos serão salvos em `assets/`. O diretório é criado automaticamente se não existir.

---

## Como Personalizar

### Mudar o tamanho dos botões

```python
SIZE = (100, 90)   # botões maiores
```

Lembre de ajustar o `padx`/`pady` em `view.py` se necessário.

### Mudar as cores

Edite o dicionário `COLORS` com qualquer cor hex:

```python
"=": ("#27AE60", "#2ECC71"),   # verde no lugar de laranja
```

### Mudar a fonte

```python
font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 20)
```

Substitua o caminho por qualquer fonte `.ttf` disponível no sistema.

### Adicionar novo botão

1. Adicione o rótulo em `BUTTONS`
2. Adicione a cor em `COLORS` (opcional)
3. Adicione o mapeamento em `LABEL_MAP` em `view.py`
4. Adicione o rótulo no `LAYOUT` em `view.py`
5. Execute `gerar_assets.py` novamente

---

## Dependências

| Biblioteca | Uso |
|------------|-----|
| `PIL.Image` | Criação do canvas da imagem |
| `PIL.ImageDraw` | Desenho do retângulo e texto |
| `PIL.ImageFont` | Carregamento da fonte tipográfica |
| `os` | Manipulação de caminhos e criação de diretório |
