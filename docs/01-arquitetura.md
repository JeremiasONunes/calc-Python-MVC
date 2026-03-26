# 🏗️ Arquitetura MVC

## O que é MVC?

**MVC (Model-View-Controller)** é um padrão de arquitetura de software que divide a aplicação em três camadas com responsabilidades bem definidas. O objetivo principal é o **desacoplamento**: cada camada pode ser alterada sem impactar as outras.

| Camada | Pergunta que responde |
|--------|-----------------------|
| Model | "Quais são os dados e as regras?" |
| View | "Como isso é exibido ao usuário?" |
| Controller | "O que fazer quando o usuário age?" |

---

## Diagrama de Fluxo

```
  ┌─────────────────────────────────────────────────────────┐
  │                     USUÁRIO                             │
  │          clica em botão ou pressiona tecla              │
  └───────────────────────┬─────────────────────────────────┘
                          │ evento (clique / tecla)
                          ▼
  ┌───────────────────────────────────────┐
  │               VIEW                    │
  │           (app/view.py)               │
  │                                       │
  │  - Janela tkinter                     │
  │  - Display (expressão + resultado)    │
  │  - Grade de botões com imagens PNG    │
  │                                       │
  │  bind_button(label, command) ─────────┼──────────┐
  │  set_display(expr, result)  ◄─────────┼──────────┤
  └───────────────────────────────────────┘          │
                                                     │ delega evento
                                                     ▼
  ┌───────────────────────────────────────┐
  │            CONTROLLER                 │
  │         (app/controller.py)           │
  │                                       │
  │  _on_press(label)                     │
  │  _on_key(event)                       │
  │                                       │
  │  Decide qual método do Model chamar ──┼──────────┐
  │  Lê model.expression e atualiza View ◄┼──────────┤
  └───────────────────────────────────────┘          │
                                                     │ chama método
                                                     ▼
  ┌───────────────────────────────────────┐
  │               MODEL                   │
  │           (app/model.py)              │
  │                                       │
  │  expression: str                      │
  │                                       │
  │  append(value)   → adiciona char      │
  │  clear()         → limpa tudo         │
  │  backspace()     → remove último      │
  │  evaluate()      → calcula e retorna  │
  └───────────────────────────────────────┘
```

---

## Fluxo Passo a Passo

### Exemplo: usuário digita `3 + 5 =`

```
1. Usuário clica no botão "3"
   └─► View captura o clique
   └─► Controller._on_press("3") é chamado
   └─► Model.append("3")         → expression = "3"
   └─► View.set_display("3", "3")

2. Usuário clica no botão "+"
   └─► Controller._on_press("+")
   └─► Model.append("+")         → expression = "3+"
   └─► View.set_display("3+", "3+")

3. Usuário clica no botão "5"
   └─► Controller._on_press("5")
   └─► Model.append("5")         → expression = "3+5"
   └─► View.set_display("3+5", "3+5")

4. Usuário clica no botão "="
   └─► Controller._on_press("=")
   └─► Model.evaluate()          → expression = "8", retorna "8"
   └─► View.set_display("8", "8")
```

---

## Regras de Desacoplamento

O projeto segue estas regras para manter o MVC limpo:

| Regra | Motivo |
|-------|--------|
| Model não importa tkinter | Lógica independente de interface |
| View não importa Model | Interface não conhece regras de negócio |
| View não chama Model diretamente | Toda comunicação passa pelo Controller |
| Controller não constrói widgets | Não mistura lógica com apresentação |

---

## Inicialização em `main.py`

```python
model = CalculatorModel()          # 1. Cria o Model (sem UI)
view  = CalculatorView()           # 2. Cria a janela (sem lógica)
CalculatorController(model, view)  # 3. Conecta as duas camadas
view.mainloop()                    # 4. Inicia o loop de eventos
```

A ordem importa: o Controller recebe referências prontas de Model e View e faz toda a ligação no seu `__init__`.

---

## Decisões de Design

### Por que `CalculatorView` herda de `tk.Tk`?
Simplifica o código — a própria View é a janela principal. Em projetos maiores, seria preferível separar a janela de seus componentes.

### Por que `eval()` e não um parser próprio?
Para manter o escopo do projeto simples. O risco é mitigado pela validação de lista branca de caracteres antes da execução. Veja mais em [02-model.md](02-model.md#segurança).

### Por que imagens PNG nos botões?
Permite total controle visual (cantos arredondados, gradientes, cores) sem depender de temas do sistema operacional, que variam entre Windows, macOS e Linux.
