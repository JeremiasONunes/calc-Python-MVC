# 📘 PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga horária:** 140 horas
**Carga Horária da UC:** 21 horas (7 aulas de 3 horas)

**Docente:** ___________________________

---

## SITUAÇÃO DE APRENDIZAGEM: Do Código ao Produto — Construindo uma Calculadora Desktop com Python

**Número de aulas:** 7
**Carga horária prevista:** 21 horas

### Contexto + Cenário

O mercado de tecnologia demanda profissionais capazes de desenvolver aplicações desktop funcionais, organizadas e bem estruturadas. Nesse contexto, o aluno é apresentado ao papel de desenvolvedor júnior em uma empresa de software que precisa entregar uma calculadora desktop como produto interno. A aplicação deve ser desenvolvida em Python, utilizando boas práticas de programação, interface gráfica com tkinter e arquitetura de software MVC (Model-View-Controller).

A situação de aprendizagem parte do zero: o aluno configura seu ambiente de desenvolvimento, aprende os fundamentos da linguagem Python e, progressivamente, constrói o projeto completo — passando por lógica, funções, orientação a objetos e arquitetura de software.

### Problema

Como desenvolver uma aplicação desktop funcional em Python, seguindo boas práticas de organização de código e arquitetura de software, utilizando uma IDE profissional e atendendo aos requisitos definidos pelo cliente?

### Desafios

- Configurar corretamente o ambiente de desenvolvimento (IDE, Python, bibliotecas) antes de escrever a primeira linha de código
- Dominar os fundamentos de Python (variáveis, condicionais, laços, funções) com tempo limitado para avançar ao projeto
- Compreender e aplicar a arquitetura MVC separando responsabilidades em camadas distintas e funcionais
- Integrar interface gráfica (tkinter) com lógica de negócio de forma desacoplada
- Entregar um produto final organizado em pastas, documentado e funcional

### Indicadores

**Indicador 1:** Define IDE conforme aplicação a ser desenvolvida — o aluno instala, configura e justifica o uso do VS Code com extensões Python para o desenvolvimento da aplicação desktop.

**Indicador 2:** Escreve linhas de código conforme requisitos do projeto — o aluno implementa a calculadora desktop em Python com tkinter, seguindo a arquitetura MVC e os requisitos definidos (5 operadores, interface com imagens, tratamento de erros).

---

## Elementos de Competência

| Conhecimentos | Habilidades | Atitudes/Valores |
|---------------|-------------|------------------|
| • IDE: conceitos, instalação, extensões e usabilidade do VS Code<br>• Linguagem Python: variáveis, tipos, condicionais, laços, funções e orientação a objetos<br>• Arquitetura MVC: conceitos, camadas e responsabilidades<br>• Interface gráfica com tkinter: widgets, layout e eventos<br>• Tratamento de exceção: try/except e validação de entrada | • Interpretar requisitos e transformá-los em código funcional<br>• Desenvolver raciocínio lógico na construção de algoritmos<br>• Categorizar etapas do processo de desenvolvimento (configurar → codificar → testar)<br>• Utilizar termos técnicos como MVC, widget, evento, exceção e IDE | • Responsabilidade com os prazos e entregas de cada aula<br>• Proatividade na resolução de erros e bugs<br>• Colaboração ao compartilhar soluções com os colegas<br>• Organização do ambiente de trabalho (pastas, arquivos, versionamento)<br>• Iniciativa na proposição de melhorias ao projeto |

---

## Sugestões de Atividades de Aprendizagem

---

### 🎓 Aula 1 – Configurando o Ambiente e Primeiros Passos com Python

**Objetivo**
Instalar e configurar o ambiente de desenvolvimento (Python + VS Code) e escrever os primeiros programas em Python, compreendendo variáveis, tipos de dados e entrada/saída.

**Atividades**
- Instalação do Python 3 e VS Code com extensões (Python, Pylance, Code Runner)
- Demonstração da interface do VS Code: terminal integrado, explorador de arquivos, execução de scripts
- Exercício prático: programa que recebe nome e idade do usuário e exibe uma mensagem formatada
- Exercício prático: calculadora simples no terminal com `input()` e operações básicas
- Discussão: "Por que escolhemos o VS Code para este projeto?"

**Indicador trabalhado**
✔️ Indicador 1 — Define IDE conforme aplicação a ser desenvolvida

**Descrição alinhada ao indicador**
O aluno instala o VS Code, configura as extensões necessárias para Python e justifica a escolha da IDE com base nas funcionalidades oferecidas (IntelliSense, terminal integrado, depurador). Ao final da aula, o ambiente está pronto para o desenvolvimento do projeto.

---

### 🎓 Aula 2 – Lógica de Programação: Condicionais, Laços e Listas

**Objetivo**
Desenvolver raciocínio lógico com estruturas de controle de fluxo (if/elif/else, for, while) e trabalhar com listas e dicionários como estruturas de dados fundamentais.

