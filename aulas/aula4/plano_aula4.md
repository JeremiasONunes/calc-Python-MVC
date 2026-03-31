# PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga Horária Total:** 140 horas
**Carga Horária da UC:** 21 horas

**Docente:** ___________________________

---

## PLANO DE AULA – Arquitetura de Software MVC e Implementação do Model

📌 **Disciplina:** UC 5 — Desenvolver Aplicações Desktop
👨🏫 **Mentor(a):** ___________________________
📆 **Data:** ___________ / Aula nº 4
⏰ **Duração:** 3 horas (180 minutos)

---

## 📖 Planejamento

### 📌 Conteúdo Formativo
- Orientação a objetos: classe, objeto, atributos e métodos
- O `__init__` e o papel do `self`
- Arquitetura de software: conceito, importância e padrões
- Padrão MVC: Model, View e Controller — responsabilidades e fluxo
- Implementação da camada Model da calculadora (`app/model.py`)
- Teste isolado do Model no terminal sem interface gráfica

### 🎯 Objetivo Geral
Apresentar o conceito de arquitetura de software e o padrão MVC, introduzir orientação a objetos de forma contextualizada e implementar a camada Model da calculadora — transformando as funções da Aula 3 em métodos de uma classe, criando a estrutura de pastas do projeto e testando o Model de forma isolada.

### 💡 Habilidades e Competências
✅ Compreender o conceito de classe, objeto, atributo e método em Python
✅ Utilizar `__init__` e `self` para inicializar e acessar o estado de um objeto
✅ Explicar o padrão MVC e a responsabilidade de cada camada
✅ Implementar a classe `CalculatorModel` com seus cinco métodos
✅ Testar uma camada de forma isolada, sem depender das outras

### 📌 Materiais Necessários
📌 Computadores com Python e VS Code configurados
📌 Arquivo `model_funcional.py` produzido na Aula 3
📌 Projetor para demonstrações ao vivo de código
📌 Quadro branco para diagrama MVC
📌 Lista de exercícios práticos (`exercicios_aula4.md`)

---

## 🎓 Estratégias de Ensino e Aprendizagem

### Introdução e Contextualização (20 minutos)
**Metodologia Ativa — Analogia do Mundo Real:**
O docente inicia com uma analogia antes de abrir o VS Code:

*"Imaginem um restaurante. O cliente faz o pedido ao garçom. O garçom leva o pedido à cozinha. A cozinha prepara o prato e devolve ao garçom. O garçom entrega ao cliente. O cliente nunca entra na cozinha. A cozinha nunca atende o cliente diretamente."*

O docente desenha no quadro:

```
  CLIENTE          GARÇOM            COZINHA
  (usuário)   →  (Controller)  →    (Model)
              ←                ←
    VIEW                         lógica e dados
```

Em seguida conecta com o projeto: *"Na nossa calculadora: o usuário clica no botão (View), o Controller recebe o clique e decide o que fazer, o Model executa o cálculo e devolve o resultado. Cada um faz apenas o seu papel."*

Revisão das respostas do desafio da Aula 3 — o docente pede a 3 alunos que leiam suas respostas sobre o `model.py` e conduz a discussão.

---

### **Tópico 1: Orientação a Objetos — Da Função à Classe (40 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding Comparativo (Before & After):**
O docente projeta o `model_funcional.py` da Aula 3 ao lado e transforma ao vivo as funções em uma classe, explicando cada mudança:

```python
# ANTES — funções soltas (Aula 3)
expressao = ""

def append(expressao, valor):
    return expressao + valor

def clear():
    return ""

def backspace(expressao):
    return expressao[:-1]

resultado = append(expressao, "3")
resultado = append(resultado, "+5")
print(evaluate(resultado))
```

```python
# DEPOIS — classe com métodos (Aula 4)
class CalculatorModel:

    def __init__(self):
        # self.expression é o "estado" do objeto
        # equivale à variável "expressao" de antes
        self.expression = ""

    def append(self, value: str):
        # self acessa o estado do objeto
        self.expression += value

    def clear(self):
        self.expression = ""

    def backspace(self):
        self.expression = self.expression[:-1]

# Usando a classe
model = CalculatorModel()       # cria o objeto
model.append("3")               # chama o método
model.append("+5")
print(model.expression)         # "3+5"
model.clear()
print(model.expression)         # ""
```

O docente destaca as três diferenças principais:
- `expressao` virou `self.expression` — o estado agora pertence ao objeto
- As funções viraram métodos — recebem `self` como primeiro parâmetro
- `expressao = ""` virou `__init__` — a inicialização é automática ao criar o objeto

Pergunta à turma: *"Por que é melhor ter o estado dentro do objeto do que em uma variável global?"*

