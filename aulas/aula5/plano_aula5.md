# PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga Horária Total:** 140 horas
**Carga Horária da UC:** 21 horas

**Docente:** ___________________________

---

## PLANO DE AULA – Interface Gráfica com tkinter: Construindo a View

📌 **Disciplina:** UC 5 — Desenvolver Aplicações Desktop
👨🏫 **Mentor(a):** ___________________________
📆 **Data:** ___________ / Aula nº 5
⏰ **Duração:** 3 horas (180 minutos)

---

## 📖 Planejamento

### 📌 Conteúdo Formativo
- tkinter: conceito, janela principal e loop de eventos (`mainloop`)
- Widgets essenciais: `tk.Frame`, `tk.Label`, `tk.Button`
- Gerenciadores de layout: `pack()` e `grid()`
- Variáveis reativas: `tk.StringVar` e sua ligação com widgets
- Pillow: geração de imagens PNG para os botões com `Image`, `ImageDraw` e `ImageFont`
- Implementação da classe `CalculatorView` — camada View do projeto

### 🎯 Objetivo Geral
Introduzir o tkinter como biblioteca de interface gráfica desktop, compreender o sistema de widgets e layout, gerar as imagens dos botões com Pillow e implementar a camada View da calculadora — construindo a interface completa sem nenhuma lógica de cálculo.

### 💡 Habilidades e Competências
✅ Criar uma janela tkinter com widgets posicionados por `pack()` e `grid()`
✅ Utilizar `tk.StringVar` para atualizar labels dinamicamente
✅ Gerar imagens PNG com cantos arredondados e texto usando Pillow
✅ Implementar a classe `CalculatorView` seguindo as responsabilidades da camada View
✅ Executar a View isoladamente para validar a interface antes de integrar com o Controller

### 📌 Materiais Necessários
📌 Computadores com Python, VS Code e Pillow instalados (`pip install pillow`)
📌 Estrutura de pastas do projeto criada na Aula 4 (`app/`, `assets/`, `scripts/`)
📌 Arquivo `app/model.py` implementado na Aula 4
📌 Projetor para demonstrações ao vivo de código
📌 Lista de atividades práticas (`atividades_aula5.md`)

---

## 🎓 Estratégias de Ensino e Aprendizagem

### Introdução e Contextualização (15 minutos)
**Metodologia Ativa — Revisão das Respostas do Desafio:**
O docente retoma as três perguntas enviadas como desafio da Aula 4 sobre o `view.py`. Pede a três alunos que leiam suas respostas e conduz a discussão:

- *"O que é `tk.Tk` e por que `CalculatorView` herda dele?"*
- *"O que é `tk.StringVar` e como ele conecta o dado ao widget?"*
- *"Por que armazenamos as imagens em `self._images`?"*

Em seguida apresenta o objetivo da aula: *"Hoje vamos construir tudo que o usuário vê — a janela, o display e os botões. Ao final da aula a interface estará pronta e funcionando visualmente, mesmo sem calcular nada ainda."*

---

### **Tópico 1: Primeiros Passos com tkinter (35 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding Progressivo:**
O docente constrói a interface em etapas crescentes de complexidade, partindo de uma janela vazia até um layout com múltiplos widgets:

```python
# Etapa 1 — janela mínima
import tkinter as tk

janela = tk.Tk()
janela.title("Minha Janela")
janela.geometry("300x200")
janela.mainloop()
```

```python
# Etapa 2 — adicionando widgets com pack()
import tkinter as tk

janela = tk.Tk()
janela.title("Widgets")

tk.Label(janela, text="Olá, tkinter!", font=("Arial", 16)).pack(pady=10)
tk.Button(janela, text="Clique aqui", command=lambda: print("clicou!")).pack()

janela.mainloop()
```

```python
# Etapa 3 — grid() para posicionamento em grade
import tkinter as tk

janela = tk.Tk()
frame = tk.Frame(janela)
frame.pack()

botoes = ["7","8","9","4","5","6","1","2","3","0"]
for i, label in enumerate(botoes):
    linha, coluna = divmod(i, 3)
    tk.Button(frame, text=label, width=4, height=2).grid(
        row=linha, column=coluna, padx=2, pady=2
    )

janela.mainloop()
```

