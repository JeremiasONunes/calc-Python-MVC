"""Controller: conecta Model e View.

Recebe eventos da View, aciona o Model e devolve o resultado
de volta para a View atualizar o display.
"""
from app.model import CalculatorModel
from app.view import CalculatorView, LAYOUT


# Constantes para evitar erro de padronização
BACKSPACE = "←"
CLEAR = "C"
EQUAL = "="


class CalculatorController:
    """Intermediário entre a interface gráfica e a lógica de cálculo."""

    def __init__(self, model: CalculatorModel, view: CalculatorView):
        self.model = model  # Referência ao Model
        self.view = view    # Referência à View
        self._bind_buttons()   # Conecta cliques dos botões
        self._bind_keyboard()  # Conecta teclas do teclado

    def _bind_buttons(self):
        """Associa cada botão da View ao método _on_press com seu rótulo."""
        for row in LAYOUT:
            for label in row:
                self.view.bind_button(label, lambda l=label: self._on_press(l))

    def _bind_keyboard(self):
        """Registra o listener de teclado na janela principal."""
        self.view.bind("<Key>", self._on_key)

    def _on_press(self, label: str):
        """Processa o pressionamento de um botão ou tecla."""
        if label == CLEAR:
            # Limpa toda a expressão
            self.model.clear()

        elif label == BACKSPACE:
            # Remove o último caractere
            self.model.backspace()

        elif label == EQUAL:
            # Avalia a expressão e exibe o resultado
            result = self.model.evaluate()
            self.view.set_display(result, result)
            return

        else:
            # Qualquer outro rótulo (dígito ou operador)
            self.model.append(label)

        # Atualiza o display com a expressão atual
        expr = self.model.expression
        self.view.set_display(expr, expr or "0")

    def _on_key(self, event):
        """Converte eventos de teclado em rótulos e repassa para _on_press."""
        key_map = {
            "Return": EQUAL,
            "BackSpace": BACKSPACE,
            "Escape": CLEAR,
        }

        # Usa mapeamento ou o próprio caractere
        label = key_map.get(event.keysym, event.char)

        # Caracteres válidos
        valid = set("0123456789+-*/().")

        if label in valid or label in (EQUAL, BACKSPACE, CLEAR):
            self._on_press(label)