#### 📌 Atividade Prática 1:
🎯 **Objetivo:** Transformar funções em métodos de classe, compreendendo `self` e `__init__`.
📝 **Tarefa:**
- **Metodologia Ativa — Refatoração Guiada:**
O aluno abre o `model_funcional.py` da Aula 3 e transforma as cinco funções em métodos da classe `CalculatorModel` seguindo o padrão demonstrado. Ao final, testa no terminal:

```python
model = CalculatorModel()
model.append("1")
model.append("0")
model.append("+")
model.append("5")
print(model.expression)    # "10+5"
print(model.evaluate())    # "15"
model.backspace()
print(model.expression)    # "10+"
model.clear()
print(model.expression)    # ""
```

**Parte do Projeto Construída:** Classe `CalculatorModel` funcional — primeira camada do MVC implementada.

---

### **Tópico 2: Arquitetura MVC — Conceito e Diagrama (30 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Construção Colaborativa no Quadro:**
O docente desenha o diagrama MVC no quadro em etapas, pedindo à turma que complete cada parte:

```
Etapa 1 — O problema sem arquitetura:
┌─────────────────────────────────────────┐
│  TUDO JUNTO — interface + lógica + dados│
│  • difícil de manter                    │
│  • impossível de testar isoladamente    │
│  • qualquer mudança quebra tudo         │
└─────────────────────────────────────────┘

Etapa 2 — A solução MVC:

  USUÁRIO
     │ clica / digita
     ▼
┌──────────┐   evento    ┌─────────────────┐   chama    ┌──────────┐
│   VIEW   │ ──────────► │   CONTROLLER    │ ─────────► │  MODEL   │
│          │             │                 │            │          │
│ Mostra   │ ◄────────── │ Decide o que    │ ◄───────── │ Calcula  │
│ dados    │  atualiza   │ fazer           │  retorna   │ e guarda │
└──────────┘             └─────────────────┘            └──────────┘

Etapa 3 — Mapeando para o projeto:

   VIEW              CONTROLLER           MODEL
   view.py           controller.py        model.py
   ───────           ─────────────        ────────
   Janela tkinter    _on_press()          expression
   Display           _on_key()            append()
   Botões PNG        _bind_buttons()      clear()
                                          backspace()
                                          evaluate()
```

O docente apresenta as **regras de ouro do MVC**:

| Regra | Motivo |
|-------|--------|
| Model não importa tkinter | Lógica independente de interface |
| View não chama Model diretamente | Toda comunicação passa pelo Controller |
| Controller não constrói widgets | Não mistura lógica com apresentação |
| Cada camada tem uma única responsabilidade | Facilita manutenção e testes |

#### 📌 Atividade Prática 2:
🎯 **Objetivo:** Fixar o conceito de MVC identificando camadas em exemplos do cotidiano.
📝 **Tarefa:**
- **Metodologia Ativa — Classificação em Grupos:**
O docente distribui uma lista de 12 responsabilidades embaralhadas. Em duplas, os alunos classificam cada item na camada correta (Model, View ou Controller):

```
( ) Exibir o resultado no display
( ) Calcular 3 + 5
( ) Receber o clique no botão "="
( ) Armazenar a expressão "3+5"
( ) Carregar a imagem PNG do botão
( ) Decidir se chama clear() ou append()
( ) Tratar ZeroDivisionError
( ) Posicionar os botões em grade
( ) Converter o resultado para string
( ) Registrar o evento de teclado
( ) Validar os caracteres da expressão
( ) Atualizar o texto do label do display
```

Após 5 minutos, o docente corrige com a turma e discute os casos ambíguos.

**Parte do Projeto Construída:** Compreensão clara das responsabilidades de cada camada — base para implementar View e Controller nas próximas aulas.

---

### **Tópico 3: Criando a Estrutura de Pastas e o model.py (35 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Explicação Arquitetural:**
O docente cria ao vivo a estrutura de pastas do projeto e implementa o `model.py` completo, explicando cada decisão:

```
calculadora/
├── main.py
├── app/
│   ├── __init__.py    ← torna app um pacote Python
│   ├── model.py       ← hoje
│   ├── view.py        ← Aula 5
│   └── controller.py  ← Aula 6
├── assets/            ← Aula 5
└── scripts/
    └── gerar_assets.py ← Aula 5
```

```python
# app/__init__.py
"""Pacote principal da calculadora MVC."""
```