```python
# Etapa 4 — StringVar atualizando label dinamicamente
import tkinter as tk

janela = tk.Tk()
resultado_var = tk.StringVar(value="0")

tk.Label(janela, textvariable=resultado_var,
         font=("Consolas", 28), anchor="e").pack(fill="x", padx=10)

def ao_clicar(valor):
    atual = resultado_var.get()
    resultado_var.set(atual + valor)

for num in ["1","2","3","+"]:
    tk.Button(janela, text=num,
              command=lambda v=num: ao_clicar(v)).pack(side="left")

janela.mainloop()
```

Pergunta à turma após a Etapa 4: *"Onde no projeto a `StringVar` será atualizada? Quem chama o `set()`?"*

#### 📌 Atividade Prática 1:
🎯 **Objetivo:** Criar uma janela com layout em grade e `StringVar` funcionando.
📝 **Tarefa:**
- **Metodologia Ativa — Exploração Guiada:**
O aluno cria o arquivo `teste_tkinter.py` com uma janela que exibe um display com `StringVar` e uma grade de 9 botões numéricos (1 a 9). Ao clicar em qualquer botão, o número deve ser **concatenado** no display.

```
┌─────────────┐
│           0 │  ← StringVar
├───┬───┬─────┤
│ 7 │ 8 │  9  │
├───┼───┼─────┤
│ 4 │ 5 │  6  │
├───┼───┼─────┤
│ 1 │ 2 │  3  │
└───┴───┴─────┘
```

**Parte do Projeto Construída:** Compreensão do ciclo evento → callback → StringVar → Label — base do funcionamento da View da calculadora.

---

### **Tópico 2: Gerando Imagens dos Botões com Pillow (30 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Explicação Visual:**
O docente abre o `scripts/gerar_assets.py` do projeto e explica cada parte ao vivo, executando ao final para mostrar as imagens geradas na pasta `assets/`:

```python
from PIL import Image, ImageDraw, ImageFont
import os

# Criando uma imagem de botão do zero
SIZE = (80, 70)
img = Image.new("RGBA", SIZE, (0, 0, 0, 0))  # canvas transparente
draw = ImageDraw.Draw(img)

# Desenhando fundo com cantos arredondados
draw.rounded_rectangle([2, 2, 77, 67], radius=14, fill="#3498DB")

# Carregando fonte e centralizando o texto
try:
    font = ImageFont.truetype("arial.ttf", 22)
except Exception:
    font = ImageFont.load_default()

label = "+"
bbox = draw.textbbox((0, 0), label, font=font)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
tx = (SIZE[0] - tw) // 2
ty = (SIZE[1] - th) // 2 - 2
draw.text((tx, ty), label, fill="white", font=font)

img.save("btn_plus.png")
print("Imagem gerada!")
```

O docente abre a imagem gerada no VS Code para mostrar o resultado. Em seguida executa o `gerar_assets.py` completo e mostra todas as imagens na pasta `assets/`.

Explica o problema do garbage collector: *"Se não guardarmos a referência da imagem em `self._images`, o Python descarta o objeto e o botão fica em branco. Vamos ver isso acontecer ao vivo."*

```python
# Demonstração do problema do GC
import tkinter as tk
from PIL import Image, ImageTk

janela = tk.Tk()

def sem_referencia():
    img = Image.open("assets/btn_plus.png")
    photo = ImageTk.PhotoImage(img)
    # photo não foi guardado → GC vai coletar → botão em branco
    tk.Button(janela, image=photo).pack()

def com_referencia():
    img = Image.open("assets/btn_plus.png")
    janela.photo = ImageTk.PhotoImage(img)   # guarda referência
    tk.Button(janela, image=janela.photo).pack()

sem_referencia()    # botão em branco
com_referencia()    # botão com imagem

janela.mainloop()
```

