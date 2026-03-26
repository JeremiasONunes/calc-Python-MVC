# PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga Horária Total:** 140 horas
**Carga Horária da UC:** 21 horas

**Docente:** ___________________________

---

## PLANO DE AULA – Lógica de Programação: Condicionais, Laços e Listas

📌 **Disciplina:** UC 5 — Desenvolver Aplicações Desktop
👨🏫 **Mentor(a):** ___________________________
📆 **Data:** ___________ / Aula nº 2
⏰ **Duração:** 3 horas (180 minutos)

---

## 📖 Planejamento

### 📌 Conteúdo Formativo
- Revisão de variáveis, tipos e operadores (Aula 1)
- Estruturas condicionais: `if`, `elif`, `else` e operadores de comparação
- Laço `for` com `range()` e iteração sobre listas
- Laço `while` com condição de parada e `break`
- Listas: criação, acesso por índice, `append()`, `len()`, `min()`, `max()`
- Dicionários: criação, acesso por chave, iteração com `.items()`

### 🎯 Objetivo Geral
Desenvolver raciocínio lógico com estruturas de controle de fluxo (`if/elif/else`, `for`, `while`) e trabalhar com listas e dicionários como estruturas de dados fundamentais — construindo a base lógica necessária para implementar as regras de negócio da calculadora.

### 💡 Habilidades e Competências
✅ Escrever estruturas condicionais para tomar decisões no código
✅ Utilizar laços `for` e `while` para repetir blocos de código com controle de parada
✅ Armazenar e manipular coleções de dados com listas e dicionários
✅ Construir um menu interativo no terminal combinando `while` e `if`
✅ Aplicar funções nativas (`min`, `max`, `len`, `append`) sobre listas

### 📌 Materiais Necessários
📌 Computadores com Python e VS Code configurados (Aula 1)
📌 Arquivo `calculadora_terminal.py` produzido na Aula 1
📌 Projetor para demonstrações ao vivo de código
📌 Lista de exercícios práticos (`exercicios_aula2.md`)

---

## 🎓 Estratégias de Ensino e Aprendizagem

### Introdução e Contextualização (15 minutos)
**Metodologia Ativa — Revisão Ativa (Quiz no Terminal):**
O docente projeta 5 perguntas rápidas. Os alunos respondem digitando diretamente no terminal do VS Code — sem criar arquivo, apenas usando o modo interativo (`python` no terminal). Perguntas sugeridas:

```python
# 1. Qual o tipo de: x = input("Digite: ")  ?
# 2. O que imprime: print(10 // 3) ?
# 3. O que imprime: print(10 % 3) ?
# 4. Como converter a string "7.5" para float?
# 5. O que imprime: print(f"{2 ** 8}") ?
```

Após cada resposta, o docente executa ao vivo para confirmar. Serve como diagnóstico rápido de quem consolidou a Aula 1.

---

### **Tópico 1: Estruturas Condicionais — if / elif / else (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Questionamento Socrático:**
O docente constrói ao vivo um classificador de situação escolar, fazendo perguntas antes de digitar cada linha:

```python
nota = float(input("Digite a nota do aluno (0 a 10): "))

if nota >= 9:
    situacao = "Excelente"
elif nota >= 7:
    situacao = "Aprovado"
elif nota >= 5:
    situacao = "Recuperação"
else:
    situacao = "Reprovado"

print(f"Nota: {nota:.1f} | Situação: {situacao}")
```

Perguntas durante a demonstração:
- *"O que acontece se a nota for exatamente 7? Qual bloco executa?"*
- *"Por que usamos `elif` e não vários `if`? Qual a diferença?"*
- *"O que acontece se digitarmos uma nota negativa?"*

Em seguida demonstra operadores de comparação (`==`, `!=`, `>`, `<`, `>=`, `<=`) e operadores lógicos (`and`, `or`, `not`):

```python
idade = int(input("Idade: "))
tem_carteira = input("Tem carteira? (s/n): ") == "s"

if idade >= 18 and tem_carteira:
    print("Pode dirigir")
elif idade >= 18 and not tem_carteira:
    print("Maior de idade, mas sem carteira")
else:
    print("Menor de idade")
```

#### 📌 Atividade Prática 1:
🎯 **Objetivo:** Escrever condicionais encadeadas para classificar dados de entrada.
📝 **Tarefa:**
- **Metodologia Ativa — Resolução de Problemas:**
O aluno cria o arquivo `classificador.py` com **três classificadores** em sequência:

