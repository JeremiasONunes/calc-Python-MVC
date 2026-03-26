# 🖼️ View — `app/view.py`

## Responsabilidade

A View é responsável por **tudo que o usuário vê**. Ela constrói a janela, o display e os botões. Não contém lógica de cálculo — apenas exibe dados e delega eventos ao Controller.

---

## Constantes

### `ASSETS`

```python
ASSETS = os.path.join(os.path.dirname(__file__), "..", "assets")
```

Caminho absoluto para a pasta `assets/`, calculado de forma relativa ao arquivo `view.py`. Garante que o projeto funcione independente de onde seja executado.

---

### `LABEL_MAP`

```python
LABEL_MAP = {
    "+": "plus", "-": "minus", "*": "mul", "/": "div",
    "(": "lpar", ")": "rpar", ".": "dot", "=": "equal",
    "C": "C", "⌫": "back",
}
```

Traduz o rótulo do botão para o nome do arquivo PNG correspondente. Necessário porque caracteres como `+`, `/` e `=` não são válidos em nomes de arquivo.

| Rótulo | Nome do arquivo |
|--------|----------------|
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
| `0`–`9` | `btn_0.png` … `btn_9.png` |

---

### `LAYOUT`

```python
LAYOUT = [
    ["C", "⌫", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]
```

Define a grade de botões como uma lista de listas. Cada lista interna representa uma linha. O índice da lista externa é a linha (`row`) e o índice interno é a coluna (`column`) no `grid()` do tkinter.

```
┌───┬───┬───┬───┐
│ C │ ⌫ │ ( │ ) │  linha 0
├───┼───┼───┼───┤
│ 7 │ 8 │ 9 │ / │  linha 1
├───┼───┼───┼───┤
│ 4 │ 5 │ 6 │ * │  linha 2
├───┼───┼───┼───┤
│ 1 │ 2 │ 3 │ - │  linha 3
├───┼───┼───┼───┤
│ 0 │ . │ = │ + │  linha 4
└───┴───┴───┴───┘
col  0   1   2   3
```

---

### Cores

```python
BG         = "#1A1A2E"   # Fundo geral da janela
DISPLAY_BG = "#16213E"   # Fundo do painel de display
DISPLAY_FG = "#E0E0E0"   # Cor do texto do resultado
```

---

## Classe `CalculatorView`

Herda de `tk.Tk`, sendo ela própria a janela principal da aplicação.

### Atributos de instância

| Atributo | Tipo | Descrição |
|----------|------|-----------|
| `_images` | `dict` | Mantém referências das `PhotoImage` para evitar coleta pelo garbage collector |
| `_buttons` | `dict` | Mapeia rótulo → widget `tk.Button`, permitindo acesso posterior |
| `_expr_var` | `tk.StringVar` | Variável ligada ao label da expressão no display |
| `_result_var` | `tk.StringVar` | Variável ligada ao label do resultado no display |

---

### `__init__(self)`

Configura a janela e chama os dois construtores internos.

```python
self.title("Calculadora")
self.resizable(False, False)  # Janela com tamanho fixo
self.configure(bg=BG)
```

Ordem de construção:
1. `_build_display()` — painel superior
2. `_build_buttons()` — grade de botões

---

### `_build_display(self)`

Cria o painel de display com dois `tk.Label` empilhados verticalmente.

```
┌─────────────────────────────┐
│  3+5*(2-1)          ← cinza │  _expr_var   (Consolas 13px)
│                             │
│                   8  ← branco│  _result_var (Consolas 28px bold)
└─────────────────────────────┘
```

Ambos os labels usam `anchor="e"` para alinhar o texto à direita, como calculadoras reais.

---

### `_load_image(self, label: str) -> ImageTk.PhotoImage`

Carrega a imagem PNG de um botão e retorna um `PhotoImage` compatível com tkinter.

**Fluxo:**

```
label ("+" )
    │
    ▼
LABEL_MAP.get("+") → "plus"
    │
    ▼
path = assets/btn_plus.png
    │
    ▼
Image.open(path)          ← Pillow abre o PNG
    │
    ▼
ImageTk.PhotoImage(img)   ← converte para tkinter
    │
    ▼
self._images["+"] = photo ← guarda referência (evita GC)
    │
    ▼
retorna photo
```

> ⚠️ **Por que guardar em `self._images`?**
> O tkinter não mantém referência interna às imagens. Se o objeto `PhotoImage` for coletado pelo garbage collector, o botão fica em branco. Armazenar no dicionário garante que a referência persista enquanto a janela existir.

---

### `_build_buttons(self)`

Itera sobre o `LAYOUT` e cria um `tk.Button` com imagem para cada posição.

```python
for r, row in enumerate(LAYOUT):
    for c, label in enumerate(row):
        photo = self._load_image(label)
        btn = tk.Button(frame, image=photo, bd=0, bg=BG,
                        activebackground=BG, cursor="hand2", relief="flat")
        btn.grid(row=r, column=c, padx=4, pady=4)
        self._buttons[label] = btn
```

Configurações do botão:

| Parâmetro | Valor | Efeito |
|-----------|-------|--------|
| `bd=0` | 0 | Remove borda padrão |
| `relief="flat"` | flat | Remove efeito 3D |
| `bg` / `activebackground` | `BG` | Fundo igual à janela, sem destaque ao clicar |
| `cursor="hand2"` | hand2 | Cursor de mão ao passar sobre o botão |

---

### `set_display(self, expression: str, result: str)`

Atualiza os dois labels do display. Chamado pelo Controller após cada ação.

```python
view.set_display("3+5", "3+5")   # durante digitação
view.set_display("8", "8")       # após pressionar =
view.set_display("", "0")        # após limpar (exibe "0" por padrão)
```

---

### `bind_button(self, label: str, command)`

Associa uma função de callback ao botão pelo seu rótulo. Chamado pelo Controller durante a inicialização.

```python
view.bind_button("=", lambda: controller._on_press("="))
```

---

## Hierarquia de Widgets

```
CalculatorView (tk.Tk)
│
├── tk.Frame (display_frame, bg=DISPLAY_BG)
│   ├── tk.Label (_expr_var)     ← expressão em cinza
│   └── tk.Label (_result_var)   ← resultado em branco
│
└── tk.Frame (buttons_frame, bg=BG)
    ├── tk.Button "C"   [0,0]
    ├── tk.Button "⌫"  [0,1]
    ├── tk.Button "("   [0,2]
    ├── tk.Button ")"   [0,3]
    ├── tk.Button "7"   [1,0]
    │   ... (20 botões no total)
    └── tk.Button "+"   [4,3]
```
