# 📝 Atividades — Aula 4
## Arquitetura MVC e Implementação do Model

> Salve cada atividade em um arquivo `.py` separado com o nome indicado.
> Execute no terminal do VS Code e verifique se a saída está correta.

---

## 🟢 Fácil — `atividade1_model_basico.py`

### Contexto
Você foi contratado para desenvolver uma calculadora de gorjetas para um restaurante. O gerente quer que a lógica de cálculo fique separada da interface — seguindo o padrão MVC.

### Tarefa
Crie a classe `GorjetaModel` com os seguintes atributos e métodos:

| Elemento | Descrição |
|----------|-----------|
| `self.valor_conta` | Armazena o valor da conta (float), inicia em `0.0` |
| `self.percentual` | Armazena o percentual da gorjeta (int), inicia em `10` |
| `definir_conta(valor)` | Define o valor da conta |
| `definir_percentual(perc)` | Define o percentual (aceita: 10, 15 ou 20) |
| `calcular()` | Retorna uma tupla `(gorjeta, total)` |
| `resetar()` | Volta os atributos aos valores iniciais |

**Saída esperada:**
```
model = GorjetaModel()
model.definir_conta(150.0)
model.definir_percentual(15)
gorjeta, total = model.calcular()

Conta:   R$ 150.00
Gorjeta: R$  22.50  (15%)
Total:   R$ 172.50
```

---

## 🟡 Médio — `atividade2_model_historico.py`

### Contexto
O gerente gostou da calculadora de gorjetas e agora quer que ela guarde um **histórico das últimas 5 contas** calculadas, para o caixa consultar ao final do turno.

### Tarefa
Expanda a classe `GorjetaModel` da atividade anterior adicionando:

| Elemento | Descrição |
|----------|-----------|
| `self.historico` | Lista que armazena as últimas 5 operações |
| `calcular()` | Além de retornar o resultado, salva no histórico automaticamente |
| `exibir_historico()` | Retorna o histórico formatado como string |
| `limpar_historico()` | Esvazia a lista de histórico |

**Regras:**
- O histórico deve guardar no máximo **5 registros** — ao adicionar o 6º, o mais antigo é removido
- Cada registro deve ser um dicionário com as chaves `"conta"`, `"percentual"`, `"gorjeta"` e `"total"`

**Saída esperada:**
```
Histórico:
1. Conta: R$ 150.00 | 15% | Gorjeta: R$ 22.50 | Total: R$ 172.50
2. Conta: R$  80.00 | 10% | Gorjeta: R$  8.00 | Total: R$  88.00
3. Conta: R$ 200.00 | 20% | Gorjeta: R$ 40.00 | Total: R$ 240.00
```

---

## 🔴 Difícil — `atividade3_model_mvc_completo.py`

### Contexto
O restaurante cresceu e agora precisa de um sistema mais robusto. Você deve implementar um **mini sistema de pedidos** seguindo rigorosamente o padrão MVC — em um único arquivo, com as três classes separadas e sem que nenhuma delas quebre as regras de desacoplamento.

### Tarefa
Implemente as três classes no mesmo arquivo respeitando as regras do MVC:

**`PedidoModel`** — lógica e dados:
- `self.itens` — lista de dicionários `{"nome": str, "preco": float, "qtd": int}`
- `adicionar_item(nome, preco, qtd)` — adiciona item à lista
- `remover_item(nome)` — remove item pelo nome
- `calcular_total()` — retorna o total do pedido
- `calcular_com_gorjeta(percentual)` — retorna `(total, gorjeta, total_final)`
- `limpar()` — esvazia o pedido

**`PedidoView`** — apenas exibição (nenhum `input()` aqui):
- `exibir_pedido(itens)` — exibe a lista de itens formatada
- `exibir_total(total, gorjeta, total_final)` — exibe o resumo financeiro
- `exibir_mensagem(msg)` — exibe qualquer mensagem ao usuário

**`PedidoController`** — orquestra Model e View:
- `__init__(model, view)` — recebe as instâncias
- `adicionar(nome, preco, qtd)` — chama model e atualiza view
- `fechar_pedido(percentual)` — calcula, exibe pedido e total via view
- `executar()` — loop principal com menu usando `while`

**Regras de desacoplamento a respeitar:**
- `PedidoModel` não chama nenhum método de `PedidoView`
- `PedidoView` não chama nenhum método de `PedidoModel`
- Todo `input()` fica no `PedidoController`

**Saída esperada:**
```
=== SISTEMA DE PEDIDOS ===
1 - Adicionar item
2 - Ver pedido
3 - Fechar pedido
0 - Sair

Opção: 1
Nome do item: Pizza
Preço: 45.90
Quantidade: 2

Opção: 1
Nome do item: Refrigerante
Preço: 8.00
Quantidade: 3

Opção: 3
Percentual de gorjeta (%): 10

─────────────────────────────
PEDIDO
─────────────────────────────
2x Pizza          R$  91.80
3x Refrigerante   R$  24.00
─────────────────────────────
Subtotal:         R$ 115.80
Gorjeta (10%):    R$  11.58
Total:            R$ 127.38
─────────────────────────────
```