**Classificador 1 — IMC:**
Leia peso e altura, calcule o IMC e classifique:
- IMC < 18.5 → Abaixo do peso
- 18.5 ≤ IMC < 25 → Peso normal
- 25 ≤ IMC < 30 → Sobrepeso
- IMC ≥ 30 → Obesidade

**Classificador 2 — Triângulo:**
Leia três lados e classifique o triângulo em: Equilátero, Isósceles ou Escaleno.

**Classificador 3 — Ano bissexto:**
Leia um ano e informe se é bissexto.
> 💡 Bissexto: divisível por 4, exceto centenários — salvo se divisível por 400.

**Parte do Projeto Construída:** Lógica de decisão — base para o Controller da calculadora identificar qual operação executar (`if label == "C"`, `elif label == "⌫"`, etc.).

---

### **Tópico 2: Laço for e range() (30 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding Progressivo:**
O docente demonstra o `for` em três níveis de complexidade crescente:

```python
# Nível 1 — iteração simples
for i in range(5):
    print(i)           # 0, 1, 2, 3, 4

# Nível 2 — range com início, fim e passo
for i in range(1, 11, 2):
    print(i)           # 1, 3, 5, 7, 9

# Nível 3 — tabuada formatada
numero = int(input("Tabuada de: "))
for i in range(1, 11):
    print(f"{numero} x {i:2d} = {numero * i:3d}")
```

Em seguida demonstra iteração sobre uma lista:

```python
frutas = ["maçã", "banana", "laranja", "uva"]

for fruta in frutas:
    print(fruta)

# Com índice usando enumerate
for i, fruta in enumerate(frutas):
    print(f"{i+1}. {fruta}")
```

#### 📌 Atividade Prática 2:
🎯 **Objetivo:** Usar `for` e `range()` para resolver problemas com repetição controlada.
📝 **Tarefa:**
- **Metodologia Ativa — Aprendizagem Baseada em Projetos (mini):**
O aluno cria o arquivo `lacos_for.py` com os três programas abaixo:

**Programa 1 — Tabuada completa:**
Leia um número e exiba a tabuada de 1 a 10 formatada.

**Programa 2 — Soma de intervalo:**
Leia dois números `a` e `b` e exiba a soma de todos os inteiros entre `a` e `b` (inclusive).

```
De: 1   Até: 100
Soma: 5050
```

**Programa 3 — Estrelas em escada:**
Leia um número `n` e exiba uma escada de estrelas com `n` degraus:

```
n = 5
*
**
***
****
*****
```

**Parte do Projeto Construída:** Lógica de iteração — usada no Controller para percorrer o `LAYOUT` e registrar os eventos de cada botão com `for row in LAYOUT: for label in row:`.

---

### **Tópico 3: Laço while e Menu Interativo (35 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Erro Intencional (Loop Infinito):**
O docente demonstra o `while` e propositalmente cria um loop infinito para mostrar como identificar e interromper com `Ctrl+C`:

```python
# LOOP INFINITO — demonstração de erro comum
contador = 0
while contador < 5:
    print(contador)
    # esqueceu de incrementar! → Ctrl+C para parar

# CORRETO
contador = 0
while contador < 5:
    print(contador)
    contador += 1

# while com break
while True:
    entrada = input("Digite 'sair' para encerrar: ")
    if entrada == "sair":
        break
    print(f"Você digitou: {entrada}")
```

Em seguida constrói ao vivo o menu interativo da calculadora:

```python
print("=== CALCULADORA TERMINAL ===")

while True:
    print("\n1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "0":
        print("Encerrando...")
        break
    elif opcao in ("1", "2", "3", "4"):
        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))

        if opcao == "1":
            print(f"Resultado: {a + b:.2f}")
        elif opcao == "2":
            print(f"Resultado: {a - b:.2f}")
        elif opcao == "3":
            print(f"Resultado: {a * b:.2f}")
        elif opcao == "4":
            if b == 0:
                print("Erro: divisão por zero!")
            else:
                print(f"Resultado: {a / b:.2f}")
    else:
        print("Opção inválida! Tente novamente.")
```

Pergunta à turma: *"Onde neste código vocês reconhecem a lógica que usaremos no Controller da calculadora?"*