#### 📌 Atividade Prática 2:
🎯 **Objetivo:** Executar o `gerar_assets.py` e verificar que todos os 20 PNGs foram gerados corretamente.
📝 **Tarefa:**
- **Metodologia Ativa — Verificação Ativa:**
O aluno executa `python scripts/gerar_assets.py` no terminal e verifica:
1. Se a pasta `assets/` foi criada com os 20 arquivos PNG
2. Abre 3 imagens no VS Code para conferir visualmente
3. Modifica a cor de um botão no `gerar_assets.py` (ex: mudar o `=` de laranja para verde) e executa novamente para ver a mudança

**Parte do Projeto Construída:** Pasta `assets/` completa com todas as imagens dos botões prontas para uso na View.

---

### **Tópico 3: Implementando a Classe CalculatorView (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Arquitetura Explícita:**
O docente implementa o `view.py` ao vivo, pausando em cada decisão arquitetural para explicar o porquê:

```python
"""View: interface gráfica da calculadora.

Esta camada é responsável apenas por exibir a interface.
Não contém lógica de cálculo nem regras de negócio.
"""
import tkinter as tk
from tkinter import font as tkfont
from PIL import Image, ImageTk
import os

# Caminho para assets relativo ao arquivo view.py
ASSETS = os.path.join(os.path.dirname(__file__), "..", "assets")

# Mapeia rótulo → nome do arquivo PNG
LABEL_MAP = {
    "+": "plus", "-": "minus", "*": "mul", "/": "div",
    "(": "lpar", ")": "rpar", ".": "dot", "=": "equal",
    "C": "C", "⌫": "back",
}

# Grade de botões: cada lista interna é uma linha
LAYOUT = [
    ["C", "⌫", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

BG         = "#1A1A2E"
DISPLAY_BG = "#16213E"
DISPLAY_FG = "#E0E0E0"


class CalculatorView(tk.Tk):
    """Janela principal da calculadora. Herda de tk.Tk."""

    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.resizable(False, False)
        self.configure(bg=BG)
        self._images = {}    # evita garbage collector
        self._buttons = {}   # acesso aos botões pelo rótulo
        self._build_display()
        self._build_buttons()

    def _build_display(self):
        """Painel superior com expressão e resultado."""
        frame = tk.Frame(self, bg=DISPLAY_BG)
        frame.pack(fill="x", padx=16, pady=(16, 8))

        self._expr_var = tk.StringVar()
        tk.Label(frame, textvariable=self._expr_var,
                 bg=DISPLAY_BG, fg="#888888",
                 font=tkfont.Font(family="Consolas", size=13),
                 anchor="e", height=1).pack(fill="x", padx=10, pady=(8, 0))

        self._result_var = tk.StringVar(value="0")
        tk.Label(frame, textvariable=self._result_var,
                 bg=DISPLAY_BG, fg=DISPLAY_FG,
                 font=tkfont.Font(family="Consolas", size=28, weight="bold"),
                 anchor="e", height=2).pack(fill="x", padx=10, pady=(0, 8))

    def _load_image(self, label: str) -> ImageTk.PhotoImage:
        """Carrega PNG do botão e guarda referência contra o GC."""
        key = LABEL_MAP.get(label, label)
        path = os.path.join(ASSETS, f"btn_{key}.png")
        img = Image.open(path)
        photo = ImageTk.PhotoImage(img)
        self._images[label] = photo   # referência guardada aqui
        return photo

    def _build_buttons(self):
        """Grade de botões com imagens PNG."""
        frame = tk.Frame(self, bg=BG)
        frame.pack(padx=12, pady=(0, 12))
        for r, row in enumerate(LAYOUT):
            for c, label in enumerate(row):
                photo = self._load_image(label)
                btn = tk.Button(frame, image=photo, bd=0,
                                bg=BG, activebackground=BG,
                                cursor="hand2", relief="flat")
                btn.grid(row=r, column=c, padx=4, pady=4)
                self._buttons[label] = btn

    def set_display(self, expression: str, result: str):
        """Atualiza os dois labels do display. Chamado pelo Controller."""
        self._expr_var.set(expression)
        self._result_var.set(result if result else "0")

    def bind_button(self, label: str, command):
        """Associa callback ao botão. Chamado pelo Controller."""
        self._buttons[label].configure(command=command)
```

