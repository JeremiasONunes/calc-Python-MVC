# 📝 Lista de Exercícios — Aula 1
## Variáveis, Tipos de Dados, Entrada/Saída e Operadores Aritméticos

> Salve cada exercício em um arquivo `.py` separado com o nome indicado.
> Execute no terminal do VS Code e verifique se a saída está correta.

---

## 🟢 Nível Fácil

---

### Exercício 01 — `ex01_apresentacao.py`
Crie um programa que armazene seu **nome**, **idade** e **curso** em variáveis e exiba a mensagem:

```
Olá! Meu nome é Ana, tenho 20 anos e estudo Técnico em Desenvolvimento de Sistemas.
```

---

### Exercício 02 — `ex02_tipos.py`
Declare uma variável de cada tipo primitivo (`int`, `float`, `str`, `bool`) e use `print(type(...))` para exibir o tipo de cada uma. Exemplo de saída esperada:

```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

---

### Exercício 03 — `ex03_soma_fixo.py`
Declare duas variáveis numéricas com valores fixos (sem `input`) e exiba a soma, subtração, multiplicação e divisão entre elas.

```
a = 15
b = 4
Soma: 19
Subtração: 11
Multiplicação: 60
Divisão: 3.75
```

---

### Exercício 04 — `ex04_area_retangulo.py`
Leia a **largura** e a **altura** de um retângulo com `input()` e calcule e exiba a área.

```
Digite a largura: 5
Digite a altura: 3
Área do retângulo: 15.0
```

---

### Exercício 05 — `ex05_dobro_triplo.py`
Leia um número inteiro e exiba o seu **dobro** e seu **triplo**.

```
Digite um número: 7
Dobro: 14
Triplo: 21
```

---

### Exercício 06 — `ex06_conversor_reais.py`
Leia um valor em **reais** e converta para **dólares** (use a cotação fixa de `R$ 5,00`).

```
Digite o valor em reais: 150
Valor em dólares: $ 30.00
```

---

### Exercício 07 — `ex07_media_notas.py`
Leia **três notas** de um aluno e calcule e exiba a **média aritmética** com 2 casas decimais.

```
Nota 1: 7
Nota 2: 8.5
Nota 3: 9
Média: 8.17
```

---

### Exercício 08 — `ex08_segundos.py`
Leia uma quantidade de **segundos** e converta para **horas**, **minutos** e **segundos restantes**.

```
Digite os segundos: 3725
Horas: 1
Minutos: 2
Segundos: 5
```

> 💡 Dica: use `//` para divisão inteira e `%` para o resto.

---

### Exercício 09 — `ex09_perimetro_circulo.py`
Leia o **raio** de um círculo e calcule o **perímetro** (circunferência). Use `pi = 3.14159`.

```
Digite o raio: 5
Perímetro: 31.42
```

---

### Exercício 10 — `ex10_troca_variaveis.py`
Declare duas variáveis `a = 10` e `b = 20`. Troque os valores entre elas **sem usar uma terceira variável** e exiba o resultado.

```
Antes: a=10, b=20
Depois: a=20, b=10
```

> 💡 Dica: em Python você pode fazer `a, b = b, a`.

---

## 🟡 Nível Médio

---

### Exercício 11 — `ex11_imc.py`
Leia o **peso** (kg) e a **altura** (m) de uma pessoa, calcule o **IMC** (`peso / altura²`) e exiba o resultado com 2 casas decimais.

```
Peso (kg): 70
Altura (m): 1.75
IMC: 22.86
```

---

### Exercício 12 — `ex12_salario_reajuste.py`
Leia o **salário atual** de um funcionário e o **percentual de reajuste**. Calcule e exiba o valor do aumento e o novo salário.

```
Salário atual: 2500
Percentual de reajuste (%): 12
Valor do aumento: R$ 300.00
Novo salário: R$ 2800.00
```

---

### Exercício 13 — `ex13_consumo_combustivel.py`
Leia a **distância percorrida** (km) e a **quantidade de combustível** usada (litros). Calcule e exiba o **consumo médio** em km/l.

```
Distância percorrida (km): 450
Combustível usado (litros): 30
Consumo médio: 15.00 km/l
```

---

### Exercício 14 — `ex14_notas_conceito.py`
Leia **quatro notas** bimestrais, calcule a **média ponderada** com pesos `1, 2, 3, 4` e exiba a média com 2 casas decimais.

```
Nota bimestre 1 (peso 1): 6
Nota bimestre 2 (peso 2): 7
Nota bimestre 3 (peso 3): 8
Nota bimestre 4 (peso 4): 9
Média ponderada: 8.00
```

