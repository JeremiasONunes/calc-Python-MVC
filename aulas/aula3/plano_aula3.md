# PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga Horária Total:** 140 horas
**Carga Horária da UC:** 21 horas

**Docente:** ___________________________

---

## PLANO DE AULA – Funções e Tratamento de Exceções

📌 **Disciplina:** UC 5 — Desenvolver Aplicações Desktop
👨🏫 **Mentor(a):** ___________________________
📆 **Data:** ___________ / Aula nº 3
⏰ **Duração:** 3 horas (180 minutos)

---

## 📖 Planejamento

### 📌 Conteúdo Formativo
- Funções: definição com `def`, parâmetros, retorno e escopo de variáveis
- Funções com valor padrão de parâmetro e múltiplos retornos
- Tratamento de exceções: `try`, `except`, `else` e `finally`
- Exceções específicas: `ZeroDivisionError`, `ValueError`, `TypeError`
- Refatoração: transformar código procedural em funções reutilizáveis
- Boas práticas: nomes descritivos, responsabilidade única por função

### 🎯 Objetivo Geral
Compreender funções como blocos reutilizáveis de código com responsabilidade única, aplicar parâmetros e retornos, e tratar erros com `try/except` — refatorando a calculadora do terminal construída nas aulas anteriores e preparando o aluno para implementar o `model.py` do projeto.

### 💡 Habilidades e Competências
✅ Definir e chamar funções com parâmetros e retorno de valores
✅ Compreender o escopo de variáveis locais e globais
✅ Aplicar `try/except` para capturar e tratar exceções específicas
✅ Refatorar código procedural em funções com responsabilidade única
✅ Reconhecer o princípio de separação de responsabilidades como base do MVC

### 📌 Materiais Necessários
📌 Computadores com Python e VS Code configurados
📌 Arquivo `calculadora_terminal.py` produzido e expandido nas Aulas 1 e 2
📌 Projetor para demonstrações ao vivo de código
📌 Lista de exercícios práticos (`exercicios_aula3.md`)

---

## 🎓 Estratégias de Ensino e Aprendizagem

### Introdução e Contextualização (15 minutos)
**Metodologia Ativa — Problema Disparador:**
O docente projeta o `calculadora_terminal.py` da Aula 2 completo na tela e faz a pergunta:

*"Imaginem que o cliente pediu para mudar o comportamento da divisão: agora ela deve retornar sempre com 4 casas decimais. Quantos lugares do código precisaríamos alterar?"*

Os alunos identificam que a lógica de divisão está repetida ou espalhada. O docente então apresenta o conceito de função como solução: *"Se a divisão fosse uma função, mudaríamos em um único lugar."*

Em seguida apresenta a analogia com o projeto: *"O `model.py` da nossa calculadora é exatamente isso — uma função `evaluate()` que concentra toda a lógica de cálculo em um único lugar. Hoje vamos aprender a construir isso."*

---

### **Tópico 1: Definindo e Chamando Funções (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding Evolutivo:**
O docente constrói funções em quatro etapas progressivas, partindo do mais simples ao mais completo:

```python
# Etapa 1 — função sem parâmetros e sem retorno
def saudacao():
    print("Olá! Bem-vindo à calculadora.")

saudacao()   # chamando a função

# Etapa 2 — função com parâmetros
def saudacao_personalizada(nome):
    print(f"Olá, {nome}! Bem-vindo à calculadora.")

saudacao_personalizada("Ana")

# Etapa 3 — função com retorno
def somar(a, b):
    return a + b

resultado = somar(10, 5)
print(f"Soma: {resultado}")

# Etapa 4 — parâmetro com valor padrão
def potencia(base, expoente=2):
    return base ** expoente

print(potencia(3))      # 9  → usa expoente padrão
print(potencia(3, 3))   # 27 → usa expoente informado
```

Pergunta à turma após cada etapa: *"O que muda? O que ganhamos com o retorno?"*

Em seguida demonstra escopo de variáveis — ponto de confusão comum:

```python
x = 10   # variável global

def minha_funcao():
    x = 20   # variável LOCAL — não afeta o x global
    print(f"Dentro da função: x = {x}")

minha_funcao()
print(f"Fora da função: x = {x}")   # ainda é 10
```

#### 📌 Atividade Prática 1:
🎯 **Objetivo:** Escrever funções com parâmetros e retorno para as quatro operações básicas.
📝 **Tarefa:**
- **Metodologia Ativa — Refatoração Guiada:**
O aluno cria o arquivo `operacoes.py` com uma função para cada operação aritmética. Cada função deve receber dois parâmetros e retornar o resultado:

```python
def somar(a, b):      ...
def subtrair(a, b):   ...
def multiplicar(a, b): ...
def dividir(a, b):    ...  # por enquanto sem tratamento de erro
```

