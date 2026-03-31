# 📝 Atividades — Aula 6
## Controller: Integrando as Camadas

> Salve cada atividade em um arquivo `.py` separado com o nome indicado.
> O Controller nunca deve conter lógica de cálculo nem construir widgets.

---

## 🟢 Fácil — `atividade1_controller_gorjeta.py`

### Contexto
Nas Aulas 4 e 5 você construiu o `GorjetaModel` e o `GorjetaView`. Agora é hora de implementar o `GorjetaController` e integrar as três camadas — entregando o sistema de gorjetas funcionando de ponta a ponta.

### Tarefa
Implemente a classe `GorjetaController` que:

- Recebe `model` e `view` no `__init__`
- Chama `view.bind_botao(10, ...)`, `view.bind_botao(15, ...)` e `view.bind_botao(20, ...)` associando cada um ao método `_calcular(percentual)`
- Chama `view.bind_limpar(...)` associando ao método `_limpar()`
- No método `_calcular(percentual)`:
  - Usa `view.pedir_valor()` para obter o valor da conta
  - Chama `model.definir_conta(valor)` e `model.definir_percentual(percentual)`
  - Chama `model.calcular()` para obter `(gorjeta, total)`
  - Chama `view.set_valores(conta, gorjeta, total)` para atualizar o display
- No método `_limpar()`:
  - Chama `model.resetar()`
  - Chama `view.set_valores(0, 0, 0)`

Ao final, integre tudo no `main_gorjeta.py`:

```python
model = GorjetaModel()
view  = GorjetaView()
GorjetaController(model, view)
view.mainloop()
```

**Resultado esperado:** Sistema de gorjetas completo e funcional com as três camadas MVC integradas.

---

## 🟡 Médio — `atividade2_controller_teclado.py`

### Contexto
A calculadora suporta atalhos de teclado graças ao `_on_key()` do Controller. Você deve implementar um Controller para um **conversor de temperatura** que também responda ao teclado.

### Tarefa
Implemente o sistema MVC completo de um conversor de temperatura:

**`ConversorModel`:**
- `self.valor` — valor atual (float), inicia em `0.0`
- `self.unidade` — unidade atual (`"C"`, `"F"` ou `"K"`), inicia em `"C"`
- `definir(valor, unidade)` — define valor e unidade
- `converter()` — retorna dicionário com as três temperaturas:
  ```python
  {"C": ..., "F": ..., "K": ...}
  ```

**`ConversorView`** (herda de `tk.Tk`):
- Display com três labels: Celsius, Fahrenheit e Kelvin
- Três botões: `"°C"`, `"°F"`, `"°K"` — cada um define a unidade de entrada
- Campo de entrada `tk.Entry` para o valor
- Botão `"Converter"`
- Método `set_resultado(valores)` — atualiza os três labels
- Método `get_valor()` — retorna o texto do Entry
- Método `bind_converter(command)` — associa callback ao botão Converter
- Método `bind_tecla(command)` — associa `<Return>` ao comando

**`ConversorController`:**
- Conecta os botões de unidade, o botão Converter e a tecla Enter
- Ao converter: lê o valor com `view.get_valor()`, chama o Model e atualiza a View
- Trata `ValueError` se o valor digitado não for numérico — exibe `"Valor inválido"` nos labels

```
┌──────────────────────────┐
│  Valor: [_________] [°C] │
│  [°F]  [°K]  [Converter] │
├──────────────────────────┤
│  Celsius:    100.00 °C   │
│  Fahrenheit: 212.00 °F   │
│  Kelvin:     373.15 K    │
└──────────────────────────┘
```

---

## 🔴 Difícil — `atividade3_controller_historico.py`

### Contexto
O cliente do sistema de pedidos da Aula 4 quer uma nova funcionalidade: um **painel de histórico** que exibe os últimos 5 pedidos fechados em tempo real na interface. Você deve implementar o Controller completo integrando Model, View e o novo painel de histórico.

### Tarefa
Expanda o sistema MVC de pedidos da Aula 4 adicionando o histórico na interface:

**Novas responsabilidades do `PedidoModel`:**
- `self.historico` — lista com os últimos 5 pedidos fechados
- `fechar_pedido(percentual)` — além de calcular, salva no histórico:
  ```python
  {"itens": [...], "total": ..., "gorjeta": ..., "total_final": ...}
  ```
- `get_historico()` — retorna a lista de histórico

**Novas responsabilidades do `PedidoView`:**
- Painel lateral com `tk.Listbox` exibindo o histórico
- `atualizar_historico(registros)` — limpa e repopula o Listbox com os registros formatados
- `exibir_erro(msg)` — exibe mensagem de erro em label vermelho

**Novas responsabilidades do `PedidoController`:**
- Após cada `fechar_pedido()`, chama `view.atualizar_historico(model.get_historico())`
- Trata o caso de fechar pedido vazio — chama `view.exibir_erro("Pedido vazio!")`
- Trata `ValueError` se o percentual de gorjeta digitado não for numérico

```
┌─────────────────────┬──────────────────┐
│   PEDIDO ATUAL      │   HISTÓRICO      │
├─────────────────────┤                  │
│ 2x Pizza   R$ 91.80 │ 1. R$ 127.38     │
│ 3x Refri   R$ 24.00 │ 2. R$  88.00     │
├─────────────────────┤ 3. R$ 210.50     │
│ Total: R$ 115.80    │                  │
│ [Fechar 10%]        │                  │
│ [Fechar 15%]        │                  │
│ [Limpar Pedido]     │                  │
└─────────────────────┴──────────────────┘
```

> 💡 Use `tk.Listbox` com `tk.Scrollbar` para o painel de histórico.
> O Controller deve ser o único a chamar métodos do Model e da View — eles nunca se comunicam diretamente.
