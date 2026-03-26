# 📝 Lista de Exercícios — Aula 2
## Condicionais, Laços e Listas

> Salve cada exercício em um arquivo `.py` separado com o nome indicado.
> Execute no terminal do VS Code e verifique se a saída está correta.

---

## 🟢 Nível Fácil

---

### Exercício 01 — `ex01_par_impar.py`
Leia um número inteiro e informe se ele é **par** ou **ímpar**.

```
Digite um número: 7
7 é ímpar.
```

---

### Exercício 02 — `ex02_maior_de_tres.py`
Leia três números e informe qual é o **maior**.

```
Número 1: 15
Número 2: 42
Número 3: 8
O maior número é: 42
```

---

### Exercício 03 — `ex03_positivo_negativo.py`
Leia um número e classifique como **positivo**, **negativo** ou **zero**.

```
Digite um número: -5
O número -5 é negativo.
```

---

### Exercício 04 — `ex04_tabuada.py`
Leia um número e exiba sua **tabuada de 1 a 10** usando `for`.

```
Tabuada de 6:
6 x  1 =  6
6 x  2 = 12
...
6 x 10 = 60
```

---

### Exercício 05 — `ex05_contagem_regressiva.py`
Leia um número `n` e exiba uma **contagem regressiva** de `n` até 0 usando `while`.

```
Digite n: 5
5 4 3 2 1 0
```

---

### Exercício 06 — `ex06_soma_intervalo.py`
Leia dois números `a` e `b` e exiba a **soma de todos os inteiros** entre eles (inclusive) usando `for`.

```
De: 1
Até: 10
Soma: 55
```

---

### Exercício 07 — `ex07_lista_pares.py`
Exiba todos os números **pares** entre 1 e 50 usando `for` e `if`.

```
2 4 6 8 10 12 ... 50
```

---

### Exercício 08 — `ex08_adivinhe.py`
Crie um jogo de **adivinhar o número**: o número secreto é `42`. O usuário tenta adivinhar com `while` até acertar. A cada tentativa, informe se o chute é maior ou menor.

```
Adivinhe o número (1-100): 50
Muito alto! Tente novamente.
Adivinhe o número (1-100): 30
Muito baixo! Tente novamente.
Adivinhe o número (1-100): 42
Parabéns! Você acertou em 3 tentativas!
```

---

### Exercício 09 — `ex09_fatorial.py`
Leia um número inteiro positivo e calcule seu **fatorial** usando `for`.

```
Digite um número: 5
5! = 120
```

---

### Exercício 10 — `ex10_lista_notas.py`
Leia **5 notas** com `for`, armazene em uma lista e exiba a **maior**, **menor** e **média**.

```
Nota 1: 7.0
Nota 2: 8.5
Nota 3: 6.0
Nota 4: 9.5
Nota 5: 5.0
Maior: 9.5 | Menor: 5.0 | Média: 7.20
```

---

## 🟡 Nível Médio

---

### Exercício 11 — `ex11_classificador_notas.py`
Leia a nota de um aluno e classifique conforme a tabela:

| Nota | Situação |
|------|----------|
| 9.0 a 10.0 | Excelente |
| 7.0 a 8.9 | Aprovado |
| 5.0 a 6.9 | Recuperação |
| 0.0 a 4.9 | Reprovado |

Valide a entrada: nota deve estar entre 0 e 10. Se inválida, peça novamente com `while`.

---

### Exercício 12 — `ex12_fibonacci.py`
Exiba os **N primeiros termos** da sequência de Fibonacci usando `while`.

```
Quantos termos? 8
0 1 1 2 3 5 8 13
```

---

### Exercício 13 — `ex13_numero_primo.py`
Leia um número e informe se ele é **primo** ou não. Use `for` com `break`.

```
Digite um número: 17
17 é primo.

Digite um número: 15
15 não é primo.
```

---

### Exercício 14 — `ex14_menu_calculadora.py`
Crie um **menu interativo** de calculadora com `while` e `if/elif`:
- Opções: `+`, `-`, `*`, `/`
- Trate divisão por zero
- Trate opção inválida sem encerrar
- Encerre com a opção `sair`

---

### Exercício 15 — `ex15_lista_pares_impares.py`
Leia **10 números** com `for`, separe em duas listas (`pares` e `impares`) e exiba cada lista com sua soma.

```
Pares:   [2, 4, 8, 10, 14] → Soma: 38
Ímpares: [1, 3, 7, 9, 11]  → Soma: 31
```

---

### Exercício 16 — `ex16_maior_sequencia.py`
Leia números com `while` até o usuário digitar `0`. Ao final, exiba o **maior número** digitado e a **quantidade de números** lidos.

```
Digite (0 para sair): 5
Digite (0 para sair): 12
Digite (0 para sair): 3
Digite (0 para sair): 0
Maior: 12 | Quantidade: 3
```

---

### Exercício 17 — `ex17_tabuada_range.py`
Exiba as tabuadas de **1 a 5** usando dois `for` aninhados, formatadas em colunas.

```
1x1= 1  2x1= 2  3x1= 3  4x1= 4  5x1= 5
1x2= 2  2x2= 4  3x2= 6  4x2= 8  5x2=10
...
```

---

### Exercício 18 — `ex18_dicionario_aluno.py`
Crie um dicionário com os dados de um aluno (`nome`, `idade`, `notas`). Calcule a média das notas e adicione ao dicionário como `"media"`. Exiba todos os dados formatados.

```python
aluno = {"nome": "Ana", "idade": 20, "notas": [8.0, 7.5, 9.0]}
```

---

