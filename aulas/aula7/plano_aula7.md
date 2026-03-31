# PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga Horária Total:** 140 horas
**Carga Horária da UC:** 21 horas

**Docente:** ___________________________

---

## PLANO DE AULA – Documentação, Organização e Apresentação do Projeto

📌 **Disciplina:** UC 5 — Desenvolver Aplicações Desktop
👨🏫 **Mentor(a):** ___________________________
📆 **Data:** ___________ / Aula nº 7
⏰ **Duração:** 3 horas (180 minutos)

---

## 📖 Planejamento

### 📌 Conteúdo Formativo
- Documentação de software: importância, tipos e boas práticas
- README.md: estrutura, markdown e elementos essenciais
- Docstrings e comentários: padrão Python (PEP 257)
- Organização de projeto: estrutura de pastas e nomenclatura
- Versionamento introdutório: conceito de Git e repositório local
- Apresentação técnica: como comunicar escolhas de arquitetura

### 🎯 Objetivo Geral
Documentar o projeto calculadora com README e pasta `docs/`, organizar o repositório seguindo boas práticas de mercado, inicializar um repositório Git local e apresentar o produto final para a turma com justificativas técnicas das escolhas realizadas ao longo das sete aulas.

### 💡 Habilidades e Competências
✅ Escrever um README.md completo com markdown seguindo padrões de mercado
✅ Documentar classes e métodos com docstrings no padrão PEP 257
✅ Organizar a estrutura de pastas de um projeto Python profissionalmente
✅ Inicializar um repositório Git local e realizar o primeiro commit
✅ Apresentar escolhas técnicas de arquitetura com linguagem profissional

### 📌 Materiais Necessários
📌 Projeto calculadora completo das Aulas 4, 5 e 6
📌 Git instalado nos computadores (`git --version` para verificar)
📌 Projetor para demonstrações e apresentações
📌 Quadro branco para anotações durante as apresentações
📌 Roteiro de apresentação (`atividades_aula7.md`)

---

## 🎓 Estratégias de Ensino e Aprendizagem

### Introdução e Contextualização (15 minutos)
**Metodologia Ativa — Provocação com Cenário Real:**
O docente inicia com um cenário do mercado de trabalho:

*"Imaginem que vocês entregaram o projeto calculadora para o cliente. Seis meses depois, um novo desenvolvedor entra na equipe e precisa dar manutenção no código. Ele abre a pasta do projeto e não encontra nenhum README, nenhum comentário, nenhuma documentação. O que acontece?"*

A turma discute por 3 minutos. O docente então apresenta a segunda parte do cenário:

*"Agora imaginem o mesmo projeto, mas com um README claro, código comentado e uma pasta `docs/` com diagramas. Qual a diferença para o novo desenvolvedor? E para o cliente que vai avaliar o trabalho de vocês?"*

Conecta com os indicadores da UC: *"O Indicador 2 não é só escrever código que funciona — é escrever código que outros conseguem entender, manter e evoluir. Documentação é parte do produto."*

---

### **Tópico 1: README.md e Markdown (35 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Análise Comparativa:**
O docente abre dois projetos no GitHub (sem citar empresas) — um sem README e outro com README completo — e pede à turma que compare:

*"Qual projeto vocês confiariam para usar? Qual parece mais profissional?"*

Em seguida demonstra ao vivo a escrita do README com markdown no VS Code, usando a extensão de preview lado a lado:

```markdown
# 🧮 Calculadora MVC

Calculadora desktop em Python com tkinter seguindo arquitetura MVC.

## 🚀 Como Executar

### Pré-requisitos
- Python 3.10+
- Pillow: `pip install pillow`

### Executar
```bash
python main.py
```

## 🏗️ Arquitetura

| Camada | Arquivo | Responsabilidade |
|--------|---------|-----------------|
| Model | `app/model.py` | Lógica de cálculo |
| View | `app/view.py` | Interface gráfica |
| Controller | `app/controller.py` | Intermediário |

## 🗂️ Estrutura
```
calculadora/
├── main.py
├── app/
│   ├── model.py
│   ├── view.py
│   └── controller.py
├── assets/
└── docs/
```
```

O docente destaca os elementos obrigatórios de um README profissional:

