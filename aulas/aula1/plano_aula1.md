# PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga Horária Total:** 140 horas
**Carga Horária da UC:** 21 horas

**Docente:** ___________________________

---

## PLANO DE AULA – Configurando o Ambiente e Primeiros Passos com Python

📌 **Disciplina:** UC 5 — Desenvolver Aplicações Desktop
👨🏫 **Mentor(a):** ___________________________
📆 **Data:** ___________ / Aula nº 1
⏰ **Duração:** 3 horas (180 minutos)

---

## 📖 Planejamento

### 📌 Conteúdo Formativo
- Instalação e configuração do Python 3 e VS Code
- Extensões essenciais do VS Code para desenvolvimento Python
- Variáveis: conceito, declaração e tipos de dados primitivos (`int`, `float`, `str`, `bool`)
- Entrada e saída de dados: `input()` e `print()`
- Operadores aritméticos: `+`, `-`, `*`, `/`, `//`, `%`, `**`

### 🎯 Objetivo Geral
Configurar o ambiente de desenvolvimento profissional com Python e VS Code, e escrever os primeiros programas em Python utilizando variáveis, tipos de dados, entrada/saída e operadores aritméticos — estabelecendo a base técnica para o desenvolvimento do projeto calculadora.

### 💡 Habilidades e Competências
✅ Instalar e configurar uma IDE profissional (VS Code) para desenvolvimento Python
✅ Identificar e utilizar os tipos de dados primitivos do Python
✅ Escrever programas simples com entrada, processamento e saída de dados
✅ Aplicar operadores aritméticos para resolver problemas matemáticos via código
✅ Utilizar o terminal integrado do VS Code para executar scripts Python

### 📌 Materiais Necessários
📌 Computadores com acesso à internet para download do Python e VS Code
📌 Projetor para demonstrações ao vivo de código
📌 Quadro branco e marcadores para diagramas e anotações
📌 Lista de exercícios práticos (arquivo `exercicios_aula1.md`)

---

## 🎓 Estratégias de Ensino e Aprendizagem

### Introdução e Contextualização (20 minutos)
**Metodologia Ativa — Tempestade de Ideias (Brainstorming):**
O docente inicia com perguntas para a turma: *"O que é uma IDE? Por que não programamos no Bloco de Notas? Quais IDEs vocês já ouviram falar?"*. As respostas são anotadas no quadro. Em seguida, apresenta o VS Code como a IDE escolhida para o projeto, justificando: terminal integrado, IntelliSense, extensões, leveza e uso amplo no mercado. Apresenta também o projeto final (calculadora desktop) como fio condutor de todas as aulas, mostrando o produto funcionando para gerar motivação.

---