> 💡 Fórmula: `(n1*1 + n2*2 + n3*3 + n4*4) / (1+2+3+4)`

---

### Exercício 15 — `ex15_tabuada_fixa.py`
Leia um número e exiba sua **tabuada completa** (de 1 a 10) usando f-strings formatadas.

```
Digite um número: 7
7 x 1  =  7
7 x 2  = 14
7 x 3  = 21
...
7 x 10 = 70
```

> 💡 Dica: use um laço `for` com `range(1, 11)`.

---

### Exercício 16 — `ex16_celsius_fahrenheit.py`
Leia uma temperatura em **Celsius** e converta para **Fahrenheit** e **Kelvin**.

```
Temperatura em Celsius: 100
Fahrenheit: 212.00 °F
Kelvin: 373.15 K
```

> 💡 Fórmulas: `F = C * 9/5 + 32` | `K = C + 273.15`

---

### Exercício 17 — `ex17_desconto.py`
Leia o **preço original** de um produto e o **percentual de desconto**. Exiba o valor do desconto e o preço final.

```
Preço original: 350
Desconto (%): 15
Valor do desconto: R$ 52.50
Preço final: R$ 297.50
```

---

### Exercício 18 — `ex18_digitos_numero.py`
Leia um número inteiro de **3 dígitos** e exiba cada dígito separadamente usando operadores `//` e `%`.

```
Digite um número de 3 dígitos: 357
Centena: 3
Dezena: 5
Unidade: 7
```

---

### Exercício 19 — `ex19_velocidade_media.py`
Leia a **distância** (km) e o **tempo** (horas e minutos separados). Calcule e exiba a **velocidade média** em km/h.

```
Distância (km): 120
Horas: 1
Minutos: 30
Velocidade média: 80.00 km/h
```

> 💡 Converta o tempo total para horas: `horas + minutos/60`.

---

### Exercício 20 — `ex20_investimento.py`
Leia o **capital inicial**, a **taxa de juros mensal** (%) e o **número de meses**. Calcule o montante com **juros simples** e com **juros compostos**.

```
Capital inicial: 1000
Taxa mensal (%): 2
Meses: 12
Juros simples:   R$ 1240.00
Juros compostos: R$ 1268.24
```

> 💡 Simples: `M = C * (1 + i*t)` | Compostos: `M = C * (1 + i)**t`

---

## 🔴 Nível Difícil

---

### Exercício 21 — `ex21_calculadora_completa.py`
Crie uma calculadora que leia **dois números** e exiba **todos os resultados** de uma vez, incluindo: soma, subtração, multiplicação, divisão real, divisão inteira, resto e potência. Formate a saída em uma tabela alinhada com f-strings.

```
╔══════════════════════════════╗
║   CALCULADORA COMPLETA       ║
╠══════════════════════════════╣
║ a = 10.0   |   b = 3.0       ║
╠══════════════════════════════╣
║ Soma:            13.00       ║
║ Subtração:        7.00       ║
║ Multiplicação:   30.00       ║
║ Divisão:          3.33       ║
║ Divisão inteira:  3.00       ║
║ Resto:            1.00       ║
║ Potência:      1000.00       ║
╚══════════════════════════════╝
```

---

### Exercício 22 — `ex22_conversor_bases.py`
Leia um número **inteiro positivo** em base decimal e exiba sua representação em **binário**, **octal** e **hexadecimal** usando as funções nativas do Python.

```
Digite um número inteiro: 255
Decimal:     255
Binário:     11111111
Octal:       377
Hexadecimal: ff
```

> 💡 Use `bin()`, `oct()`, `hex()` e fatiamento para remover os prefixos `0b`, `0o`, `0x`.

---

### Exercício 23 — `ex23_equacao_segundo_grau.py`
Leia os coeficientes **a**, **b** e **c** de uma equação do 2º grau e calcule o **discriminante (Δ)** e as **raízes reais** (se existirem). Use `** 0.5` para raiz quadrada.

```
Coeficiente a: 1
Coeficiente b: -5
Coeficiente c: 6
Δ = 1.00
x1 = 3.00
x2 = 2.00
```

> ⚠️ Neste exercício, assuma que o Δ sempre será positivo (sem condicionais ainda).

---

### Exercício 24 — `ex24_folha_pagamento.py`
Leia o **nome**, **salário bruto** e **número de dependentes** de um funcionário. Calcule:
- Desconto INSS: 11% do salário bruto
- Desconto por dependente: R$ 150,00 por dependente
- Salário líquido: salário bruto − INSS − descontos por dependentes