| Elemento | Por quê |
|----------|---------|
| Título e descrição | O leitor entende em 5 segundos o que é o projeto |
| Como executar | Qualquer pessoa consegue rodar sem perguntar |
| Arquitetura | Desenvolvedor entende a estrutura antes de abrir o código |
| Tecnologias | Deixa claro o que precisa estar instalado |

#### 📌 Atividade Prática 1:
🎯 **Objetivo:** Revisar e completar o README.md do projeto calculadora.
📝 **Tarefa:**
- **Metodologia Ativa — Revisão por Pares:**
O aluno abre o `README.md` do projeto e verifica se contém todos os elementos obrigatórios. Em duplas, cada aluno revisa o README do colega e aponta o que está faltando ou pode melhorar. Após a revisão, cada um aplica as melhorias sugeridas.

Checklist do README:
```
☐ Título com emoji e descrição em uma linha
☐ Seção "Como Executar" com pré-requisitos e comandos
☐ Tabela de arquitetura MVC
☐ Árvore de estrutura de pastas
☐ Tabela de atalhos de teclado
☐ Seção de tecnologias utilizadas
☐ Pelo menos um diagrama ou tabela de cores dos botões
```

**Parte do Projeto Construída:** README.md revisado e completo — primeira coisa que qualquer pessoa vê ao abrir o projeto.

---

### **Tópico 2: Docstrings, Comentários e Organização (30 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Análise de Código com Padrão PEP 257:**
O docente abre o `app/model.py` e demonstra a diferença entre comentário e docstring, e entre docstring boa e ruim:

```python
# ❌ Comentário inútil — repete o que o código já diz
def clear(self):
    # limpa a expressão
    self.expression = ""

# ❌ Docstring ruim — vaga demais
def evaluate(self) -> str:
    """Avalia."""
    ...

# ✅ Docstring boa — explica o QUÊ, o PORQUÊ e os casos especiais
def evaluate(self) -> str:
    """Avalia a expressão matemática e retorna o resultado como string.

    Valida os caracteres antes de executar para evitar injeção de código.
    Em caso de erro, limpa a expressão e retorna uma mensagem amigável.

    Returns:
        str: resultado do cálculo, ou "Erro: divisão por zero" / "Erro"
    """
    ...
```

Em seguida demonstra a docstring de classe:

```python
class CalculatorModel:
    """Representa o estado e as regras de negócio da calculadora.

    Armazena a expressão atual e expõe métodos para manipulá-la
    e avaliá-la. Não conhece nada sobre a interface gráfica.

    Attributes:
        expression (str): expressão matemática atual, ex: "3+5*(2-1)"
    """
```

O docente mostra como acessar a docstring no terminal:
```python
from app.model import CalculatorModel
help(CalculatorModel)
help(CalculatorModel.evaluate)
```

#### 📌 Atividade Prática 2:
🎯 **Objetivo:** Revisar e completar as docstrings de todos os métodos do projeto.
📝 **Tarefa:**
- **Metodologia Ativa — Auditoria de Código:**
O aluno percorre os três arquivos do projeto (`model.py`, `view.py`, `controller.py`) e verifica se todos os métodos têm docstrings adequadas. Para cada método sem docstring ou com docstring insuficiente, o aluno escreve uma nova seguindo o padrão PEP 257.

Critério mínimo por método:
- Uma linha descrevendo **o que** o método faz
- Menção ao comportamento em casos especiais (se houver)
- `Returns:` quando o método retorna algo relevante

**Parte do Projeto Construída:** Código totalmente documentado — padrão profissional de mercado.

---

### **Tópico 3: Versionamento com Git (25 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Demo no Terminal:**
O docente demonstra os comandos Git essenciais ao vivo no terminal integrado do VS Code:

```bash
# Verificar instalação
git --version

# Configurar identidade (uma vez por máquina)
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"

# Inicializar repositório na pasta do projeto
cd calculadora
git init

# Verificar status — quais arquivos ainda não foram versionados
git status

# Criar .gitignore para não versionar arquivos desnecessários
```

```
# .gitignore
__pycache__/
*.pyc
venv/
.env
assets/*.png
```

```bash
# Adicionar todos os arquivos ao stage
git add .

# Verificar o que será commitado
git status

# Realizar o primeiro commit
git commit -m "feat: calculadora desktop MVC com tkinter"

# Ver o histórico
git log --oneline
```

