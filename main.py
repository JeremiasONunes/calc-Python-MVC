"""Ponto de entrada da calculadora MVC.

Instancia as três camadas (Model, View, Controller) e inicia o loop da interface.
"""
from app.model import CalculatorModel
from app.view import CalculatorView
from app.controller import CalculatorController

if __name__ == "__main__":
    model = CalculatorModel()              # Camada de lógica
    view = CalculatorView()                # Camada de interface
    CalculatorController(model, view)      # Conecta as duas camadas
    view.mainloop()                        # Inicia o loop de eventos do tkinter