**Atividades**
- Revisão de variáveis e tipos com exercícios rápidos (quiz no terminal)
- Exercício: classificador de notas com `if/elif/else`
- Exercício: tabuada com `for` e `while`
- Exercício: menu interativo de calculadora no terminal usando `while` e `if`
- Desafio: programa que lê uma lista de números e exibe o maior, menor e média

**Indicador trabalhado**
✔️ Indicador 2 — Escreve linhas de código conforme requisitos do projeto

**Descrição alinhada ao indicador**
O aluno escreve programas com estruturas de controle que resolvem problemas reais, desenvolvendo a base lógica necessária para implementar as regras de negócio da calculadora (validação de operadores, tratamento de erros, fluxo de cálculo).

---

### 🎓 Aula 3 – Funções e Tratamento de Exceções

**Objetivo**
Compreender o conceito de funções como blocos reutilizáveis de código, aplicar parâmetros e retornos, e tratar erros com `try/except` — habilidades diretamente usadas no Model da calculadora.

**Atividades**
- Conceito de função: definição, parâmetros, retorno e escopo
- Exercício: refatorar a calculadora do terminal da Aula 2 usando funções (`somar`, `subtrair`, `multiplicar`, `dividir`)
- Introdução ao `try/except`: o que são exceções e quando ocorrem
- Exercício: função `dividir()` com tratamento de `ZeroDivisionError`
- Exercício: função `calcular(expressao)` que valida a entrada antes de processar
- Discussão: "Como o tratamento de erros melhora a experiência do usuário?"

**Indicador trabalhado**
✔️ Indicador 2 — Escreve linhas de código conforme requisitos do projeto

**Descrição alinhada ao indicador**
O aluno escreve funções com parâmetros e retorno, aplica `try/except` para tratar erros de divisão por zero e entradas inválidas — lógica idêntica à que será implementada no `model.py` do projeto final.

---

### 🎓 Aula 4 – Introdução à Arquitetura de Software e ao Projeto

**Objetivo**
Apresentar o conceito de arquitetura MVC, compreender a separação de responsabilidades entre camadas e iniciar a estrutura do projeto calculadora com a implementação do Model.

**Atividades**
- Apresentação do conceito de arquitetura de software: "Por que organizar o código em camadas?"
- Diagrama MVC no quadro: Model → Controller → View, com exemplos do cotidiano
- Criação da estrutura de pastas do projeto (`app/`, `assets/`, `scripts/`, `docs/`)
- Implementação e explicação linha a linha do `model.py` (`CalculatorModel`, `append`, `clear`, `backspace`, `evaluate`)
- Teste do Model isolado no terminal: instanciar a classe e chamar os métodos manualmente
- Discussão: "O que acontece se misturarmos lógica com interface?"

**Indicador trabalhado**
✔️ Indicador 1 e Indicador 2

**Descrição alinhada ao indicador**
O aluno compreende a escolha arquitetural do projeto e implementa a primeira camada (Model) de forma isolada e testável, demonstrando que sabe escrever código organizado conforme os requisitos do projeto.

---

### 🎓 Aula 5 – Interface Gráfica com tkinter: Construindo a View

**Objetivo**
Introduzir o tkinter como biblioteca de interface gráfica, compreender o sistema de widgets e layout, e implementar a View da calculadora com display e botões usando imagens PNG.

**Atividades**
- Introdução ao tkinter: janela, widgets (`Label`, `Button`, `Frame`), gerenciadores de layout (`pack`, `grid`)
- Demonstração ao vivo: janela simples com botão que exibe mensagem
- Apresentação do Pillow: geração das imagens dos botões com `gerar_assets.py`
- Implementação e explicação do `view.py`: constantes de cor, `LAYOUT`, `_build_display()`, `_build_buttons()`
- Execução da View isolada (sem Controller) para visualizar a interface
- Discussão: "Por que guardamos as imagens em `self._images`?" (garbage collector)

**Indicador trabalhado**
✔️ Indicador 2 — Escreve linhas de código conforme requisitos do projeto

**Descrição alinhada ao indicador**
O aluno implementa a camada View com widgets tkinter, gerencia imagens com Pillow e compreende o ciclo de vida dos objetos em Python — escrevendo código que atende diretamente ao requisito de interface gráfica com imagens e cores.

---

### 🎓 Aula 6 – Controller: Conectando as Camadas e Finalizando o Projeto

**Objetivo**
Implementar o Controller como intermediário entre Model e View, conectar as três camadas, adicionar suporte a teclado e entregar o projeto funcionando de ponta a ponta.

**Atividades**
- Revisão do fluxo MVC com diagrama: "O que já temos? O que falta?"
- Implementação e explicação do `controller.py`: `_bind_buttons()`, `_on_press()`, `_on_key()`
- Destaque técnico: o problema do `lambda` em loops e a solução `lambda l=label: ...`
- Implementação do `main.py`: instanciar Model, View e Controller e chamar `mainloop()`
- Execução completa do projeto e testes manuais: operações, parênteses, erros, teclado
- Correção de bugs ao vivo com o depurador do VS Code

**Indicador trabalhado**
✔️ Indicador 2 — Escreve linhas de código conforme requisitos do projeto

