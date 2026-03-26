"""Model: responsável pela lógica de cálculo.

Esta camada não conhece a interface gráfica. Ela apenas
armazena o estado da expressão e executa o cálculo.
"""


class CalculatorModel:
    """Representa o estado e as regras de negócio da calculadora."""

    def __init__(self):
        # Expressão atual digitada pelo usuário, ex: "3+5*(2-1)"
        self.expression = ""

    def append(self, value: str):
        """Adiciona um caractere ao final da expressão."""
        self.expression += value

    def clear(self):
        """Limpa toda a expressão (botão C)."""
        self.expression = ""

    def backspace(self):
        """Remove o último caractere da expressão (botão ⌫)."""
        self.expression = self.expression[:-1]

    def evaluate(self) -> str:
        """Avalia a expressão matemática e retorna o resultado como string.

        Valida os caracteres antes de executar para evitar injeção de código.
        Em caso de erro, limpa a expressão e retorna uma mensagem de erro.
        """
        try:
            # Conjunto de caracteres permitidos na expressão
            allowed = set("0123456789+-*/().% ")

            # Rejeita qualquer caractere fora da lista permitida
            if not all(c in allowed for c in self.expression):
                raise ValueError("Expressão inválida")

            # Avalia a expressão matematicamente
            result = eval(self.expression)  # noqa: S307

            # Armazena o resultado como nova expressão (permite encadear operações)
            self.expression = str(result)
            return self.expression

        except ZeroDivisionError:
            # Divisão por zero: limpa e informa o usuário
            self.expression = ""
            return "Erro: divisão por zero"

        except Exception:
            # Qualquer outro erro de sintaxe ou avaliação
            self.expression = ""
            return "Erro"