```python
# app/model.py
"""Model: responsável pela lógica de cálculo.

Esta camada não conhece a interface gráfica. Ela apenas
armazena o estado da expressão e executa o cálculo.
"""


class CalculatorModel:
    """Representa o estado e as regras de negócio da calculadora."""

    def __init__(self):
        # Expressão atual digitada pelo usuário, ex: "3+5*(2-1)"
        self.expression = ""

    def append(self, value: str):
        """Adiciona um caractere ao final da expressão."""
        self.expression += value

    def clear(self):
        """Limpa toda a expressão (botão C)."""
        self.expression = ""

    def backspace(self):
        """Remove o último caractere da expressão (botão ⌫)."""
        self.expression = self.expression[:-1]

    def evaluate(self) -> str:
        """Avalia a expressão matemática e retorna o resultado como string.

        Valida os caracteres antes de executar para evitar injeção de código.
        Em caso de erro, limpa a expressão e retorna uma mensagem de erro.
        """
        try:
            # Conjunto de caracteres permitidos na expressão
            allowed = set("0123456789+-*/().% ")

            # Rejeita qualquer caractere fora da lista permitida
            if not all(c in allowed for c in self.expression):
                raise ValueError("Expressão inválida")

            # Avalia a expressão matematicamente
            result = eval(self.expression)  # noqa: S307

            # Armazena o resultado como nova expressão
            self.expression = str(result)
            return self.expression

        except ZeroDivisionError:
            self.expression = ""
            return "Erro: divisão por zero"

        except Exception:
            self.expression = ""
            return "Erro"
```

O docente destaca: *"Reparem que este arquivo não tem nenhum `import tkinter`. O Model não sabe que existe uma janela. Isso é o desacoplamento do MVC."*

#### 📌 Atividade Prática 3:
🎯 **Objetivo:** Criar a estrutura de pastas do projeto e implementar o `model.py` do zero.
📝 **Tarefa:**
- **Metodologia Ativa — Construção Guiada do Projeto:**
O aluno cria a estrutura de pastas no VS Code e implementa o `model.py` seguindo o código demonstrado. Em seguida cria o arquivo `teste_model.py` na raiz do projeto para testar todas as funcionalidades:

```python
# teste_model.py
from app.model import CalculatorModel

model = CalculatorModel()

# Teste 1 — operação simples
model.append("3")
model.append("+")
model.append("5")
assert model.evaluate() == "8", "Teste 1 falhou"
print("✅ Teste 1 passou: 3+5 = 8")

# Teste 2 — divisão por zero
model.clear()
model.append("10")
model.append("/")
model.append("0")
assert model.evaluate() == "Erro: divisão por zero", "Teste 2 falhou"
print("✅ Teste 2 passou: divisão por zero tratada")

# Teste 3 — backspace
model.clear()
model.append("1")
model.append("2")
model.append("3")
model.backspace()
assert model.expression == "12", "Teste 3 falhou"
print("✅ Teste 3 passou: backspace funcionando")

# Teste 4 — expressão com parênteses
model.clear()
model.append("(")
model.append("3")
model.append("+")
model.append("5")
model.append(")")
model.append("*")
model.append("2")
assert model.evaluate() == "16", "Teste 4 falhou"
print("✅ Teste 4 passou: (3+5)*2 = 16")

# Teste 5 — encadeamento após resultado
assert model.expression == "16"
model.append("+")
model.append("4")
assert model.evaluate() == "20", "Teste 5 falhou"
print("✅ Teste 5 passou: encadeamento 16+4 = 20")

print("\n🎉 Todos os testes passaram!")
```

**Parte do Projeto Construída:** `app/model.py` completo e testado — primeira camada do projeto real entregue.

---

### **Tópico 4: Diagrama de Estado e Revisão do Model (15 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Diagrama Colaborativo:**
O docente desenha no quadro o diagrama de estado da `expression` e pede à turma que complete as transições com base no que implementaram:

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

O docente pergunta: *"O que acontece se chamarmos `backspace()` quando `expression` já está vazia?"* — executa ao vivo para mostrar que `""[:-1]` retorna `""` sem erro.

#### 📌 Atividade Prática 4:
🎯 **Objetivo:** Adicionar dois testes extras ao `teste_model.py` cobrindo casos de borda.
📝 **Tarefa:**
- **Metodologia Ativa — Pensamento Crítico:**
O aluno deve pensar e implementar testes para os seguintes casos de borda:

```python
# Caso de borda 1 — backspace em expressão vazia
model.clear()
model.backspace()
assert model.expression == "", "Borda 1 falhou"
print("✅ Borda 1: backspace em string vazia não gera erro")

# Caso de borda 2 — expressão inválida (caractere não permitido)
model.expression = "abc"
resultado = model.evaluate()
assert resultado == "Erro", "Borda 2 falhou"
print("✅ Borda 2: expressão inválida retorna 'Erro'")

# Caso de borda 3 — o aluno deve propor um terceiro caso
# Dica: o que acontece com evaluate() em expressão vazia?
```

**Parte do Projeto Construída:** Testes de casos de borda — hábito profissional de garantir robustez antes de integrar com outras camadas.

---

### Encerramento e Reflexão (20 minutos)

