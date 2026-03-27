# ============================================================================
# GABARITO - AULA 1: Variáveis, Tipos de Dados, Entrada/Saída e Operadores
# ============================================================================
# Copie o código de cada exercício para seu arquivo ex0X_nome.py

# ============================================================================
# 🟢 NÍVEL FÁCIL
# ============================================================================

# ─────────────────────────────────────────────────────────────────────────
# Exercício 01: ex01_apresentacao.py
# ─────────────────────────────────────────────────────────────────────────

nome = "Ana"
idade = 20
curso = "Técnico em Desenvolvimento de Sistemas"
print(f"Olá! Meu nome é {nome}, tenho {idade} anos e estudo {curso}.")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 02: ex02_tipos.py
# ─────────────────────────────────────────────────────────────────────────

numero_int = 42
numero_float = 3.14
texto = "Python"
booleano = True

print(type(numero_int))
print(type(numero_float))
print(type(texto))
print(type(booleano))


# ─────────────────────────────────────────────────────────────────────────
# Exercício 03: ex03_soma_fixo.py
# ─────────────────────────────────────────────────────────────────────────

a = 15
b = 4

print(f"Soma: {a + b}")
print(f"Subtração: {a - b}")
print(f"Multiplicação: {a * b}")
print(f"Divisão: {a / b}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 04: ex04_area_retangulo.py
# ─────────────────────────────────────────────────────────────────────────

largura = float(input("Digite a largura: "))
altura = float(input("Digite a altura: "))
area = largura * altura
print(f"Área do retângulo: {area}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 05: ex05_dobro_triplo.py
# ─────────────────────────────────────────────────────────────────────────

numero = int(input("Digite um número: "))
print(f"Dobro: {numero * 2}")
print(f"Triplo: {numero * 3}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 06: ex06_conversor_reais.py
# ─────────────────────────────────────────────────────────────────────────

reais = float(input("Digite o valor em reais: "))
cotacao = 5.00
dolares = reais / cotacao
print(f"Valor em dólares: $ {dolares:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 07: ex07_media_notas.py
# ─────────────────────────────────────────────────────────────────────────

nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))
media = (nota1 + nota2 + nota3) / 3
print(f"Média: {media:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 08: ex08_segundos.py
# ─────────────────────────────────────────────────────────────────────────

segundos_totais = int(input("Digite os segundos: "))

horas = segundos_totais // 3600
resto = segundos_totais % 3600

minutos = resto // 60
segundos = resto % 60

print(f"Horas: {horas}")
print(f"Minutos: {minutos}")
print(f"Segundos: {segundos}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 09: ex09_perimetro_circulo.py
# ─────────────────────────────────────────────────────────────────────────

raio = float(input("Digite o raio: "))
pi = 3.14159
perimetro = 2 * pi * raio
print(f"Perímetro: {perimetro:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 10: ex10_troca_variaveis.py
# ─────────────────────────────────────────────────────────────────────────

a = 10
b = 20
print(f"Antes: a={a}, b={b}")

a, b = b, a

print(f"Depois: a={a}, b={b}")


# ============================================================================
# 🟡 NÍVEL MÉDIO
# ============================================================================

# ─────────────────────────────────────────────────────────────────────────
# Exercício 11: ex11_imc.py
# ─────────────────────────────────────────────────────────────────────────

peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))
imc = peso / (altura ** 2)
print(f"IMC: {imc:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 12: ex12_salario_reajuste.py
# ─────────────────────────────────────────────────────────────────────────

salario = float(input("Salário atual: "))
percentual = float(input("Percentual de reajuste (%): "))

aumento = salario * (percentual / 100)
novo_salario = salario + aumento

print(f"Valor do aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 13: ex13_consumo_combustivel.py
# ─────────────────────────────────────────────────────────────────────────

distancia = float(input("Distância percorrida (km): "))
combustivel = float(input("Combustível usado (litros): "))

consumo = distancia / combustivel
print(f"Consumo médio: {consumo:.2f} km/l")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 14: ex14_notas_conceito.py
# ─────────────────────────────────────────────────────────────────────────

nota1 = float(input("Nota bimestre 1 (peso 1): "))
nota2 = float(input("Nota bimestre 2 (peso 2): "))
nota3 = float(input("Nota bimestre 3 (peso 3): "))
nota4 = float(input("Nota bimestre 4 (peso 4): "))

media_ponderada = (nota1 * 1 + nota2 * 2 + nota3 * 3 + nota4 * 4) / (1 + 2 + 3 + 4)
print(f"Média ponderada: {media_ponderada:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 15: ex15_tabuada_fixa.py
# ─────────────────────────────────────────────────────────────────────────

numero = int(input("Digite um número: "))

print(f"{numero} x  1 = {numero * 1}")
print(f"{numero} x  2 = {numero * 2}")
print(f"{numero} x  3 = {numero * 3}")
print(f"{numero} x  4 = {numero * 4}")
print(f"{numero} x  5 = {numero * 5}")
print(f"{numero} x  6 = {numero * 6}")
print(f"{numero} x  7 = {numero * 7}")
print(f"{numero} x  8 = {numero * 8}")
print(f"{numero} x  9 = {numero * 9}")
print(f"{numero} x 10 = {numero * 10}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 16: ex16_celsius_fahrenheit.py
# ─────────────────────────────────────────────────────────────────────────

celsius = float(input("Temperatura em Celsius: "))

fahrenheit = celsius * 9/5 + 32
kelvin = celsius + 273.15

print(f"Fahrenheit: {fahrenheit:.2f} °F")
print(f"Kelvin: {kelvin:.2f} K")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 17: ex17_desconto.py
# ─────────────────────────────────────────────────────────────────────────

preco = float(input("Preço original: "))
percentual_desconto = float(input("Desconto (%): "))

valor_desconto = preco * (percentual_desconto / 100)
preco_final = preco - valor_desconto

print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Preço final: R$ {preco_final:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 18: ex18_digitos_numero.py
# ─────────────────────────────────────────────────────────────────────────

numero = int(input("Digite um número de 3 dígitos: "))

centena = numero // 100
resto = numero % 100
dezena = resto // 10
unidade = resto % 10

print(f"Centena: {centena}")
print(f"Dezena: {dezena}")
print(f"Unidade: {unidade}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 19: ex19_velocidade_media.py
# ─────────────────────────────────────────────────────────────────────────

distancia = float(input("Distância (km): "))
horas = int(input("Horas: "))
minutos = int(input("Minutos: "))

tempo_total = horas + minutos / 60
velocidade = distancia / tempo_total

print(f"Velocidade média: {velocidade:.2f} km/h")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 20: ex20_investimento.py
# ─────────────────────────────────────────────────────────────────────────

capital = float(input("Capital inicial: "))
taxa = float(input("Taxa mensal (%): "))
meses = int(input("Meses: "))

taxa_decimal = taxa / 100

m_simples = capital * (1 + taxa_decimal * meses)
m_compostos = capital * ((1 + taxa_decimal) ** meses)

print(f"Juros simples:   R$ {m_simples:.2f}")
print(f"Juros compostos: R$ {m_compostos:.2f}")


# ============================================================================
# 🔴 NÍVEL DIFÍCIL
# ============================================================================

# ─────────────────────────────────────────────────────────────────────────
# Exercício 21: ex21_calculadora_completa.py
# ─────────────────────────────────────────────────────────────────────────

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

soma = a + b
subtracao = a - b
multiplicacao = a * b
divisao = a / b
divisao_inteira = a // b
resto = a % b
potencia = a ** b

print("╔══════════════════════════════╗")
print("║   CALCULADORA COMPLETA       ║")
print("╠══════════════════════════════╣")
print(f"║ a = {a:.1f}   |   b = {b:.1f}" + " " * (18 - len(f"b = {b:.1f}")) + "║")
print("╠══════════════════════════════╣")
print(f"║ Soma:            {soma:>7.2f}       ║")
print(f"║ Subtração:       {subtracao:>7.2f}       ║")
print(f"║ Multiplicação:   {multiplicacao:>7.2f}       ║")
print(f"║ Divisão:         {divisao:>7.2f}       ║")
print(f"║ Divisão inteira: {divisao_inteira:>7.2f}       ║")
print(f"║ Resto:           {resto:>7.2f}       ║")
print(f"║ Potência:        {potencia:>7.2f}       ║")
print("╚══════════════════════════════╝")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 22: ex22_conversor_bases.py
# ─────────────────────────────────────────────────────────────────────────

numero = int(input("Digite um número inteiro: "))

binario = bin(numero)[2:]
octal = oct(numero)[2:]
hexadecimal = hex(numero)[2:]

print(f"Decimal:     {numero}")
print(f"Binário:     {binario}")
print(f"Octal:       {octal}")
print(f"Hexadecimal: {hexadecimal}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 23: ex23_equacao_segundo_grau.py
# ─────────────────────────────────────────────────────────────────────────

a = float(input("Coeficiente a: "))
b = float(input("Coeficiente b: "))
c = float(input("Coeficiente c: "))

delta = (b ** 2) - (4 * a * c)
raiz_delta = delta ** 0.5

x1 = (-b + raiz_delta) / (2 * a)
x2 = (-b - raiz_delta) / (2 * a)

print(f"Δ = {delta:.2f}")
print(f"x1 = {x1:.2f}")
print(f"x2 = {x2:.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 24: ex24_folha_pagamento.py
# ─────────────────────────────────────────────────────────────────────────

nome = input("Nome: ")
salario_bruto = float(input("Salário bruto: "))
dependentes = int(input("Número de dependentes: "))

inss = salario_bruto * 0.11
desc_dependentes = dependentes * 150
salario_liquido = salario_bruto - inss - desc_dependentes

print("─" * 33)
print(f"Funcionário:       {nome}")
print(f"Salário bruto:     R$ {salario_bruto:>7.2f}")
print(f"Desconto INSS:     R$ {inss:>7.2f}")
print(f"Desc. dependentes: R$ {desc_dependentes:>7.2f}")
print("─" * 33)
print(f"Salário líquido:   R$ {salario_liquido:>7.2f}")


# ─────────────────────────────────────────────────────────────────────────
# Exercício 25: ex25_mini_relatorio.py
# ─────────────────────────────────────────────────────────────────────────

# Inicialização
total_geral = 0

# Produto 1
nome1 = input("Produto 1 - Nome: ")
preco1 = float(input("Produto 1 - Preço unitário: "))
quantidade1 = int(input("Produto 1 - Quantidade: "))
total1 = preco1 * quantidade1
total_geral += total1

# Produto 2
nome2 = input("Produto 2 - Nome: ")
preco2 = float(input("Produto 2 - Preço unitário: "))
quantidade2 = int(input("Produto 2 - Quantidade: "))
total2 = preco2 * quantidade2
total_geral += total2

# Produto 3
nome3 = input("Produto 3 - Nome: ")
preco3 = float(input("Produto 3 - Preço unitário: "))
quantidade3 = int(input("Produto 3 - Quantidade: "))
total3 = preco3 * quantidade3
total_geral += total3

# Relatório
print("\n╔══════════════════════════════════════════════╗")
print("║            RELATÓRIO DE VENDAS               ║")
print("╠══════════╦══════════╦══════════╦═════════════╣")
print("║ Produto  ║  Preço   ║  Qtd.    ║    Total    ║")
print("╠══════════╬══════════╬══════════╬═════════════╣")

print(f"║ {nome1:<8} ║ R$ {preco1:>6.2f} ║ {quantidade1:>7}  ║ R$ {total1:>8.2f}  ║")
print(f"║ {nome2:<8} ║ R$ {preco2:>6.2f} ║ {quantidade2:>7}  ║ R$ {total2:>8.2f}  ║")
print(f"║ {nome3:<8} ║ R$ {preco3:>6.2f} ║ {quantidade3:>7}  ║ R$ {total3:>8.2f}  ║")

print(" ╠══════════╩══════════╩══════════╬═════════════╣")
print(f" ║                    TOTAL GERAL ║ R$ {total_geral:>8.2f} ║")
print(" ╚════════════════════════════════╩═════════════╝")