Ao final, o aluno deve chamar cada função e exibir os resultados formatados com f-string:

```
somar(10, 3)       → 13.00
subtrair(10, 3)    →  7.00
multiplicar(10, 3) → 30.00
dividir(10, 3)     →  3.33
```

**Parte do Projeto Construída:** As quatro funções de operação são a versão simplificada do `evaluate()` do `model.py` — mesma lógica, mesma responsabilidade.

---

### **Tópico 2: Tratamento de Exceções com try/except (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Erro Real:**
O docente provoca erros reais no terminal e mostra como o `try/except` os captura:

```python
# Sem tratamento — programa encerra com erro
resultado = 10 / 0          # ZeroDivisionError
numero = int("abc")         # ValueError
lista = [1, 2, 3]
print(lista[10])            # IndexError
```

Em seguida demonstra o tratamento progressivo:

```python
# Captura genérica (não recomendada, mas útil para entender)
try:
    resultado = 10 / 0
except Exception as e:
    print(f"Erro: {e}")

# Captura específica (recomendada)
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Erro: divisão por zero!")

# Múltiplas exceções
try:
    numero = int(input("Digite um número: "))
    resultado = 100 / numero
    print(f"Resultado: {resultado:.2f}")
except ZeroDivisionError:
    print("Erro: divisão por zero!")
except ValueError:
    print("Erro: entrada inválida! Digite apenas números.")

# else e finally
try:
    numero = int(input("Digite um número: "))
    resultado = 100 / numero
except ZeroDivisionError:
    print("Erro: divisão por zero!")
except ValueError:
    print("Erro: valor inválido!")
else:
    print(f"Resultado: {resultado:.2f}")   # executa só se não houve erro
finally:
    print("Operação finalizada.")          # executa sempre
```

Pergunta à turma: *"Onde no `model.py` da calculadora vocês acham que usaremos `try/except`?"* — mostrar o `evaluate()` como resposta.

#### 📌 Atividade Prática 2:
🎯 **Objetivo:** Adicionar tratamento de exceções às funções de operação criadas na Atividade 1.
📝 **Tarefa:**
- **Metodologia Ativa — Refatoração com Segurança:**
O aluno refatora o arquivo `operacoes.py`, adicionando `try/except` às funções:

```python
def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Erro: divisão por zero"

def converter_numero(texto):
    try:
        return float(texto)
    except ValueError:
        return None   # retorna None se a conversão falhar
```

Em seguida cria a função `calcular(a, operador, b)` que recebe dois números e um operador e chama a função correta:

```python
def calcular(a, operador, b):
    if operador == "+":
        return somar(a, b)
    elif operador == "-":
        return subtrair(a, b)
    elif operador == "*":
        return multiplicar(a, b)
    elif operador == "/":
        return dividir(a, b)
    else:
        return "Erro: operador inválido"

# Testando
print(calcular(10, "+", 5))    # 15.0
print(calcular(10, "/", 0))    # Erro: divisão por zero
print(calcular(10, "?", 5))    # Erro: operador inválido
```

**Parte do Projeto Construída:** A função `calcular()` é a versão direta do método `evaluate()` da classe `CalculatorModel` — mesma estrutura de decisão, mesmo tratamento de erros.

---

### **Tópico 3: Refatorando a Calculadora com Funções (35 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Refatoração ao Vivo (Before & After):**
O docente projeta lado a lado o código procedural da Aula 2 e a versão refatorada com funções, destacando as diferenças:

```python
# ANTES — código procedural (Aula 2)
while True:
    opcao = input("Operador: ")
    if opcao == "sair":
        break
    a = float(input("Número 1: "))
    b = float(input("Número 2: "))
    if opcao == "+":
        print(f"Resultado: {a + b:.2f}")
    elif opcao == "/":
        if b == 0:
            print("Erro: divisão por zero!")
        else:
            print(f"Resultado: {a / b:.2f}")
    # ... mais 30 linhas misturadas

# DEPOIS — com funções (Aula 3)
def ler_numero(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Entrada inválida! Digite um número.")

def exibir_menu():
    print("\nOperações: + | - | * | / | sair")

def processar(a, operador, b):
    return calcular(a, operador, b)

def executar_calculadora():
    historico = []
    while True:
        exibir_menu()
        operador = input("Operador: ")
        if operador == "sair":
            break
        a = ler_numero("Número 1: ")
        b = ler_numero("Número 2: ")
        resultado = processar(a, operador, b)
        print(f"Resultado: {resultado}")
        historico.append(f"{a} {operador} {b} = {resultado}")

executar_calculadora()
```

Pergunta: *"Qual versão é mais fácil de manter? E se precisarmos adicionar o operador `%`?"*