#### 📌 Discussão em grupo:
**Metodologia Ativa — Revisão em Pares (Think-Pair-Share):**
O docente projeta as perguntas. Cada aluno pensa 2 minutos, discute com o colega e compartilha:

- *"Qual a diferença entre uma função e um método de classe?"*
- *"Por que o Model não pode importar tkinter?"*
- *"Se o cliente pedir para adicionar o operador `%` (módulo), em qual arquivo você mexeria? Apenas nele?"*
- *"O que aconteceria se testássemos o Model e ele falhasse — precisaríamos abrir a janela para descobrir o erro?"*

O docente encerra destacando: *"Vocês acabaram de implementar e testar uma camada completa de software sem abrir nenhuma janela. Isso é o poder da arquitetura MVC."*

#### 📌 Desafio para a próxima aula:
**Metodologia Ativa — Preparação Antecipada:**
O aluno deve ler o arquivo `app/view.py` do projeto e responder por escrito:

1. O que é `tk.Tk` e por que `CalculatorView` herda dele?
2. O que é `tk.StringVar` e como ele conecta o dado ao widget na tela?
3. Por que armazenamos as imagens em `self._images`? O que aconteceria sem isso?

O docente orienta: *"Na próxima aula vamos construir a interface gráfica. Quem leu o `view.py` vai entender muito mais rápido o que estamos fazendo."*

---

### 📌 Objetos de Aprendizagem
📝 **Materiais Didáticos Utilizados:**
- Arquivo `exercicios_aula4.md` com 25 exercícios práticos (fácil, médio, difícil)
- Arquivo `model_funcional.py` da Aula 3 como ponto de partida
- Código-fonte: `app/__init__.py`, `app/model.py`, `teste_model.py`
- Quadro branco com diagrama MVC e diagrama de estado da `expression`
- Documentação oficial Python — classes: [https://docs.python.org/pt-br/3/tutorial/classes.html](https://docs.python.org/pt-br/3/tutorial/classes.html)

---

## 🎯 Avaliação

### **Avaliação Formativa (Durante a aula):**
✅ Participação na atividade de classificação das responsabilidades MVC em duplas
✅ Entrega do `app/model.py` implementado com os cinco métodos corretos
✅ Entrega do `teste_model.py` com todos os 5 testes passando
✅ Implementação dos casos de borda na Atividade Prática 4

### **Avaliação Somativa (Entregáveis):**
✅ `app/model.py` com `CalculatorModel` completo, comentado e sem imports de tkinter
✅ `teste_model.py` com no mínimo 7 testes (5 principais + 2 casos de borda)
✅ Respostas escritas às 3 perguntas do desafio sobre o `view.py`
✅ 5 exercícios da lista resolvidos e entregues na Aula 5

### **Critérios de Qualidade:**
- **Excelente (9-10):** `model.py` completo e comentado, todos os testes passando incluindo casos de borda, propõe testes adicionais além dos solicitados, resolve exercícios do nível difícil
- **Bom (7-8):** `model.py` funcional com pequenos ajustes, 5 testes principais passando, resolve exercícios de nível médio
- **Satisfatório (6-7):** `model.py` implementado com auxílio do docente, pelo menos 3 testes passando, resolve exercícios de nível fácil
- **Insatisfatório (<6):** Não compreende a diferença entre função e método, ou `model.py` não executa sem erros

---

## 🎓 Conclusão

### **Aprendizado Esperado:**

🎯 **Conhecimento Técnico:**
- Compreende classe, objeto, `__init__` e `self` em Python
- Explica o padrão MVC com as responsabilidades de cada camada
- Implementa e testa uma camada de software de forma isolada

🎯 **Aplicação Prática:**
- Transforma funções em métodos de classe mantendo o mesmo comportamento
- Cria a estrutura de pastas de um projeto Python com pacotes (`__init__.py`)
- Escreve testes manuais com `assert` para validar o comportamento do código

🎯 **Competências Profissionais:**
- Reconhece que testar uma camada isoladamente é uma prática profissional essencial
- Compreende que arquitetura de software não é burocracia — é organização que facilita manutenção
- Desenvolve o hábito de documentar o código com docstrings desde o início

### **Conexão com o Projeto:**
O `app/model.py` entregue nesta aula é o arquivo real do projeto calculadora — não uma simulação. O aluno já tem 1 das 3 camadas do MVC implementada, comentada e testada. Nas Aulas 5 e 6 serão construídas a View e o Controller, e o aluno verá as três camadas se integrando em um produto funcional.

### **Preparação para Próxima Aula:**
O `app/model.py` produzido hoje será integrado à View na Aula 6 pelo Controller. Na Aula 5 o foco é construir a interface gráfica com tkinter — o aluno que leu o `view.py` e respondeu as perguntas do desafio chegará com vantagem para acompanhar o live coding.
