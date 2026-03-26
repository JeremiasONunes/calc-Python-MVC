# 🎮 Controller — `app/controller.py`

## Responsabilidade

O Controller é o **intermediário** entre a View e o Model. Ele recebe todos os eventos do usuário (cliques e teclas), decide qual ação executar no Model e instrui a View a atualizar o display. Não constrói widgets nem contém lógica de cálculo.

---

## Classe `CalculatorController`

### `__init__(self, model, view)`

Recebe as instâncias prontas de Model e View e faz toda a ligação entre elas.

```python
controller = CalculatorController(model, view)
```

Ordem de execução no construtor:

```
__init__
  │
  ├── self.model = model       ← guarda referência ao Model
  ├── self.view  = view        ← guarda referência à View
  │
  ├── _bind_buttons()          ← conecta os 20 botões da grade
  └── _bind_keyboard()         ← conecta o teclado físico
```

---

### `_bind_buttons(self)`

Percorre o `LAYOUT` e associa cada botão ao método `_on_press` com seu rótulo fixo.

```python
for row in LAYOUT:
    for label in row:
        self.view.bind_button(label, lambda l=label: self._on_press(l))
```

> ⚠️ **Por que `lambda l=label` e não `lambda: self._on_press(label)`?**
>
> Em Python, lambdas dentro de loops capturam a **variável** `label`, não o **valor** no momento da criação. Ao usar `l=label`, o valor atual é capturado como argumento padrão, garantindo que cada botão chame `_on_press` com o rótulo correto.
>
> ```python
> # ❌ Errado: todos os botões chamariam _on_press("+") (último valor do loop)
> lambda: self._on_press(label)
>
> # ✅ Correto: cada botão captura seu próprio rótulo
> lambda l=label: self._on_press(l)
> ```

---

### `_bind_keyboard(self)`

Registra um listener global de teclado na janela principal.

```python
self.view.bind("<Key>", self._on_key)
```

O evento `<Key>` é disparado para **qualquer tecla** pressionada enquanto a janela estiver em foco. A filtragem das teclas válidas é feita dentro de `_on_key`.

---

### `_on_press(self, label: str)`

Ponto central de processamento. Recebe o rótulo do botão (ou tecla convertida) e decide qual ação executar.

**Fluxo de decisão:**

```
label recebido
      │
      ├── "C"  → model.clear()
      │              └── view.set_display("", "0")
      │
      ├── "⌫" → model.backspace()
      │              └── view.set_display(expr, expr)
      │
      ├── "="  → model.evaluate()
      │              └── view.set_display(result, result)
      │              └── return  (sai sem chamar set_display novamente)
      │
      └── outro → model.append(label)
                     └── view.set_display(expr, expr)
```

**Código comentado:**

```python
def _on_press(self, label: str):
    if label == "C":
        self.model.clear()                        # limpa tudo
    elif label == "⌫":
        self.model.backspace()                    # apaga último char
    elif label == "=":
        result = self.model.evaluate()            # calcula
        self.view.set_display(result, result)     # exibe resultado
        return                                    # sai aqui
    else:
        self.model.append(label)                  # adiciona char

    expr = self.model.expression
    self.view.set_display(expr, expr or "0")      # atualiza display
```

---

### `_on_key(self, event)`

Converte eventos de teclado físico em rótulos e repassa para `_on_press`.

**Mapeamento de teclas especiais:**

```python
key_map = {
    "Return":    "=",   # Enter → calcular
    "BackSpace": "⌫",  # Backspace → apagar
    "Escape":    "C",   # Esc → limpar
}
```

**Fluxo:**

```
evento de teclado
      │
      ▼
event.keysym  →  key_map.get(keysym, event.char)
      │
      ├── "Return"    → label = "="
      ├── "BackSpace" → label = "⌫"
      ├── "Escape"    → label = "C"
      └── outro       → label = event.char  (ex: "3", "+", "(")
      │
      ▼
label in valid ("0123456789+-*/().") ou in ("=", "⌫", "C")?
      │
      ├── Sim → _on_press(label)
      └── Não → ignora (ex: F1, Alt, setas)
```

---

## Tabela de Ações Completa

| Entrada | `label` | Ação no Model | Display atualizado |
|---------|---------|---------------|--------------------|
| Clique em `3` | `"3"` | `append("3")` | `"3"` |
| Clique em `+` | `"+"` | `append("+")` | `"3+"` |
| Clique em `=` | `"="` | `evaluate()` | resultado |
| Clique em `C` | `"C"` | `clear()` | `"0"` |
| Clique em `⌫` | `"⌫"` | `backspace()` | expressão sem último char |
| Tecla `Enter` | `"="` | `evaluate()` | resultado |
| Tecla `Esc` | `"C"` | `clear()` | `"0"` |
| Tecla `Backspace` | `"⌫"` | `backspace()` | expressão sem último char |
| Tecla `7` | `"7"` | `append("7")` | expressão + `"7"` |

---

## Dependências

```python
from app.model import CalculatorModel   # tipo usado na assinatura
from app.view import CalculatorView, LAYOUT  # LAYOUT para iterar botões
```

O Controller importa `LAYOUT` da View apenas para saber quais botões existem e fazer o bind. Não acessa nenhum widget diretamente.
