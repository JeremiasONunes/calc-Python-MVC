# 📝 Atividades — Aula 7
## Documentação, Organização e Apresentação do Projeto

---

## 🟢 Fácil — Checklist de Entrega do Projeto

### Contexto
Antes de apresentar o projeto, você precisa garantir que tudo está organizado e documentado. Use este checklist para auditar seu próprio projeto.

### Tarefa
Percorra cada item abaixo e marque ✅ quando estiver completo ou 🔧 quando precisar de ajuste:

**Estrutura de Pastas:**
```
☐ calculadora/
☐ ├── main.py              (ponto de entrada com docstring)
☐ ├── README.md            (documentação principal)
☐ ├── .gitignore           (exclui __pycache__, venv, *.pyc)
☐ ├── app/
☐ │   ├── __init__.py
☐ │   ├── model.py         (CalculatorModel com docstrings)
☐ │   ├── view.py          (CalculatorView com docstrings)
☐ │   └── controller.py    (CalculatorController com docstrings)
☐ ├── assets/
☐ │   └── btn_*.png        (20 imagens geradas)
☐ ├── scripts/
☐ │   └── gerar_assets.py
☐ └── docs/
☐     ├── index.md
☐     ├── 01-arquitetura.md
☐     ├── 02-model.md
☐     ├── 03-view.md
☐     ├── 04-controller.md
☐     └── 05-assets.md
```

**README.md:**
```
☐ Título com emoji e descrição em uma linha
☐ Seção "Como Executar" com pré-requisitos e comandos
☐ Tabela de arquitetura MVC (Model / View / Controller)
☐ Árvore de estrutura de pastas
☐ Tabela de atalhos de teclado
☐ Tabela de cores dos botões
☐ Seção de tecnologias utilizadas
```

**Código:**
```
☐ model.py      — docstring em todos os métodos
☐ view.py       — docstring em todos os métodos
☐ controller.py — docstring em todos os métodos
☐ main.py       — docstring no módulo
☐ Nenhum arquivo com código morto ou prints de debug
```

**Git:**
```
☐ git init executado na pasta do projeto
☐ .gitignore criado
☐ git add . executado
☐ git commit -m "feat: calculadora desktop MVC com tkinter"
☐ git log --oneline mostra pelo menos 1 commit
```

Para cada item marcado como 🔧, corrija antes de prosseguir para a apresentação.

---

## 🟡 Médio — Roteiro de Apresentação

### Contexto
Você tem **2 minutos** para apresentar o projeto para a turma. Uma apresentação técnica bem estruturada demonstra não só que você sabe programar, mas que sabe comunicar o que fez — habilidade essencial no mercado de trabalho.

### Tarefa
Prepare sua apresentação seguindo o roteiro abaixo. Escreva suas respostas antes de apresentar — isso garante que você não vai travar na hora.

---

**1. O QUE É O PROJETO** *(20 segundos)*

Complete a frase:
> "Desenvolvi uma _________________________ em Python com _________________________, seguindo a arquitetura _________________________."

---

**2. DEMONSTRAÇÃO AO VIVO** *(30 segundos)*

Planeje quais operações você vai demonstrar. Marque as que vai usar:
```
☐ Operação simples: ex. 8 * 7 = 56
☐ Expressão com parênteses: ex. (3+5)*2 = 16
☐ Divisão por zero → mensagem de erro
☐ Botão ⌫ apagando um caractere
☐ Atalho de teclado (Enter ou Esc)
☐ Encadeamento: resultado vira nova expressão
```

---

**3. A ARQUITETURA** *(40 segundos)*

Complete as frases com suas próprias palavras:
> "O projeto tem três camadas. O **Model** é responsável por _________________________. A **View** é responsável por _________________________. O **Controller** é responsável por _________________________. A vantagem dessa separação é que _________________________."

---

**4. O MAIOR DESAFIO** *(20 segundos)*

Escolha um desafio técnico real que você enfrentou e complete:
> "O maior desafio foi _________________________. Eu resolvi isso _________________________."