#### 📌 Atividade Prática 3:
🎯 **Objetivo:** Construir um menu interativo completo com `while`, `if/elif/else` e tratamento de entrada inválida.
📝 **Tarefa:**
- **Metodologia Ativa — Aprendizagem Baseada em Projetos:**
O aluno expande o `calculadora_terminal.py` da Aula 1, transformando-o em um menu interativo com as seguintes regras:

- O menu deve continuar aparecendo até o usuário escolher sair
- Deve aceitar as opções: `+`, `-`, `*`, `/`, `(` e `)` como entrada
- Deve tratar divisão por zero com mensagem de erro
- Deve tratar opção inválida sem encerrar o programa
- Deve exibir um histórico simples das últimas 3 operações realizadas

```
=== CALCULADORA ===
Operações: + | - | * | / | sair

Operador: +
Número 1: 10
Número 2: 5
Resultado: 10.0 + 5.0 = 15.00

Operador: /
Número 1: 8
Número 2: 0
Erro: divisão por zero!

Operador: sair
Encerrando calculadora...

Histórico:
1. 10.0 + 5.0 = 15.00
```

**Parte do Projeto Construída:** Menu interativo com `while` + `if` — lógica idêntica ao método `_on_press()` do Controller, que decide qual ação executar com base no botão pressionado.

---

### **Tópico 4: Listas e Dicionários (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding Comparativo:**
O docente demonstra listas e dicionários lado a lado, mostrando quando usar cada um:

```python
# LISTAS — coleção ordenada, acesso por índice
notas = [7.5, 8.0, 6.5, 9.0, 5.5]

print(notas[0])          # 7.5 → primeiro elemento
print(notas[-1])         # 5.5 → último elemento
print(len(notas))        # 5   → tamanho
print(min(notas))        # 5.5 → menor valor
print(max(notas))        # 9.0 → maior valor
print(sum(notas))        # 36.5 → soma total

notas.append(10.0)       # adiciona ao final
notas.sort()             # ordena em ordem crescente
print(notas)

# Iterando com for
for nota in notas:
    print(f"Nota: {nota:.1f}")

# DICIONÁRIOS — coleção chave:valor
aluno = {
    "nome": "Carlos",
    "idade": 20,
    "notas": [7.5, 8.0, 9.0]
}

print(aluno["nome"])          # Carlos
print(aluno["notas"][1])      # 8.0

# Iterando sobre dicionário
for chave, valor in aluno.items():
    print(f"{chave}: {valor}")
```

Conexão com o projeto: *"No projeto calculadora, o `LABEL_MAP` é um dicionário que mapeia o rótulo do botão para o nome do arquivo PNG. O `LAYOUT` é uma lista de listas que define a grade de botões."*

#### 📌 Atividade Prática 4:
🎯 **Objetivo:** Manipular listas para coletar, processar e exibir conjuntos de dados.
📝 **Tarefa:**
- **Metodologia Ativa — Resolução de Problemas em Dupla:**
O aluno cria o arquivo `analise_notas.py`:

O programa deve:
1. Pedir ao usuário quantos alunos serão cadastrados
2. Para cada aluno, ler nome e nota
3. Armazenar os dados em uma lista de dicionários
4. Ao final, exibir:
   - Maior nota e nome do aluno
   - Menor nota e nome do aluno
   - Média da turma
   - Lista de aprovados (nota ≥ 7) e reprovados (nota < 7)

```
Quantos alunos? 3
Aluno 1 - Nome: Ana    | Nota: 9.0
Aluno 2 - Nome: Bruno  | Nota: 5.5
Aluno 3 - Nome: Carla  | Nota: 7.5

══════════════════════════
  RESULTADO DA TURMA
══════════════════════════
Maior nota:  Ana   → 9.0
Menor nota:  Bruno → 5.5
Média:       7.33

Aprovados:   Ana, Carla
Reprovados:  Bruno
```

**Parte do Projeto Construída:** Manipulação de listas e dicionários — estruturas usadas diretamente no `LAYOUT` (lista de listas) e no `LABEL_MAP` (dicionário) da View da calculadora.

---

### Encerramento e Reflexão (20 minutos)

#### 📌 Discussão em grupo:
**Metodologia Ativa — Mapa de Conexões:**
O docente desenha no quadro o diagrama do Controller da calculadora e pede à turma que identifique onde cada estrutura aprendida hoje aparece:

