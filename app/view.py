"""View: interface gráfica da calculadora.

Esta camada é responsável apenas por exibir a interface.
Não contém lógica de cálculo nem regras de negócio.
"""
import tkinter as tk
from tkinter import font as tkfont
from PIL import Image, ImageTk
import os

# Caminho absoluto para a pasta assets, relativo ao arquivo view.py
ASSETS = os.path.join(os.path.dirname(__file__), "..", "assets")

# Mapeia o rótulo do botão para o nome do arquivo PNG correspondente
LABEL_MAP = {
    "+": "plus", "-": "minus", "*": "mul", "/": "div",
    "(": "lpar", ")": "rpar", ".": "dot", "=": "equal",
    "C": "C", "←": "back",
}

# Layout da grade de botões: cada lista interna é uma linha
LAYOUT = [
    ["C", "←", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

# Cores da interface
BG = "#1A1A2E"          # Fundo geral da janela
DISPLAY_BG = "#16213E"  # Fundo do painel de display
DISPLAY_FG = "#E0E0E0"  # Cor do texto do resultado


class CalculatorView(tk.Tk):
    """Janela principal da calculadora. Herda de tk.Tk."""

    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.resizable(False, False)   # Impede redimensionamento da janela
        self.configure(bg=BG)

        # Dicionários para manter referências das imagens e botões
        self._images = {}   # Evita que o garbage collector remova as imagens
        self._buttons = {}  # Permite acessar botões pelo rótulo

        self._build_display()  # Constrói o painel de display
        self._build_buttons()  # Constrói a grade de botões

    def _build_display(self):
        """Cria o painel superior com dois labels: expressão e resultado."""
        frame = tk.Frame(self, bg=DISPLAY_BG, bd=0)
        frame.pack(fill="x", padx=16, pady=(16, 8))

        # Label superior: mostra a expressão digitada em cinza
        expr_font = tkfont.Font(family="Consolas", size=13)
        self._expr_var = tk.StringVar()
        tk.Label(frame, textvariable=self._expr_var, bg=DISPLAY_BG,
                 fg="#888888", font=expr_font, anchor="e",
                 height=1).pack(fill="x", padx=10, pady=(8, 0))

        # Label inferior: mostra o resultado em branco e fonte maior
        result_font = tkfont.Font(family="Consolas", size=28, weight="bold")
        self._result_var = tk.StringVar(value="0")
        tk.Label(frame, textvariable=self._result_var, bg=DISPLAY_BG,
                 fg=DISPLAY_FG, font=result_font, anchor="e",
                 height=2).pack(fill="x", padx=10, pady=(0, 8))

    def _load_image(self, label: str) -> ImageTk.PhotoImage:
        """Carrega a imagem PNG do botão e retorna um PhotoImage.

        Usa LABEL_MAP para converter o rótulo no nome do arquivo.
        Armazena a referência em self._images para evitar coleta pelo GC.
        """
        key = LABEL_MAP.get(label, label)           # Obtém o nome do arquivo
        path = os.path.join(ASSETS, f"btn_{key}.png")  # Monta o caminho completo
        img = Image.open(path)                      # Abre a imagem com Pillow
        photo = ImageTk.PhotoImage(img)             # Converte para formato tkinter
        self._images[label] = photo                 # Guarda referência
        return photo

    def _build_buttons(self):
        """Cria a grade de botões a partir do LAYOUT, usando imagens PNG."""
        frame = tk.Frame(self, bg=BG)
        frame.pack(padx=12, pady=(0, 12))

        # Itera sobre as linhas e colunas do layout
        for r, row in enumerate(LAYOUT):
            for c, label in enumerate(row):
                photo = self._load_image(label)  # Carrega imagem do botão
                btn = tk.Button(
                    frame, image=photo, bd=0, bg=BG,
                    activebackground=BG, cursor="hand2",
                    relief="flat",
                )
                btn.grid(row=r, column=c, padx=4, pady=4)  # Posiciona na grade
                self._buttons[label] = btn                 # Registra o botão

    def set_display(self, expression: str, result: str):
        """Atualiza os dois labels do display.

        Chamado pelo Controller sempre que o estado muda.
        """
        self._expr_var.set(expression)
        self._result_var.set(result if result else "0")  # Exibe "0" se vazio

    def bind_button(self, label: str, command):
        """Associa uma função de callback ao botão identificado pelo rótulo.

        Chamado pelo Controller para registrar os eventos de clique.
        """
        self._buttons[label].configure(command=command)