O docente explica a convenção de mensagens de commit:
| Prefixo | Uso |
|---------|-----|
| `feat:` | nova funcionalidade |
| `fix:` | correção de bug |
| `docs:` | documentação |
| `refactor:` | refatoração sem mudança de comportamento |
| `test:` | adição de testes |

#### 📌 Atividade Prática 3:
🎯 **Objetivo:** Inicializar o repositório Git e realizar o primeiro commit do projeto.
📝 **Tarefa:**
- **Metodologia Ativa — Prática Guiada:**
O aluno executa os comandos no terminal do VS Code:

1. `git init` na pasta do projeto
2. Criar o `.gitignore` com os padrões demonstrados
3. `git add .`
4. `git status` — verificar o que será commitado
5. `git commit -m "feat: calculadora desktop MVC com tkinter"`
6. `git log --oneline` — confirmar que o commit foi registrado

Ao final, o aluno deve ter o histórico mostrando pelo menos 1 commit com mensagem no padrão convencional.

**Parte do Projeto Construída:** Repositório Git inicializado — base para versionamento contínuo e publicação futura no GitHub.

---

### **Tópico 4: Apresentação do Projeto (55 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Modelagem pelo Docente:**
Antes das apresentações dos alunos, o docente faz uma apresentação modelo de 3 minutos demonstrando como estruturar a fala:

```
Estrutura da apresentação (2 minutos):

1. O QUE É O PROJETO (20 seg)
   "Desenvolvi uma calculadora desktop em Python com tkinter,
    seguindo a arquitetura MVC."

2. COMO FUNCIONA (30 seg)
   Demonstra ao vivo: digita uma expressão, pressiona =,
   mostra parênteses, mostra erro de divisão por zero.

3. A ARQUITETURA (40 seg)
   "O projeto tem três camadas: o Model cuida da lógica,
    a View cuida da interface, o Controller conecta os dois.
    Cada camada pode ser alterada sem impactar as outras."

4. O MAIOR DESAFIO (20 seg)
   "O maior desafio foi [lambda em loops / garbage collector /
    desacoplamento das camadas]. Resolvi fazendo [...]."

5. O QUE FARIA DIFERENTE (10 seg)
   "Se fosse refazer, eu [adicionaria testes automatizados /
    usaria banco de dados para o histórico / etc.]."
```

#### 📌 Atividade Prática 4 — Apresentações:
🎯 **Objetivo:** Apresentar o projeto com justificativas técnicas das escolhas realizadas.
📝 **Tarefa:**
- **Metodologia Ativa — Apresentação com Avaliação entre Pares:**
Cada aluno apresenta o projeto por **2 minutos** seguindo a estrutura modelada pelo docente. Durante cada apresentação:

- O docente registra na ficha de observação
- Os colegas avaliam usando o formulário de avaliação entre pares:

```
Avaliação entre pares — Apresentação
Apresentador: ___________________________

☐ Demonstrou o projeto funcionando
☐ Explicou a arquitetura MVC com suas próprias palavras
☐ Citou pelo menos um desafio técnico e como resolveu
☐ Usou termos técnicos corretamente (Model, View, Controller,
   widget, evento, callback, desacoplamento)
☐ A explicação foi clara e objetiva

Ponto forte: ___________________________
Sugestão de melhoria: ___________________________
```

Após todas as apresentações, o docente conduz uma rodada de feedback coletivo destacando os pontos técnicos mais bem explicados pela turma.

**Parte do Projeto Construída:** Capacidade de comunicação técnica — competência profissional tão importante quanto o código em si.

---

### Encerramento e Reflexão (20 minutos)

#### 📌 Discussão em grupo:
**Metodologia Ativa — Autoavaliação Estruturada:**
O docente distribui a ficha de autoavaliação e dá 5 minutos para preenchimento individual. Em seguida, conduz uma roda de conversa onde cada aluno compartilha uma resposta:

```
AUTOAVALIAÇÃO — UC 5 / Projeto Calculadora

Nome: ___________________________

1. Qual conceito desta UC foi mais difícil para você?
   ___________________________

2. Qual foi sua maior conquista técnica no projeto?
   ___________________________

3. Em qual camada do MVC você se sentiu mais confortável?
   ☐ Model   ☐ View   ☐ Controller

4. O que você faria diferente se começasse o projeto hoje?
   ___________________________

5. Como você avalia sua participação e comprometimento?
   ☐ Excelente  ☐ Bom  ☐ Regular  ☐ Preciso melhorar

6. Qual próximo passo você quer dar como desenvolvedor?
   ___________________________
```