Sugestões caso não lembre de nenhum:
- O problema do `lambda` em loops no Controller
- O garbage collector das imagens na View
- O desacoplamento entre as camadas
- O tratamento de erros no `evaluate()` do Model

---

**5. O QUE FARIA DIFERENTE** *(10 segundos)*

> "Se fosse refazer o projeto, eu _________________________."

Sugestões:
- Adicionaria testes automatizados com `pytest`
- Usaria banco de dados para salvar o histórico
- Implementaria tema claro/escuro
- Publicaria no GitHub desde o início

---

**Dicas para a apresentação:**
- Abra o projeto antes de começar — não perca tempo abrindo arquivos na hora
- Fale para a turma, não para a tela
- Se travar, volte para a demonstração ao vivo — mostrar é mais fácil que explicar
- Use os termos técnicos: Model, View, Controller, widget, evento, callback, desacoplamento

---

## 🔴 Difícil — Autoavaliação e Próximos Passos

### Contexto
Avaliar o próprio aprendizado é uma competência profissional. Desenvolvedores que sabem identificar suas lacunas evoluem mais rápido do que os que acham que já sabem tudo.

### Tarefa
Responda com honestidade. Não existe resposta certa ou errada — o objetivo é reflexão.

---

**PARTE 1 — Avaliação Técnica**

Para cada conceito, marque seu nível de confiança:

| Conceito | 😰 Não entendi | 🤔 Entendi parcialmente | 😊 Entendi bem | 💪 Consigo ensinar |
|----------|---------------|------------------------|----------------|-------------------|
| Variáveis e tipos de dados | ☐ | ☐ | ☐ | ☐ |
| Condicionais `if/elif/else` | ☐ | ☐ | ☐ | ☐ |
| Laços `for` e `while` | ☐ | ☐ | ☐ | ☐ |
| Funções com retorno | ☐ | ☐ | ☐ | ☐ |
| `try/except` e exceções | ☐ | ☐ | ☐ | ☐ |
| Classes e métodos (`self`) | ☐ | ☐ | ☐ | ☐ |
| Padrão MVC | ☐ | ☐ | ☐ | ☐ |
| tkinter (widgets e layout) | ☐ | ☐ | ☐ | ☐ |
| Pillow (geração de imagens) | ☐ | ☐ | ☐ | ☐ |
| Lambda em loops | ☐ | ☐ | ☐ | ☐ |
| Depurador do VS Code | ☐ | ☐ | ☐ | ☐ |
| Git básico | ☐ | ☐ | ☐ | ☐ |

---

**PARTE 2 — Reflexão sobre o Processo**

1. Qual aula foi mais difícil para você? Por quê?

   > _______________________________________________

2. Qual foi o momento em que você sentiu que "clicou" — que entendeu de verdade?

   > _______________________________________________

3. Se um colega de outra turma te perguntasse "o que é MVC?", o que você diria em 3 frases?

   > _______________________________________________

4. Você conseguiu fazer todas as atividades sozinho ou precisou de ajuda? Em quais partes?

   > _______________________________________________

---

**PARTE 3 — Plano de Evolução**

Com base na tabela de confiança acima, escolha **2 conceitos** que você marcou como "Não entendi" ou "Entendi parcialmente" e escreva um plano de estudo:

**Conceito 1:** _______________________________
- O que vou estudar: ___________________________
- Como vou praticar: ___________________________
- Prazo: ______________________________________

**Conceito 2:** _______________________________
- O que vou estudar: ___________________________
- Como vou praticar: ___________________________
- Prazo: ______________________________________

---

**PARTE 4 — Próxima Feature**

Escolha **uma funcionalidade** que você adicionaria ao projeto calculadora e descreva como implementaria seguindo o MVC:

```
Feature escolhida: _______________________________

Model — o que mudaria em model.py:
_______________________________________________

View — o que mudaria em view.py:
_______________________________________________

Controller — o que mudaria em controller.py:
_______________________________________________
```

Sugestões de features:
- Histórico de cálculos exibido na interface
- Botão de porcentagem `%`
- Tema claro/escuro com botão de toggle
- Salvar histórico em arquivo `.txt`
- Operador de raiz quadrada `√`