O docente destaca: *"Reparem que `set_display()` e `bind_button()` são os dois únicos pontos de contato com o Controller. A View não sabe o que o Controller vai fazer — ela apenas expõe esses dois métodos."*

#### 📌 Atividade Prática 3:
🎯 **Objetivo:** Implementar o `view.py` e executar a View isoladamente para validar a interface.
📝 **Tarefa:**
- **Metodologia Ativa — Construção Guiada do Projeto:**
O aluno implementa o `app/view.py` seguindo o código demonstrado. Em seguida cria o arquivo `teste_view.py` na raiz para executar a View sem Controller:

```python
# teste_view.py — executa a View isoladamente
from app.view import CalculatorView

view = CalculatorView()

# Simula o que o Controller faria
view.set_display("3+5", "3+5")

# Associa um callback temporário ao botão "="
view.bind_button("=", lambda: view.set_display("8", "8"))

view.mainloop()
```

O aluno deve verificar:
- A janela abre com o tema escuro correto
- O display mostra `"3+5"` na linha superior e `"3+5"` na inferior
- Ao clicar em `=` o display atualiza para `"8"`
- Todos os 20 botões aparecem com suas imagens

**Parte do Projeto Construída:** `app/view.py` completo e validado visualmente — segunda camada do MVC entregue.

---

### **Tópico 4: Revisão da Arquitetura e Preparação para Integração (20 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Diagrama de Integração ao Vivo:**
O docente desenha no quadro o estado atual do projeto e o que falta:

```
ESTADO ATUAL DO PROJETO
───────────────────────────────────────────────
✅  app/model.py       → CalculatorModel
✅  app/view.py        → CalculatorView
✅  assets/            → 20 imagens PNG
⬜  app/controller.py  → CalculatorController  (Aula 6)
⬜  main.py            → ponto de entrada       (Aula 6)

PONTOS DE CONTATO ENTRE AS CAMADAS
───────────────────────────────────────────────
View  expõe:  set_display(expr, result)
              bind_button(label, command)

Model expõe:  append(value)
              clear()
              backspace()
              evaluate() → str

Controller:   vai ligar os dois  (Aula 6)
```

O docente executa ao vivo o `teste_view.py` e o `teste_model.py` lado a lado, mostrando que as duas camadas funcionam de forma completamente independente.

#### 📌 Atividade Prática 4:
🎯 **Objetivo:** Explorar e personalizar a View para fixar o entendimento dos widgets.
📝 **Tarefa:**
- **Metodologia Ativa — Experimentação Orientada:**
O aluno deve fazer **duas modificações** na View e verificar o resultado visual:

1. Alterar as cores do tema — trocar `BG = "#1A1A2E"` e `DISPLAY_BG = "#16213E"` por cores de sua escolha e executar para ver o resultado
2. Adicionar um terceiro label ao display que mostre a mensagem `"Pronto"` quando o resultado for exibido e `"Digitando..."` durante a digitação — modificar `set_display()` para controlar esse label

**Parte do Projeto Construída:** Compreensão profunda da View — o aluno que consegue modificar e personalizar demonstra que entendeu a estrutura, não apenas copiou o código.

---

### Encerramento e Reflexão (20 minutos)

#### 📌 Discussão em grupo:
**Metodologia Ativa — Revisão em Pares:**
O docente projeta as perguntas e os alunos discutem em duplas por 3 minutos antes de compartilhar:

- *"Por que a View herda de `tk.Tk` em vez de criar `janela = tk.Tk()` dentro do `__init__`?"*
- *"O que aconteceria se chamássemos `model.evaluate()` diretamente dentro de `_build_buttons()`?"*
- *"Quais são os dois únicos métodos que o Controller vai precisar chamar na View?"*

