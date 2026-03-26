# 🧠 Model — `app/model.py`

## Responsabilidade

O Model é o **núcleo da aplicação**. Ele armazena o estado atual da calculadora (a expressão digitada) e contém toda a lógica de cálculo. Não conhece nada sobre a interface gráfica.

---

## Classe `CalculatorModel`

### Atributos

| Atributo | Tipo | Valor inicial | Descrição |
|----------|------|---------------|-----------|
| `expression` | `str` | `""` | Expressão matemática atual, ex: `"3+5*(2-1)"` |

---

### Métodos

#### `__init__(self)`

Inicializa o Model com a expressão vazia.

```python
model = CalculatorModel()
print(model.expression)  # ""
```

---

#### `append(value: str)`

Adiciona um caractere ao final da expressão. Chamado pelo Controller a cada dígito ou operador pressionado.

```python
model.append("3")   # expression = "3"
model.append("+")   # expression = "3+"
model.append("5")   # expression = "3+5"
```

---

#### `clear()`

Limpa toda a expressão. Equivale ao botão `C`.

```python
model.expression = "3+5"
model.clear()
print(model.expression)  # ""
```

---

#### `backspace()`

Remove o último caractere da expressão. Equivale ao botão `⌫`.

```python
model.expression = "3+5"
model.backspace()
print(model.expression)  # "3+"
```

Usa fatiamento `[:-1]`, que retorna string vazia se a expressão já estiver vazia — sem erro.

---

#### `evaluate() -> str`

Avalia a expressão matemática e retorna o resultado como string.

**Fluxo interno:**

```
expressão
    │
    ▼
Validação de caracteres (lista branca)
    │
    ├── caractere inválido → limpa expression → retorna "Erro"
    │
    ▼
eval(expression)
    │
    ├── ZeroDivisionError → limpa expression → retorna "Erro: divisão por zero"
    ├── Qualquer Exception → limpa expression → retorna "Erro"
    │
    ▼
Converte resultado para str
Armazena em expression (permite encadear operações)
Retorna resultado
```

**Exemplos:**

```python
model.expression = "3+5"
print(model.evaluate())   # "8"

model.expression = "10/2"
print(model.evaluate())   # "5.0"

model.expression = "10/0"
print(model.evaluate())   # "Erro: divisão por zero"

model.expression = "3+"
print(model.evaluate())   # "Erro"
```

**Encadeamento de operações:**

Após o `=`, o resultado vira a nova expressão, permitindo continuar calculando:

```python
model.expression = "10+5"
model.evaluate()           # expression = "15"
model.append("*2")
model.evaluate()           # expression = "30"
```

---

## Segurança

O `eval()` é uma função poderosa e potencialmente perigosa se receber código arbitrário. A proteção implementada é uma **validação por lista branca**:

```python
allowed = set("0123456789+-*/().% ")
if not all(c in allowed for c in self.expression):
    raise ValueError("Expressão inválida")
```

Qualquer caractere fora desse conjunto (letras, underscores, aspas, etc.) causa rejeição imediata antes de chegar ao `eval`.

| Entrada | Resultado |
|---------|-----------|
| `"3+5"` | ✅ Avaliado normalmente |
| `"10/0"` | ⚠️ `"Erro: divisão por zero"` |
| `"3+"` | ⚠️ `"Erro"` (SyntaxError) |
| `"__import__('os')"` | 🚫 Rejeitado pela lista branca |
| `"open('arquivo')"` | 🚫 Rejeitado pela lista branca |

---

## Diagrama de Estado da `expression`

```
         append(char)
    ┌──────────────────┐
    │                  │
    ▼                  │
 ""  ──append──► "3" ──append──► "3+" ──append──► "3+5"
                                                     │
                                               evaluate()
                                                     │
                                                     ▼
                                                   "8"  ──append──► "8+..."
                                                     │
                                               clear() ou erro
                                                     │
                                                     ▼
                                                    ""
```
