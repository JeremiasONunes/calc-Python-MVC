# 📝 Lista de Exercícios — Aula 3
## Funções e Tratamento de Exceções

> Salve cada exercício em um arquivo `.py` separado com o nome indicado.
> Todas as soluções devem usar **funções** — nenhum código solto fora de função,
> exceto a chamada principal no final do arquivo.

---

## 🟢 Nível Fácil

---

### Exercício 01 — `ex01_saudacao.py`
Crie uma função `saudacao(nome)` que receba um nome e retorne a string `"Olá, [nome]! Bem-vindo."`. Chame a função com três nomes diferentes e exiba os resultados.

```
saudacao("Ana")    → "Olá, Ana! Bem-vindo."
saudacao("Bruno")  → "Olá, Bruno! Bem-vindo."
saudacao("Carla")  → "Olá, Carla! Bem-vindo."
```

---

### Exercício 02 — `ex02_area_formas.py`
Crie três funções:
- `area_retangulo(largura, altura)` → retorna `largura * altura`
- `area_triangulo(base, altura)` → retorna `base * altura / 2`
- `area_circulo(raio)` → retorna `3.14159 * raio ** 2`

Chame cada função e exiba os resultados com 2 casas decimais.

---

### Exercício 03 — `ex03_par_impar_funcao.py`
Crie a função `verificar_par_impar(numero)` que retorne a string `"par"` ou `"ímpar"`. Teste com os números: 0, 7, 42, -3, 100.

---

### Exercício 04 — `ex04_maior_menor.py`
Crie a função `maior_menor(lista)` que receba uma lista de números e retorne uma **tupla** `(maior, menor)`. Teste com pelo menos duas listas diferentes.

```python
maior, menor = maior_menor([5, 2, 8, 1, 9])
print(f"Maior: {maior} | Menor: {menor}")   # Maior: 9 | Menor: 1
```

---

### Exercício 05 — `ex05_contagem_vogais.py`
Crie a função `contar_vogais(texto)` que receba uma string e retorne a quantidade de vogais (a, e, i, o, u — maiúsculas e minúsculas).

```
contar_vogais("Desenvolvimento")  → 6
contar_vogais("Python")           → 1
```

---

### Exercício 06 — `ex06_celsius_funcao.py`
Crie as funções:
- `celsius_para_fahrenheit(c)` → retorna `c * 9/5 + 32`
- `celsius_para_kelvin(c)` → retorna `c + 273.15`
- `converter_temperatura(c)` → chama as duas e retorna uma tupla `(fahrenheit, kelvin)`

```
converter_temperatura(100) → (212.0, 373.15)
```

---

### Exercício 07 — `ex07_fatorial_funcao.py`
Crie a função `fatorial(n)` que calcule o fatorial de `n` usando `for`. Trate o caso de `n < 0` retornando `None` e exibindo uma mensagem de aviso.

```
fatorial(5)   → 120
fatorial(0)   → 1
fatorial(-1)  → None  (aviso: "Fatorial não definido para negativos")
```

---

### Exercício 08 — `ex08_media_funcao.py`
Crie a função `calcular_media(notas)` que receba uma lista de notas e retorne a média. Trate o caso de lista vazia com `try/except` ou verificação prévia, retornando `0`.

```
calcular_media([7, 8, 9])   → 8.0
calcular_media([])           → 0
```

---

### Exercício 09 — `ex09_divisao_segura.py`
Crie a função `dividir(a, b)` que retorne o resultado da divisão ou a string `"Erro: divisão por zero"` usando `try/except ZeroDivisionError`.

```
dividir(10, 2)  → 5.0
dividir(10, 0)  → "Erro: divisão por zero"
```

---

### Exercício 10 — `ex10_converter_inteiro.py`
Crie a função `converter_inteiro(texto)` que tente converter uma string para inteiro. Se falhar, retorne `None` usando `try/except ValueError`.

```
converter_inteiro("42")    → 42
converter_inteiro("abc")   → None
converter_inteiro("3.14")  → None
```

---

## 🟡 Nível Médio

---

### Exercício 11 — `ex11_calculadora_funcoes.py`
Crie as funções `somar`, `subtrair`, `multiplicar` e `dividir` (com `try/except`). Crie também a função `calcular(a, operador, b)` que recebe dois números e um operador (`+`, `-`, `*`, `/`) e chama a função correta. Trate operador inválido retornando mensagem de erro.

```
calcular(10, "+", 5)   → 15.0
calcular(10, "/", 0)   → "Erro: divisão por zero"
calcular(10, "?", 5)   → "Erro: operador inválido"
```

---

### Exercício 12 — `ex12_validar_senha.py`
Crie a função `validar_senha(senha)` que retorne `True` se a senha atender a **todos** os critérios:
- Mínimo de 8 caracteres
- Pelo menos uma letra maiúscula
- Pelo menos um número
- Pelo menos um caractere especial (`!@#$%`)