#### 📌 Atividade Prática 3:
🎯 **Objetivo:** Refatorar o `calculadora_terminal.py` completo usando funções com responsabilidade única.
📝 **Tarefa:**
- **Metodologia Ativa — Aprendizagem Baseada em Projetos:**
O aluno cria o arquivo `calculadora_funcoes.py` refatorando completamente o menu da Aula 2. O programa deve ser organizado nas seguintes funções:

| Função | Responsabilidade |
|--------|-----------------|
| `somar(a, b)` | Retorna a soma |
| `subtrair(a, b)` | Retorna a subtração |
| `multiplicar(a, b)` | Retorna a multiplicação |
| `dividir(a, b)` | Retorna a divisão com try/except |
| `calcular(a, op, b)` | Decide qual função chamar |
| `ler_numero(msg)` | Lê e valida entrada numérica com try/except |
| `exibir_menu()` | Exibe as opções disponíveis |
| `exibir_historico(hist)` | Exibe as últimas operações |
| `executar_calculadora()` | Orquestra o loop principal |

A função `executar_calculadora()` deve ser a única com `while True` e deve chamar todas as outras.

**Parte do Projeto Construída:** A estrutura de funções deste arquivo é o espelho direto da arquitetura MVC: `calcular()` → Model, `exibir_menu()` → View, `executar_calculadora()` → Controller.

---

### **Tópico 4: Validação de Entrada e Boas Práticas (30 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Análise Crítica:**
O docente demonstra a função de validação usada no `model.py` do projeto e explica cada decisão:

```python
# Validação por lista branca — técnica usada no model.py
def validar_expressao(expressao):
    """Verifica se a expressão contém apenas caracteres permitidos."""
    permitidos = set("0123456789+-*/().% ")
    return all(c in permitidos for c in expressao)

# Testando
print(validar_expressao("3+5*(2-1)"))          # True
print(validar_expressao("__import__('os')"))   # False
print(validar_expressao("3 + 5"))              # True

# Função evaluate completa — versão do model.py
def evaluate(expressao):
    """Avalia uma expressão matemática com segurança."""
    try:
        if not validar_expressao(expressao):
            raise ValueError("Expressão inválida")
        resultado = eval(expressao)
        return str(resultado)
    except ZeroDivisionError:
        return "Erro: divisão por zero"
    except Exception:
        return "Erro"

# Testando
print(evaluate("3+5"))          # 8
print(evaluate("10/0"))         # Erro: divisão por zero
print(evaluate("3+"))           # Erro
print(evaluate("abc"))          # Erro
```

O docente destaca: *"Esta função `evaluate()` é exatamente o método que está no `model.py` do nosso projeto. Vocês acabaram de entender como ele funciona por dentro."*

#### 📌 Atividade Prática 4:
🎯 **Objetivo:** Implementar a função `evaluate()` com validação e tratamento de erros — versão funcional do Model da calculadora.
📝 **Tarefa:**
- **Metodologia Ativa — Construção Guiada do Projeto:**
O aluno cria o arquivo `model_funcional.py` implementando as funções abaixo do zero, sem copiar — apenas com o enunciado como guia:

```python
def validar_expressao(expressao: str) -> bool:
    """Retorna True se todos os caracteres são permitidos."""
    ...

def evaluate(expressao: str) -> str:
    """Avalia a expressão e retorna o resultado ou mensagem de erro."""
    ...

def append(expressao: str, valor: str) -> str:
    """Retorna a expressão com o valor adicionado ao final."""
    ...

def clear() -> str:
    """Retorna uma string vazia."""
    ...

def backspace(expressao: str) -> str:
    """Retorna a expressão sem o último caractere."""
    ...
```

Ao final, o aluno testa todas as funções:

```python
expr = ""
expr = append(expr, "3")      # "3"
expr = append(expr, "+")      # "3+"
expr = append(expr, "5")      # "3+5"
print(evaluate(expr))         # "8"
expr = append(expr, "*2")
print(evaluate(expr))         # "16"
expr = backspace(expr)        # "3+5*"  → remove o "2"
expr = clear()                # ""
print(evaluate("10/0"))       # "Erro: divisão por zero"
```

**Parte do Projeto Construída:** Este arquivo é a versão funcional (sem classe) do `model.py` — na Aula 4 o aluno verá que basta envolver essas funções em uma classe para ter o Model completo do projeto.

---

### Encerramento e Reflexão (20 minutos)

#### 📌 Discussão em grupo:
**Metodologia Ativa — Linha do Tempo do Código:**
O docente desenha no quadro a evolução do código ao longo das três aulas:

```
Aula 1                Aula 2                    Aula 3
─────────────         ──────────────────        ──────────────────────
Variáveis e           Condicionais e            Funções e exceções
operadores            laços
                                                def somar(a, b)
a = 10                if opcao == "+":          def dividir(a, b)
b = 5                     resultado = a + b     def calcular(a, op, b)
resultado = a + b     elif opcao == "/":        def evaluate(expr)
print(resultado)          if b == 0: ...            └── validar
                          else: ...                 └── eval()
                                                    └── try/except
         ↓                    ↓                          ↓
    Código solto         Código com fluxo          Código organizado
                                                   → pronto para MVC
```