### Exercício 19 — `ex19_frequencia_letras.py`
Leia uma palavra e conte a **frequência de cada letra** usando um dicionário. Exiba em ordem alfabética.

```
Palavra: banana
a: 3
b: 1
n: 2
```

---

### Exercício 20 — `ex20_turma_aprovados.py`
Leia o nome e a nota de **N alunos** (N lido pelo usuário). Armazene em lista de dicionários e exiba separados em **aprovados** (nota ≥ 7) e **reprovados**, com a média da turma.

---

## 🔴 Nível Difícil

---

### Exercício 21 — `ex21_calculadora_historico.py`
Expanda a calculadora com menu interativo para incluir:
- Histórico das **últimas 5 operações** armazenado em lista
- Opção `"h"` no menu para exibir o histórico
- Opção `"l"` para limpar o histórico
- Tratamento de todas as entradas inválidas

```
=== CALCULADORA ===
Opções: + | - | * | / | h (histórico) | l (limpar) | sair

Operador: +
Número 1: 10
Número 2: 5
Resultado: 15.00

Operador: h
── Histórico ──
1. 10.0 + 5.0 = 15.00
```

---

### Exercício 22 — `ex22_jogo_par_impar.py`
Crie o jogo **Par ou Ímpar** entre o usuário e o computador:
- Ambos escolhem um número (computador usa `random.randint`)
- Usuário escolhe "par" ou "ímpar"
- A soma dos dois números determina o vencedor
- O jogo continua até alguém vencer **3 rodadas**
- Exiba o placar a cada rodada

---

### Exercício 23 — `ex23_matriz_identidade.py`
Leia um número `n` e gere uma **matriz identidade** `n x n` usando lista de listas. Exiba formatada.

```
n = 4
1 0 0 0
0 1 0 0
0 0 1 0
0 0 0 1
```

> 💡 Use `for` aninhado e `if i == j` para colocar 1 na diagonal.

---

### Exercício 24 — `ex24_ordenacao_bolha.py`
Implemente o algoritmo de **ordenação por bolha (Bubble Sort)** manualmente (sem usar `.sort()`). Leia uma lista de números e exiba ordenada.

```
Números: 5 3 8 1 9 2
Ordenado: 1 2 3 5 8 9
```

> 💡 Use dois `for` aninhados e troque elementos adjacentes quando necessário.

---

### Exercício 25 — `ex25_agenda_contatos.py`
Crie uma **agenda de contatos** com menu interativo usando lista de dicionários:

- `1` — Adicionar contato (nome, telefone, email)
- `2` — Listar todos os contatos
- `3` — Buscar contato por nome
- `4` — Remover contato por nome
- `0` — Sair

```
=== AGENDA DE CONTATOS ===
1 - Adicionar
2 - Listar
3 - Buscar
4 - Remover
0 - Sair

Opção: 1
Nome: João Silva
Telefone: (11) 99999-0000
Email: joao@email.com
Contato adicionado!

Opção: 2
1. João Silva | (11) 99999-0000 | joao@email.com
```

---

## 📊 Resumo dos Exercícios

| # | Arquivo | Conceitos | Nível |
|---|---------|-----------|-------|
| 01 | `ex01_par_impar.py` | if/else, % | 🟢 Fácil |
| 02 | `ex02_maior_de_tres.py` | if/elif/else | 🟢 Fácil |
| 03 | `ex03_positivo_negativo.py` | if/elif/else | 🟢 Fácil |
| 04 | `ex04_tabuada.py` | for, range | 🟢 Fácil |
| 05 | `ex05_contagem_regressiva.py` | while | 🟢 Fácil |
| 06 | `ex06_soma_intervalo.py` | for, range, acumulador | 🟢 Fácil |
| 07 | `ex07_lista_pares.py` | for, if, range | 🟢 Fácil |
| 08 | `ex08_adivinhe.py` | while, if/elif, contador | 🟢 Fácil |
| 09 | `ex09_fatorial.py` | for, acumulador | 🟢 Fácil |
| 10 | `ex10_lista_notas.py` | lista, min, max, sum | 🟢 Fácil |
| 11 | `ex11_classificador_notas.py` | if/elif, while validação | 🟡 Médio |
| 12 | `ex12_fibonacci.py` | while, duas variáveis | 🟡 Médio |
| 13 | `ex13_numero_primo.py` | for, break, flag | 🟡 Médio |
| 14 | `ex14_menu_calculadora.py` | while, if/elif, break | 🟡 Médio |
| 15 | `ex15_lista_pares_impares.py` | listas, append, sum | 🟡 Médio |
| 16 | `ex16_maior_sequencia.py` | while, lista, max | 🟡 Médio |
| 17 | `ex17_tabuada_range.py` | for aninhado, formatação | 🟡 Médio |
| 18 | `ex18_dicionario_aluno.py` | dicionário, lista, média | 🟡 Médio |
| 19 | `ex19_frequencia_letras.py` | dicionário, for, sorted | 🟡 Médio |
| 20 | `ex20_turma_aprovados.py` | lista de dicionários, filtro | 🟡 Médio |
| 21 | `ex21_calculadora_historico.py` | while, lista, dicionário, menu | 🔴 Difícil |
| 22 | `ex22_jogo_par_impar.py` | random, while, placar, lógica | 🔴 Difícil |
| 23 | `ex23_matriz_identidade.py` | lista de listas, for aninhado | 🔴 Difícil |
| 24 | `ex24_ordenacao_bolha.py` | bubble sort, for aninhado, swap | 🔴 Difícil |
| 25 | `ex25_agenda_contatos.py` | lista de dicionários, CRUD, menu | 🔴 Difícil |