```
validar_senha("Abc123!")    → True
validar_senha("abc123")     → False
validar_senha("ABCDEFGH")   → False
```

---

### Exercício 13 — `ex13_fibonacci_funcao.py`
Crie a função `fibonacci(n)` que retorne uma **lista** com os `n` primeiros termos da sequência. Trate `n <= 0` com `try/except` ou verificação, retornando lista vazia.

```
fibonacci(8)   → [0, 1, 1, 2, 3, 5, 8, 13]
fibonacci(0)   → []
fibonacci(-1)  → []
```

---

### Exercício 14 — `ex14_ler_numero_seguro.py`
Crie a função `ler_numero(mensagem, tipo="float")` que use `while True` + `try/except` para continuar pedindo ao usuário até receber um número válido. O parâmetro `tipo` define se converte para `int` ou `float`.

```python
idade = ler_numero("Digite sua idade: ", tipo="int")
altura = ler_numero("Digite sua altura: ", tipo="float")
```

---

### Exercício 15 — `ex15_estatisticas.py`
Crie a função `estatisticas(numeros)` que receba uma lista e retorne um **dicionário** com:
- `"maior"`, `"menor"`, `"soma"`, `"media"`, `"quantidade"`

Trate lista vazia retornando `None`.

```python
resultado = estatisticas([4, 7, 2, 9, 1])
# {"maior": 9, "menor": 1, "soma": 23, "media": 4.6, "quantidade": 5}
```

---

### Exercício 16 — `ex16_palíndromo.py`
Crie a função `eh_palindromo(texto)` que retorne `True` se o texto for um palíndromo (igual de frente para trás), ignorando espaços e maiúsculas/minúsculas.

```
eh_palindromo("arara")         → True
eh_palindromo("A man a plan")  → False
eh_palindromo("Ame a ema")     → True
```

---

### Exercício 17 — `ex17_numero_primo_funcao.py`
Crie a função `eh_primo(n)` que retorne `True` se `n` for primo. Crie também a função `listar_primos(limite)` que use `eh_primo()` para retornar todos os primos até `limite`.

```
eh_primo(17)         → True
eh_primo(15)         → False
listar_primos(20)    → [2, 3, 5, 7, 11, 13, 17, 19]
```

---

### Exercício 18 — `ex18_avaliacao_expressao.py`
Crie as funções:
- `validar_expressao(expr)` → retorna `True` se todos os caracteres estão na lista branca `"0123456789+-*/().% "`
- `avaliar(expr)` → valida e avalia com `eval()`, tratando `ZeroDivisionError` e `Exception`

```
avaliar("3+5*2")          → "13"
avaliar("10/0")           → "Erro: divisão por zero"
avaliar("3+")             → "Erro"
avaliar("__import__('os')") → "Erro"
```

---

### Exercício 19 — `ex19_menu_com_funcoes.py`
Refatore o menu interativo da calculadora da Aula 2 usando funções com responsabilidade única. O programa deve ter no mínimo: `exibir_menu()`, `ler_operador()`, `ler_numero(msg)`, `processar(a, op, b)` e `executar()`.

---

### Exercício 20 — `ex20_historico_funcoes.py`
Expanda o exercício anterior adicionando as funções:
- `adicionar_historico(hist, operacao)` → adiciona ao histórico (máx. 5 itens)
- `exibir_historico(hist)` → exibe o histórico formatado
- `limpar_historico(hist)` → retorna lista vazia

---

## 🔴 Nível Difícil

---

### Exercício 21 — `ex21_model_funcional.py`
Implemente a versão funcional completa do Model da calculadora com as funções:
- `validar_expressao(expr)` — lista branca de caracteres
- `evaluate(expr)` — avalia com `eval()` e trata erros
- `append(expr, valor)` — adiciona caractere à expressão
- `backspace(expr)` — remove último caractere
- `clear()` — retorna string vazia

Teste todas as funções em sequência simulando o uso real da calculadora:

```python
expr = ""
expr = append(expr, "3")
expr = append(expr, "+")
expr = append(expr, "5")
print(evaluate(expr))      # "8"
expr = backspace(expr)
print(evaluate(expr))      # "Erro" (expressão "3+" incompleta)
expr = clear()
print(evaluate("10/0"))    # "Erro: divisão por zero"
```

---

### Exercício 22 — `ex22_decorador_log.py`
Crie um **decorador** `log_chamada` que, ao envolver uma função, exiba no terminal o nome da função chamada, os argumentos recebidos e o valor retornado.

```python
@log_chamada
def somar(a, b):
    return a + b

somar(3, 5)
# [LOG] somar chamada com args=(3, 5)
# [LOG] somar retornou: 8
```

> 💡 Dica: use `*args` e `**kwargs` no wrapper interno.

---