Pergunta final: *"O que mudou do código da Aula 1 para o de hoje? O que ganhámos com funções?"*

#### 📌 Desafio para a próxima aula:
**Metodologia Ativa — Preparação Antecipada:**
O aluno deve ler o arquivo `app/model.py` do projeto calculadora e responder por escrito:

1. Quais funções da Aula 3 se tornaram métodos da classe `CalculatorModel`?
2. Qual a diferença entre a função `evaluate()` de hoje e o método `evaluate()` do `model.py`?
3. O que é `self.expression`? Por que usamos `self` e não uma variável comum?

O docente orienta: *"Na próxima aula vamos apresentar a arquitetura MVC e transformar essas funções em uma classe — as respostas dessas perguntas serão o ponto de partida."*

---

### 📌 Objetos de Aprendizagem
📝 **Materiais Didáticos Utilizados:**
- Arquivo `exercicios_aula3.md` com 25 exercícios práticos (fácil, médio, difícil)
- Código-fonte das demonstrações: `operacoes.py`, `calculadora_funcoes.py`, `model_funcional.py`
- Arquivo `app/model.py` do projeto calculadora para leitura antecipada
- Quadro branco com linha do tempo da evolução do código (Aulas 1→2→3)
- Documentação oficial Python — funções: [https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)
- Documentação oficial Python — exceções: [https://docs.python.org/pt-br/3/tutorial/errors.html](https://docs.python.org/pt-br/3/tutorial/errors.html)

---

## 🎯 Avaliação

### **Avaliação Formativa (Durante a aula):**
✅ Participação na identificação do problema no código procedural durante a introdução
✅ Entrega dos arquivos `operacoes.py`, `calculadora_funcoes.py` e `model_funcional.py`
✅ Correto uso de `try/except` com exceções específicas (não apenas `Exception` genérico)
✅ Funções com responsabilidade única — nenhuma função fazendo mais de uma coisa

### **Avaliação Somativa (Entregáveis):**
✅ `calculadora_funcoes.py` com todas as 9 funções implementadas e funcionando
✅ `model_funcional.py` com `validate()`, `evaluate()`, `append()`, `clear()` e `backspace()` corretos
✅ Respostas escritas às 3 perguntas do desafio para a próxima aula
✅ 5 exercícios da lista resolvidos e entregues na Aula 4

### **Critérios de Qualidade:**
- **Excelente (9-10):** Todas as funções com responsabilidade única, `try/except` com exceções específicas, `model_funcional.py` completo e testado, resolve exercícios do nível difícil
- **Bom (7-8):** Funções implementadas com pequenos ajustes, usa `except Exception` genérico em alguns casos, `model_funcional.py` funciona parcialmente
- **Satisfatório (6-7):** Funções básicas implementadas com auxílio do docente, `try/except` presente mas sem especificidade, resolve exercícios de nível fácil
- **Insatisfatório (<6):** Não compreende a diferença entre função com e sem retorno, ou não implementa `try/except`

---

## 🎓 Conclusão

### **Aprendizado Esperado:**

🎯 **Conhecimento Técnico:**
- Sabe definir funções com `def`, parâmetros tipados e retorno explícito
- Compreende escopo de variáveis locais vs. globais
- Aplica `try/except/else/finally` com exceções específicas (`ZeroDivisionError`, `ValueError`)

🎯 **Aplicação Prática:**
- Refatora código procedural em funções com responsabilidade única
- Implementa validação de entrada por lista branca antes de processar dados
- Constrói a versão funcional completa do Model da calculadora sem usar classes

🎯 **Competências Profissionais:**
- Reconhece que código organizado em funções é mais fácil de manter e testar
- Desenvolve o hábito de tratar erros em vez de deixar o programa encerrar abruptamente
- Conecta os conceitos de função e responsabilidade única ao princípio de separação de camadas do MVC

### **Conexão com o Projeto:**
O arquivo `model_funcional.py` produzido nesta aula é a versão sem classe do `app/model.py` do projeto. As funções `validate()`, `evaluate()`, `append()`, `clear()` e `backspace()` se tornarão métodos da classe `CalculatorModel` na Aula 4. O aluno já conhece toda a lógica — falta apenas aprender a encapsulá-la em uma classe.

### **Preparação para Próxima Aula:**
O `model_funcional.py` será o ponto de partida da Aula 4. O docente mostrará que transformar funções em métodos de classe é uma mudança pequena de sintaxe com grande impacto de organização — introduzindo orientação a objetos de forma natural e contextualizada dentro do projeto MVC.