**Descrição alinhada ao indicador**
O aluno integra as três camadas MVC em um produto funcional, testa os requisitos (5 operadores, tratamento de erros, atalhos de teclado) e utiliza o depurador da IDE para identificar e corrigir problemas — demonstrando domínio completo do ciclo de desenvolvimento.

---

### 🎓 Aula 7 – Documentação, Organização e Apresentação do Projeto

**Objetivo**
Documentar o projeto com README e pasta `docs/`, organizar o repositório seguindo boas práticas e apresentar o produto final para a turma com justificativas técnicas das escolhas realizadas.

**Atividades**
- Apresentação da importância da documentação no mercado de trabalho
- Revisão e complementação do `README.md` e da pasta `docs/`
- Organização final das pastas e arquivos do projeto
- Apresentação individual/dupla: cada aluno explica uma camada do MVC (Model, View ou Controller) e demonstra o projeto funcionando
- Autoavaliação: "O que aprendi? O que faria diferente?"
- Discussão final: próximos passos (banco de dados, versionamento com Git, deploy)

**Indicador trabalhado**
✔️ Indicador 1 e Indicador 2

**Descrição alinhada ao indicador**
O aluno demonstra domínio sobre as escolhas de IDE e ferramentas (Indicador 1) e apresenta o código desenvolvido com justificativas técnicas (Indicador 2), consolidando o aprendizado da situação de aprendizagem.

---

## Estratégias de Avaliação para esta Situação de Aprendizagem

### Procedimentos de Avaliação

- **Avaliação diagnóstica:** Roda de conversa na Aula 1 para identificar o conhecimento prévio dos alunos sobre programação, IDEs e lógica de programação. Perguntas norteadoras: "Você já programou antes?", "O que é uma IDE para você?", "O que você entende por arquitetura de software?"

- **Avaliação formativa:** Observação contínua durante os exercícios práticos de cada aula. O docente circula pela sala, verifica o código dos alunos, faz perguntas orais e registra o progresso em ficha de observação. Ao final de cada aula, os alunos respondem: "O que aprendi hoje? Qual foi minha maior dificuldade?"

- **Avaliação somativa:** Entrega do projeto calculadora completo e funcional na Aula 7, com apresentação oral. O aluno deve demonstrar o projeto rodando, explicar a arquitetura MVC e justificar as escolhas técnicas realizadas.

### Instrumentos de Avaliação

- **Ficha de observação** — registro do engajamento, participação e evolução técnica durante as aulas práticas
- **Exercícios práticos** — entrega dos códigos desenvolvidos nas Aulas 1, 2 e 3 (Python básico)
- **Projeto final** — entrega do repositório completo com `main.py`, pasta `app/`, `assets/`, `docs/` e `README.md`
- **Apresentação oral** — demonstração do projeto funcionando com explicação técnica das camadas MVC
- **Autoavaliação** — reflexão escrita na Aula 7 sobre o processo de aprendizagem

---

## Orientações específicas para esta Situação de Aprendizagem

- **Estabelecer ambiente colaborativo:** Incentivar que os alunos compartilhem erros e soluções em voz alta. Erros de código são oportunidades de aprendizagem coletiva — o docente deve normalizar o erro como parte do processo de desenvolvimento.

- **Foco na aplicação prática:** Cada conceito teórico deve ser imediatamente seguido de um exercício prático. Evitar aulas expositivas longas; o aluno aprende programação programando.

- **Suporte individualizado:** Nas aulas de projeto (4 a 7), o docente deve circular pela sala e atender dúvidas individualmente. Alunos com maior dificuldade podem ser pareados com alunos mais avançados (programação em dupla).

- **Incentivo à reflexão crítica:** Ao apresentar a arquitetura MVC, questionar os alunos: "O que aconteceria se colocássemos o `eval()` dentro da View?" Estimular o pensamento sobre consequências das escolhas de design.

- **Monitoramento contínuo:** Utilizar a ficha de observação em todas as aulas para registrar quais alunos estão com dificuldade nos fundamentos de Python antes de avançar para o projeto. Se necessário, dedicar mais tempo nas Aulas 2 e 3 antes de iniciar o MVC.

---

## Recursos Didáticos

### RD Padrão

- Computadores com Python 3.10+, VS Code e extensões instaladas
- Projetor para demonstrações ao vivo de código
- Quadro branco para diagramas de arquitetura MVC e fluxos de dados
- Repositório do projeto calculadora com código comentado e pasta `docs/`
- Slides de apoio com conceitos-chave de cada aula

### RD Complementar

- [Documentação oficial do Python](https://docs.python.org/pt-br/3/) — referência de sintaxe e bibliotecas
- [Documentação do tkinter](https://docs.python.org/3/library/tkinter.html) — widgets e eventos
- [Documentação do Pillow](https://pillow.readthedocs.io/) — manipulação de imagens
- [Real Python — tkinter tutorial](https://realpython.com/python-gui-tkinter/) — tutorial prático em inglês
- Pasta `docs/` do projeto com diagramas, fluxos e referência de cada camada MVC