```
_on_press(label)
    │
    ├── if label == "C"       ← condicional
    ├── elif label == "⌫"    ← condicional encadeada
    ├── elif label == "="     ← condicional encadeada
    └── else → append(label)  ← caso padrão

_bind_buttons()
    for row in LAYOUT:        ← laço for
        for label in row:     ← laço for aninhado

LABEL_MAP = { "+": "plus" }  ← dicionário
LAYOUT    = [["C","⌫",...]]  ← lista de listas
```

Pergunta final: *"Qual estrutura desta aula você achou mais difícil? Por quê?"*

#### 📌 Desafio para a próxima aula:
**Metodologia Ativa — Aprendizagem Autônoma:**
O aluno deve resolver em casa **5 exercícios** da lista `exercicios_aula2.md` e trazer prontos para a Aula 3. O docente orienta: *"Na próxima aula vamos aprender funções — tente pensar em como você dividiria o menu da calculadora em funções menores e mais organizadas."*

---

### 📌 Objetos de Aprendizagem
📝 **Materiais Didáticos Utilizados:**
- Arquivo `exercicios_aula2.md` com 25 exercícios práticos (fácil, médio, difícil)
- Código-fonte das demonstrações: `classificador.py`, `lacos_for.py`, `calculadora_terminal.py`, `analise_notas.py`
- Quadro branco com diagrama de conexão entre estruturas da aula e o projeto
- Documentação oficial Python — estruturas de controle: [https://docs.python.org/pt-br/3/tutorial/controlflow.html](https://docs.python.org/pt-br/3/tutorial/controlflow.html)

---

## 🎯 Avaliação

### **Avaliação Formativa (Durante a aula):**
✅ Participação no quiz de revisão da Aula 1 no terminal interativo
✅ Entrega dos arquivos `classificador.py`, `lacos_for.py` e `analise_notas.py` ao final da aula
✅ Expansão correta do `calculadora_terminal.py` com menu interativo e histórico
✅ Identificação das estruturas da aula no diagrama do Controller durante a discussão final

### **Avaliação Somativa (Entregáveis):**
✅ `calculadora_terminal.py` com menu `while`, tratamento de divisão por zero e histórico de operações
✅ `analise_notas.py` com lista de dicionários, maior, menor, média, aprovados e reprovados
✅ 5 exercícios da lista resolvidos e entregues na Aula 3

### **Critérios de Qualidade:**
- **Excelente (9-10):** Todos os arquivos funcionam sem erros, menu trata todas as entradas inválidas, histórico implementado, resolve exercícios do nível difícil
- **Bom (7-8):** Arquivos funcionam com pequenos ajustes, menu funciona mas sem histórico, resolve exercícios de nível médio
- **Satisfatório (6-7):** Menu básico funciona com auxílio do docente, `analise_notas.py` sem a parte de aprovados/reprovados, resolve exercícios de nível fácil
- **Insatisfatório (<6):** Não conclui o menu interativo ou não compreende a diferença entre `for` e `while`

---

## 🎓 Conclusão

### **Aprendizado Esperado:**

🎯 **Conhecimento Técnico:**
- Sabe escrever condicionais simples e encadeadas com `if/elif/else` e operadores lógicos
- Compreende a diferença entre `for` (iterações contadas) e `while` (iterações condicionais)
- Conhece as operações fundamentais de listas (`append`, `min`, `max`, `len`, `sort`) e dicionários

🎯 **Aplicação Prática:**
- Constrói menus interativos no terminal com controle de fluxo completo
- Armazena e processa coleções de dados com listas de dicionários
- Identifica e corrige loops infinitos usando o depurador do VS Code

🎯 **Competências Profissionais:**
- Desenvolve raciocínio lógico para decompor problemas em estruturas de controle
- Colabora com colegas na resolução de problemas em dupla
- Conecta os conceitos aprendidos com o projeto real que será desenvolvido nas próximas aulas

### **Conexão com o Projeto:**
As estruturas desta aula aparecem diretamente no projeto calculadora. O `if/elif/else` é o núcleo do método `_on_press()` do Controller. O `for` aninhado percorre o `LAYOUT` para registrar os eventos dos botões. O dicionário `LABEL_MAP` mapeia rótulos para nomes de arquivo. A lista `LAYOUT` organiza os botões em linhas e colunas. O `while True` com `break` é o padrão do `mainloop()` do tkinter.

### **Preparação para Próxima Aula:**
O `calculadora_terminal.py` com menu interativo será refatorado na Aula 3 com funções — cada operação e cada bloco do menu se tornará uma função independente, demonstrando na prática o princípio de responsabilidade única que fundamenta a arquitetura MVC.