#### 📌 Encerramento:
**Metodologia Ativa — Linha do Tempo Final:**
O docente desenha no quadro a jornada completa das 7 aulas e pede à turma que complete com uma palavra o que cada aula representou para eles:

```
Aula 1 → Ambiente + variáveis    → "___________"
Aula 2 → Condicionais + laços    → "___________"
Aula 3 → Funções + exceções      → "___________"
Aula 4 → MVC + Model             → "___________"
Aula 5 → tkinter + View          → "___________"
Aula 6 → Controller + produto    → "___________"
Aula 7 → Documentação + entrega  → "___________"
```

O docente encerra: *"Vocês saíram do `print('Olá Mundo')` e chegaram a uma aplicação desktop com arquitetura de software, interface gráfica, tratamento de erros e documentação. Isso é desenvolvimento de sistemas."*

---

### 📌 Objetos de Aprendizagem
📝 **Materiais Didáticos Utilizados:**
- Arquivo `atividades_aula7.md` com roteiro de apresentação e ficha de autoavaliação
- Projeto calculadora completo com `README.md` e pasta `docs/`
- Ficha de avaliação entre pares (impressa ou digital)
- Ficha de autoavaliação (impressa ou digital)
- Documentação Git: [https://git-scm.com/doc](https://git-scm.com/doc)
- Guia de markdown: [https://www.markdownguide.org/](https://www.markdownguide.org/)

---

## 🎯 Avaliação

### **Avaliação Formativa (Durante a aula):**
✅ README.md revisado com todos os 7 itens do checklist presentes
✅ Docstrings completas em todos os métodos dos três arquivos MVC
✅ Repositório Git inicializado com pelo menos 1 commit no padrão convencional
✅ Apresentação realizada dentro do tempo com demonstração ao vivo

### **Avaliação Somativa (Entregáveis):**
✅ Projeto completo e organizado: `main.py`, `app/`, `assets/`, `docs/`, `README.md`, `.gitignore`
✅ `git log --oneline` mostrando pelo menos 1 commit com mensagem no padrão
✅ Ficha de autoavaliação preenchida
✅ Formulário de avaliação entre pares preenchido para pelo menos 2 colegas

### **Critérios de Qualidade:**
- **Excelente (9-10):** README completo e bem formatado, docstrings em todos os métodos, Git com múltiplos commits organizados, apresentação clara com termos técnicos corretos e demonstração fluente
- **Bom (7-8):** README com a maioria dos elementos, docstrings nos métodos principais, Git inicializado com 1 commit, apresentação dentro do tempo com boa demonstração
- **Satisfatório (6-7):** README básico funcional, docstrings nos métodos do Model, Git inicializado, apresentação realizada com auxílio do roteiro
- **Insatisfatório (<6):** Projeto sem documentação, Git não inicializado ou apresentação não realizada

---

## 🎓 Conclusão

### **Aprendizado Esperado:**

🎯 **Conhecimento Técnico:**
- Escreve README.md com markdown seguindo padrões de mercado
- Documenta código com docstrings no padrão PEP 257
- Inicializa repositório Git e realiza commits com mensagens convencionais

🎯 **Aplicação Prática:**
- Organiza um projeto Python com estrutura de pastas profissional
- Apresenta escolhas técnicas de arquitetura com linguagem adequada
- Reflete criticamente sobre o próprio processo de aprendizagem

🎯 **Competências Profissionais:**
- Compreende que documentação é parte do produto, não um extra opcional
- Desenvolve a capacidade de comunicar decisões técnicas para diferentes públicos
- Reconhece o versionamento como prática essencial no desenvolvimento profissional

### **Conexão com o Projeto:**
Esta aula fecha o ciclo completo de desenvolvimento: requisitos → arquitetura → implementação → teste → documentação → entrega. O aluno vivenciou na prática o fluxo de trabalho de um desenvolvedor profissional — da configuração do ambiente à apresentação do produto final.

### **Próximos Passos Sugeridos:**
- **Banco de dados:** adicionar histórico de cálculos persistido com SQLite — tema da próxima UC
- **Testes automatizados:** substituir o `teste_model.py` manual por `pytest`
- **GitHub:** publicar o repositório local criado hoje em uma conta GitHub
- **Novas features:** tema claro/escuro, histórico na interface, operador de porcentagem `%`