### **Tópico 1: Instalação e Configuração do Ambiente (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Aprendizagem Baseada em Demonstração (Live Coding):**
O docente compartilha a tela e realiza ao vivo:
1. Download e instalação do Python 3 em [python.org](https://python.org) — atenção ao checkbox *"Add Python to PATH"*
2. Verificação no terminal: `python --version`
3. Download e instalação do VS Code em [code.visualstudio.com](https://code.visualstudio.com)
4. Instalação das extensões: **Python** (Microsoft), **Pylance**, **Code Runner**
5. Criação da pasta do projeto e abertura no VS Code
6. Criação do primeiro arquivo `hello.py` e execução via terminal integrado

#### 📌 Atividade Prática 1:
🎯 **Objetivo:** Garantir que todos os alunos têm o ambiente funcionando antes de avançar.
📝 **Tarefa:**
- **Metodologia Ativa — Aprendizagem entre Pares:**
Cada aluno instala Python e VS Code em seu computador seguindo os passos demonstrados. Alunos que concluírem primeiro auxiliam os colegas com dificuldades. Ao final, todos devem executar com sucesso o programa abaixo:

```python
print("Ambiente configurado com sucesso!")
print("Meu nome é: [seu nome]")
```

**Parte do Projeto Construída:** Ambiente de desenvolvimento pronto — base para todas as aulas seguintes.

---

### **Tópico 2: Variáveis e Tipos de Dados (35 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Questionamento:**
O docente demonstra ao vivo no VS Code, fazendo perguntas à turma durante a digitação:

```python
# Tipos de dados primitivos
nome = "Ana"          # str  → texto
idade = 20            # int  → número inteiro
altura = 1.65         # float → número decimal
ativo = True          # bool → verdadeiro/falso

# Verificando o tipo
print(type(nome))     # <class 'str'>
print(type(idade))    # <class 'int'>

# Conversão de tipos (casting)
numero_texto = "10"
numero_inteiro = int(numero_texto)
print(numero_inteiro + 5)  # 15
```

Pergunta à turma: *"O que acontece se tentarmos somar `'10' + 5` sem converter?"* — executa ao vivo para mostrar o `TypeError`.

#### 📌 Atividade Prática 2:
🎯 **Objetivo:** Fixar o conceito de variáveis, tipos e conversão de tipos.
📝 **Tarefa:**
- **Metodologia Ativa — Resolução de Problemas:**
O aluno escreve um programa `perfil.py` que armazena e exibe as informações abaixo:

```
Nome: [seu nome]
Idade: [sua idade]
Altura: [sua altura]
Ano de nascimento: [calculado com base na idade]
Daqui a 10 anos você terá: [calculado]
```

Todos os valores devem ser armazenados em variáveis com os tipos corretos. O ano de nascimento e a idade futura devem ser **calculados**, não digitados manualmente.

**Parte do Projeto Construída:** Compreensão de variáveis e tipos — base para armazenar a expressão matemática no `model.py`.

---

### **Tópico 3: Entrada de Dados e Operadores Aritméticos (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Erro Intencional:**
O docente demonstra `input()` e os operadores, incluindo um erro proposital para mostrar como depurar:

```python
# Entrada de dados
nome = input("Digite seu nome: ")
print("Olá,", nome)

# ERRO INTENCIONAL — o docente digita isso e pergunta: "O que vai acontecer?"
numero = input("Digite um número: ")
resultado = numero + 10   # TypeError!
print(resultado)

# CORREÇÃO
numero = int(input("Digite um número: "))
resultado = numero + 10
print("Resultado:", resultado)
```

Em seguida demonstra todos os operadores:

```python
a, b = 10, 3

print(a + b)   # 13  → adição
print(a - b)   # 7   → subtração
print(a * b)   # 30  → multiplicação
print(a / b)   # 3.333... → divisão real
print(a // b)  # 3   → divisão inteira
print(a % b)   # 1   → resto da divisão
print(a ** b)  # 1000 → potenciação
```

#### 📌 Atividade Prática 3:
🎯 **Objetivo:** Aplicar `input()`, conversão de tipos e operadores para construir uma mini calculadora no terminal.
📝 **Tarefa:**
- **Metodologia Ativa — Aprendizagem Baseada em Projetos (mini):**
O aluno cria o arquivo `calculadora_terminal.py`:

```
Digite o primeiro número: ___
Digite o segundo número: ___

Resultados:
Adição:           ___
Subtração:        ___
Multiplicação:    ___
Divisão:          ___
Divisão inteira:  ___
Resto:            ___
Potência:         ___
```

Todos os valores devem ser lidos com `input()`, convertidos para `float` e os resultados formatados com `f-string`.

**Parte do Projeto Construída:** Lógica de operações aritméticas — núcleo do que será implementado no `model.py` do projeto calculadora.

---

### **Tópico 4: Formatação de Saída com f-strings (25 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Comparação de Abordagens:**
O docente mostra três formas de formatar saída e discute qual é mais legível:

```python
nome = "Carlos"
nota = 8.5

# Forma 1 — concatenação (ruim)
print("Aluno: " + nome + " | Nota: " + str(nota))

# Forma 2 — .format() (ok)
print("Aluno: {} | Nota: {}".format(nome, nota))

# Forma 3 — f-string (recomendada)
print(f"Aluno: {nome} | Nota: {nota}")

# f-string com expressão
print(f"Nota arredondada: {nota:.1f}")
print(f"Aprovado: {nota >= 6}")
```

#### 📌 Atividade Prática 4:
🎯 **Objetivo:** Utilizar f-strings para formatar saídas profissionais.
📝 **Tarefa:**
- **Metodologia Ativa — Refatoração Guiada:**
O aluno revisita o `calculadora_terminal.py` da atividade anterior e refatora toda a saída usando f-strings com formatação de 2 casas decimais:

```python
print(f"Adição:          {a} + {b} = {a + b:.2f}")
print(f"Subtração:       {a} - {b} = {a - b:.2f}")
# ... e assim por diante
```

**Parte do Projeto Construída:** Formatação de resultados — padrão que será usado no display da calculadora para exibir resultados limpos ao usuário.

---

### Encerramento e Reflexão (20 minutos)

#### 📌 Discussão em grupo:
**Metodologia Ativa — Reflexão Estruturada (Think-Pair-Share):**
O docente projeta as perguntas abaixo. Cada aluno pensa individualmente por 2 minutos, discute com o colega ao lado por 2 minutos e depois compartilha com a turma:

- *"Por que escolhemos o VS Code e não outro editor?"*
- *"O que é uma variável? Como ela se relaciona com a memória do computador?"*
- *"O que acontece quando somamos uma `str` com um `int` sem converter? Por quê?"*
- *"Como o que aprendemos hoje aparecerá no projeto calculadora?"*

#### 📌 Desafio para a próxima aula:
**Metodologia Ativa — Aprendizagem Autônoma:**
O aluno deve resolver em casa **5 exercícios** da lista `exercicios_aula1.md` (à sua escolha entre os níveis fácil e médio) e trazer os arquivos `.py` prontos para a Aula 2. O docente orienta: *"Na próxima aula usaremos condicionais e laços — tente pensar em como você resolveria o exercício 10 da lista usando `if`."*

---

### 📌 Objetos de Aprendizagem
📝 **Materiais Didáticos Utilizados:**
- Arquivo `exercicios_aula1.md` com 25 exercícios práticos (fácil, médio, difícil)
- Código-fonte das demonstrações: `hello.py`, `perfil.py`, `calculadora_terminal.py`
- Slides de apoio com mapa mental de tipos de dados e operadores
- Documentação oficial Python: [https://docs.python.org/pt-br/3/](https://docs.python.org/pt-br/3/)

---

## 🎯 Avaliação

### **Avaliação Formativa (Durante a aula):**
✅ Ambiente configurado corretamente (Python + VS Code + extensões funcionando)
✅ Participação nas perguntas e discussões durante o live coding
✅ Entrega dos arquivos `perfil.py` e `calculadora_terminal.py` ao final da aula
✅ Uso correto de variáveis com tipos adequados e f-strings na formatação

### **Avaliação Somativa (Entregáveis):**
✅ Arquivo `perfil.py` funcionando com cálculos corretos de ano de nascimento e idade futura
✅ Arquivo `calculadora_terminal.py` com todos os 7 operadores e saída formatada com f-strings
✅ 5 exercícios da lista resolvidos e entregues na Aula 2

### **Critérios de Qualidade:**
- **Excelente (9-10):** Todos os arquivos funcionam sem erros, usa f-strings corretamente, variáveis com nomes descritivos, resolve exercícios do nível difícil
- **Bom (7-8):** Arquivos funcionam com pequenos ajustes, usa f-strings na maioria das saídas, resolve exercícios de nível médio
- **Satisfatório (6-7):** Arquivos funcionam com auxílio do docente, usa `print()` simples sem f-strings, resolve exercícios de nível fácil
- **Insatisfatório (<6):** Não conclui os arquivos práticos ou o ambiente não está configurado ao final da aula

---

## 🎓 Conclusão

### **Aprendizado Esperado:**

🎯 **Conhecimento Técnico:**
- Sabe instalar Python e configurar o VS Code com extensões para desenvolvimento
- Conhece os tipos de dados primitivos (`int`, `float`, `str`, `bool`) e quando usar cada um
- Compreende a diferença entre `input()` (sempre retorna `str`) e a necessidade de conversão de tipos

🎯 **Aplicação Prática:**
- Consegue criar, salvar e executar um script Python no VS Code via terminal integrado
- Escreve programas que leem dados do usuário, processam com operadores e exibem resultados formatados
- Identifica e corrige o `TypeError` causado por operações entre tipos incompatíveis

🎯 **Competências Profissionais:**
- Compreende a importância de configurar corretamente o ambiente antes de desenvolver
- Desenvolve autonomia para buscar soluções quando encontra erros no terminal
- Colabora com colegas durante a configuração do ambiente (aprendizagem entre pares)

### **Conexão com o Projeto:**
Os conceitos desta aula são a base direta do projeto calculadora. As variáveis serão usadas para armazenar a expressão matemática no `model.py`. Os operadores aritméticos são exatamente os 5 operadores que a calculadora suportará (`+`, `-`, `*`, `/`, `()`). A formatação com f-strings será usada para exibir resultados no display da interface gráfica.

### **Preparação para Próxima Aula:**
Os arquivos `perfil.py` e `calculadora_terminal.py` produzidos hoje serão revisitados na Aula 3, quando serão refatorados com funções. O aluno deve manter esses arquivos organizados na pasta do projeto. Na Aula 2, o `calculadora_terminal.py` será expandido com condicionais e laços para criar um menu interativo.