```
Nome: João Silva
Salário bruto: 3500
Número de dependentes: 2
─────────────────────────────
Funcionário:       João Silva
Salário bruto:     R$ 3500.00
Desconto INSS:     R$  385.00
Desc. dependentes: R$  300.00
─────────────────────────────
Salário líquido:   R$ 2815.00
```

---

### Exercício 25 — `ex25_mini_relatorio.py`
Leia os dados de **3 produtos** (nome, preço unitário e quantidade vendida) e gere um relatório de vendas formatado com total por produto e total geral.

```
Produto 1 - Nome: Caneta
Produto 1 - Preço unitário: 2.50
Produto 1 - Quantidade: 100
Produto 2 - Nome: Caderno
Produto 2 - Preço unitário: 15.90
Produto 2 - Quantidade: 30
Produto 3 - Nome: Mochila
Produto 3 - Preço unitário: 89.90
Produto 3 - Quantidade: 5

╔══════════════════════════════════════════════╗
║            RELATÓRIO DE VENDAS               ║
╠══════════╦══════════╦══════════╦═════════════╣
║ Produto  ║  Preço   ║  Qtd.   ║    Total    ║
╠══════════╬══════════╬══════════╬═════════════╣
║ Caneta   ║ R$  2.50 ║    100  ║ R$  250.00  ║
║ Caderno  ║ R$ 15.90 ║     30  ║ R$  477.00  ║
║ Mochila  ║ R$ 89.90 ║      5  ║ R$  449.50  ║
╠══════════╩══════════╩══════════╬═════════════╣
║                    TOTAL GERAL ║ R$ 1176.50  ║
╚════════════════════════════════╩═════════════╝
```

---

## 📊 Resumo dos Exercícios

| # | Arquivo | Conceitos | Nível |
|---|---------|-----------|-------|
| 01 | `ex01_apresentacao.py` | variáveis, print | 🟢 Fácil |
| 02 | `ex02_tipos.py` | tipos, type() | 🟢 Fácil |
| 03 | `ex03_soma_fixo.py` | operadores, variáveis fixas | 🟢 Fácil |
| 04 | `ex04_area_retangulo.py` | input, float, operadores | 🟢 Fácil |
| 05 | `ex05_dobro_triplo.py` | input, multiplicação | 🟢 Fácil |
| 06 | `ex06_conversor_reais.py` | input, divisão, f-string | 🟢 Fácil |
| 07 | `ex07_media_notas.py` | input, média, f-string | 🟢 Fácil |
| 08 | `ex08_segundos.py` | `//`, `%`, conversão de tempo | 🟢 Fácil |
| 09 | `ex09_perimetro_circulo.py` | constante, multiplicação | 🟢 Fácil |
| 10 | `ex10_troca_variaveis.py` | swap de variáveis | 🟢 Fácil |
| 11 | `ex11_imc.py` | fórmula, potência, f-string | 🟡 Médio |
| 12 | `ex12_salario_reajuste.py` | percentual, formatação | 🟡 Médio |
| 13 | `ex13_consumo_combustivel.py` | divisão, f-string | 🟡 Médio |
| 14 | `ex14_notas_conceito.py` | média ponderada | 🟡 Médio |
| 15 | `ex15_tabuada_fixa.py` | laço for, range | 🟡 Médio |
| 16 | `ex16_celsius_fahrenheit.py` | múltiplas fórmulas | 🟡 Médio |
| 17 | `ex17_desconto.py` | percentual, subtração | 🟡 Médio |
| 18 | `ex18_digitos_numero.py` | `//`, `%`, decomposição | 🟡 Médio |
| 19 | `ex19_velocidade_media.py` | conversão de unidades | 🟡 Médio |
| 20 | `ex20_investimento.py` | juros simples e compostos, `**` | 🟡 Médio |
| 21 | `ex21_calculadora_completa.py` | todos os operadores, tabela formatada | 🔴 Difícil |
| 22 | `ex22_conversor_bases.py` | bin, oct, hex, fatiamento | 🔴 Difícil |
| 23 | `ex23_equacao_segundo_grau.py` | fórmula de Bhaskara, `** 0.5` | 🔴 Difícil |
| 24 | `ex24_folha_pagamento.py` | múltiplos cálculos, relatório | 🔴 Difícil |
| 25 | `ex25_mini_relatorio.py` | múltiplos inputs, tabela completa | 🔴 Difícil |