### Exercício 23 — `ex23_calculadora_cientifica.py`
Crie uma calculadora científica com funções para:
- Operações básicas: `somar`, `subtrair`, `multiplicar`, `dividir`
- Operações avançadas: `potencia(base, exp)`, `raiz(n, indice=2)`, `porcentagem(valor, perc)`
- Função `calcular(operacao, *args)` que recebe o nome da operação como string e os argumentos

```
calcular("somar", 3, 5)          → 8
calcular("raiz", 16)             → 4.0
calcular("raiz", 27, 3)          → 3.0
calcular("porcentagem", 200, 15) → 30.0
calcular("invalida", 1, 2)       → "Erro: operação não encontrada"
```

> 💡 Use um dicionário `operacoes = {"somar": somar, ...}` para mapear nomes a funções.

---

### Exercício 24 — `ex24_excecao_customizada.py`
Crie uma **exceção customizada** `ExpressaoInvalidaError` que herde de `Exception`. Refatore a função `evaluate()` para lançar essa exceção quando a expressão contiver caracteres inválidos, em vez de retornar uma string de erro.

```python
class ExpressaoInvalidaError(Exception):
    pass

def evaluate(expr):
    if not validar_expressao(expr):
        raise ExpressaoInvalidaError(f"Expressão inválida: '{expr}'")
    ...

try:
    print(evaluate("3+5"))
    print(evaluate("__import__('os')"))
except ExpressaoInvalidaError as e:
    print(f"Capturado: {e}")
```

---

### Exercício 25 — `ex25_pipeline_calculo.py`
Crie um sistema de **pipeline de cálculo** onde o resultado de uma operação é automaticamente passado como entrada da próxima. O usuário define uma sequência de operações e o sistema as executa em cadeia.

```
Valor inicial: 10
Operação 1: * 3     → 30
Operação 2: + 5     → 35
Operação 3: / 7     → 5.0
Operação 4: ** 2    → 25.0
Operação 5: sair

Resultado final: 25.0

Pipeline executado:
10 * 3 = 30
30 + 5 = 35
35 / 7 = 5.0
5.0 ** 2 = 25.0
```

Implemente com as funções: `executar_operacao(valor, op, numero)`, `exibir_pipeline(passos)` e `executar_pipeline()`.

---

## 📊 Resumo dos Exercícios

| # | Arquivo | Conceitos | Nível |
|---|---------|-----------|-------|
| 01 | `ex01_saudacao.py` | def, parâmetro, retorno | 🟢 Fácil |
| 02 | `ex02_area_formas.py` | múltiplas funções, retorno | 🟢 Fácil |
| 03 | `ex03_par_impar_funcao.py` | def, if, retorno string | 🟢 Fácil |
| 04 | `ex04_maior_menor.py` | retorno de tupla, min, max | 🟢 Fácil |
| 05 | `ex05_contagem_vogais.py` | for, in, contador | 🟢 Fácil |
| 06 | `ex06_celsius_funcao.py` | funções encadeadas, tupla | 🟢 Fácil |
| 07 | `ex07_fatorial_funcao.py` | for, retorno None, aviso | 🟢 Fácil |
| 08 | `ex08_media_funcao.py` | lista, len, try/except | 🟢 Fácil |
| 09 | `ex09_divisao_segura.py` | try/except ZeroDivisionError | 🟢 Fácil |
| 10 | `ex10_converter_inteiro.py` | try/except ValueError, None | 🟢 Fácil |
| 11 | `ex11_calculadora_funcoes.py` | funções encadeadas, try/except | 🟡 Médio |
| 12 | `ex12_validar_senha.py` | any, all, lógica composta | 🟡 Médio |
| 13 | `ex13_fibonacci_funcao.py` | lista, while, retorno | 🟡 Médio |
| 14 | `ex14_ler_numero_seguro.py` | while, try/except, parâmetro padrão | 🟡 Médio |
| 15 | `ex15_estatisticas.py` | dicionário de retorno, min, max | 🟡 Médio |
| 16 | `ex16_palindromo.py` | string, fatiamento, lower | 🟡 Médio |
| 17 | `ex17_numero_primo_funcao.py` | funções compostas, for, break | 🟡 Médio |
| 18 | `ex18_avaliacao_expressao.py` | validação, eval, try/except | 🟡 Médio |
| 19 | `ex19_menu_com_funcoes.py` | refatoração, responsabilidade única | 🟡 Médio |
| 20 | `ex20_historico_funcoes.py` | lista, funções auxiliares | 🟡 Médio |
| 21 | `ex21_model_funcional.py` | model completo sem classe | 🔴 Difícil |
| 22 | `ex22_decorador_log.py` | decorador, *args, **kwargs | 🔴 Difícil |
| 23 | `ex23_calculadora_cientifica.py` | dicionário de funções, *args | 🔴 Difícil |
| 24 | `ex24_excecao_customizada.py` | herança de Exception, raise | 🔴 Difícil |
| 25 | `ex25_pipeline_calculo.py` | pipeline, lista de passos, encadeamento | 🔴 Difícil |