#### 📌 Desafio para a próxima aula:
**Metodologia Ativa — Preparação Antecipada:**
O aluno deve ler o `app/controller.py` do projeto e responder:

1. O que o `lambda l=label` resolve que `lambda: self._on_press(label)` não resolveria?
2. Quais métodos do Model são chamados dentro de `_on_press()`?
3. Como o Controller sabe quais botões existem sem acessar os widgets diretamente?

---

### 📌 Objetos de Aprendizagem
📝 **Materiais Didáticos Utilizados:**
- Arquivo `atividades_aula5.md` com 3 atividades práticas contextualizadas
- Código-fonte: `teste_tkinter.py`, `scripts/gerar_assets.py`, `app/view.py`, `teste_view.py`
- Pasta `assets/` com os 20 PNGs gerados
- Documentação tkinter: [https://docs.python.org/3/library/tkinter.html](https://docs.python.org/3/library/tkinter.html)
- Documentação Pillow: [https://pillow.readthedocs.io/](https://pillow.readthedocs.io/)

---

## 🎯 Avaliação

### **Avaliação Formativa (Durante a aula):**
✅ Participação na revisão das respostas do desafio da Aula 4
✅ Entrega do `teste_tkinter.py` com display e grade de botões funcionando
✅ Execução bem-sucedida do `gerar_assets.py` com os 20 PNGs gerados
✅ Entrega do `app/view.py` com a janela abrindo corretamente via `teste_view.py`

### **Avaliação Somativa (Entregáveis):**
✅ `app/view.py` completo com `CalculatorView`, `set_display()` e `bind_button()` funcionando
✅ `teste_view.py` executando a View isoladamente com callback no botão `=`
✅ Duas modificações visuais implementadas na Atividade Prática 4
✅ Respostas escritas às 3 perguntas do desafio sobre o `controller.py`

### **Critérios de Qualidade:**
- **Excelente (9-10):** `view.py` completo e comentado, modificações visuais criativas e funcionais, terceiro label de status implementado, resolve atividade difícil
- **Bom (7-8):** `view.py` funcional com pequenos ajustes, pelo menos uma modificação visual implementada, resolve atividade média
- **Satisfatório (6-7):** `view.py` implementado com auxílio do docente, janela abre corretamente, resolve atividade fácil
- **Insatisfatório (<6):** Janela não abre ou imagens não carregam por erro de caminho/GC

---

## 🎓 Conclusão

### **Aprendizado Esperado:**

🎯 **Conhecimento Técnico:**
- Cria janelas tkinter com widgets posicionados por `pack()` e `grid()`
- Utiliza `tk.StringVar` para atualizar a interface de forma reativa
- Gera imagens PNG programaticamente com Pillow e as carrega no tkinter

🎯 **Aplicação Prática:**
- Implementa a classe `CalculatorView` com herança de `tk.Tk`
- Executa e valida uma camada de forma isolada antes da integração
- Identifica e resolve o problema do garbage collector com `self._images`

🎯 **Competências Profissionais:**
- Compreende que a interface pode ser desenvolvida e testada independentemente da lógica
- Desenvolve atenção aos detalhes visuais e à experiência do usuário
- Mantém o desacoplamento da View — nenhuma lógica de cálculo na camada de apresentação

### **Conexão com o Projeto:**
O `app/view.py` entregue nesta aula é o arquivo real do projeto calculadora. Com Model e View prontos, o projeto está com 2 das 3 camadas implementadas e testadas de forma isolada. Na Aula 6 o Controller será construído e as três camadas serão integradas — o aluno verá a calculadora funcionar pela primeira vez de ponta a ponta.

### **Preparação para Próxima Aula:**
O `app/view.py` e o `app/model.py` produzidos nas Aulas 4 e 5 serão integrados pelo Controller na Aula 6. O aluno que respondeu as perguntas do desafio sobre o `controller.py` chegará preparado para entender o `lambda l=label` e o fluxo completo de eventos.
