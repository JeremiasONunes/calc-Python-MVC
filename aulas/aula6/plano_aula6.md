# PLANO DE TRABALHO DOCENTE

## MODELO PEDAGÓGICO SENAC

**Curso:** Técnico em Desenvolvimento de Sistemas
**Carga Horária Total:** 140 horas
**Carga Horária da UC:** 21 horas

**Docente:** ___________________________

---

## PLANO DE AULA – Controller: Integrando as Camadas e Entregando o Produto

📌 **Disciplina:** UC 5 — Desenvolver Aplicações Desktop
👨🏫 **Mentor(a):** ___________________________
📆 **Data:** ___________ / Aula nº 6
⏰ **Duração:** 3 horas (180 minutos)

---

## 📖 Planejamento

### 📌 Conteúdo Formativo
- Papel do Controller no padrão MVC: intermediário entre View e Model
- Binding de eventos: conectando botões e teclado a callbacks
- O problema do `lambda` em loops e a solução com argumento padrão
- Implementação da classe `CalculatorController`
- Implementação do `main.py` como ponto de entrada da aplicação
- Depuração com o debugger do VS Code: breakpoints e inspeção de variáveis
- Teste de integração: executando o projeto completo de ponta a ponta

### 🎯 Objetivo Geral
Implementar a camada Controller da calculadora, conectar as três camadas MVC através do `main.py` e entregar o projeto funcionando de ponta a ponta — testando todos os requisitos (5 operadores, parênteses, tratamento de erros e atalhos de teclado) com o depurador do VS Code.

### 💡 Habilidades e Competências
✅ Implementar o Controller como intermediário entre Model e View sem violar o desacoplamento
✅ Compreender e resolver o problema do `lambda` em loops com argumento padrão
✅ Registrar eventos de teclado com `bind("<Key>")` e mapear teclas a ações
✅ Utilizar breakpoints no VS Code para inspecionar o fluxo de execução
✅ Testar todos os requisitos do projeto de forma sistemática

### 📌 Materiais Necessários
📌 Computadores com projeto completo das Aulas 4 e 5 (`app/model.py` e `app/view.py`)
📌 Pillow instalado e pasta `assets/` com os 20 PNGs gerados
📌 Projetor para demonstrações ao vivo de código e depuração
📌 Lista de atividades práticas (`atividades_aula6.md`)

---

## 🎓 Estratégias de Ensino e Aprendizagem

### Introdução e Contextualização (15 minutos)
**Metodologia Ativa — Revisão das Respostas do Desafio:**
O docente retoma as três perguntas do desafio da Aula 5 sobre o `controller.py`. Pede a três alunos que leiam suas respostas e conduz a discussão:

- *"O que o `lambda l=label` resolve?"*
- *"Quais métodos do Model são chamados dentro de `_on_press()`?"*
- *"Como o Controller sabe quais botões existem sem acessar os widgets?"*

Em seguida apresenta o objetivo da aula com impacto: *"Hoje é o dia em que a calculadora vai funcionar pela primeira vez. Temos o Model calculando, temos a View exibindo — falta o Controller ligando os dois. Ao final desta aula vocês vão entregar um produto completo."*

---

### **Tópico 1: O Problema do Lambda em Loops (25 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Erro Intencional:**
O docente demonstra o problema clássico do `lambda` em loops antes de implementar o Controller — porque este é o erro mais comum que os alunos cometem ao tentar fazer o binding dos botões:

```python
# PROBLEMA — todos os botões chamam _on_press com o último valor do loop
botoes = ["1", "2", "3", "+", "="]

callbacks_errados = []
for label in botoes:
    callbacks_errados.append(lambda: print(label))

# Testando — todos imprimem "=" (último valor de label)
for cb in callbacks_errados:
    cb()
# = 
# =
# =
# =
# =
```

```python
# SOLUÇÃO — captura o valor atual como argumento padrão
callbacks_corretos = []
for label in botoes:
    callbacks_corretos.append(lambda l=label: print(l))

# Testando — cada um imprime seu próprio valor
for cb in callbacks_corretos:
    cb()
# 1
# 2
# 3
# +
# =
```

O docente explica: *"Em Python, o `lambda` não captura o valor da variável no momento da criação — ele captura a referência. Quando o loop termina, `label` vale o último elemento. O `l=label` força a captura do valor atual como padrão do parâmetro."*

Em seguida mostra como isso aparece no Controller:

```python
# No _bind_buttons() do Controller
for row in LAYOUT:
    for label in row:
        # ❌ Errado — todos chamariam _on_press com o último label
        self.view.bind_button(label, lambda: self._on_press(label))

        # ✅ Correto — cada botão captura seu próprio label
        self.view.bind_button(label, lambda l=label: self._on_press(l))
```

#### 📌 Atividade Prática 1:
🎯 **Objetivo:** Fixar o problema do lambda em loops antes de implementar o Controller.
📝 **Tarefa:**
- **Metodologia Ativa — Diagnóstico e Correção:**
O aluno recebe o trecho de código abaixo com o erro do lambda e deve:
1. Executar e observar o comportamento incorreto
2. Corrigir usando argumento padrão
3. Executar novamente e confirmar o comportamento correto

```python
import tkinter as tk

janela = tk.Tk()
rotulos = ["C", "⌫", "7", "8", "9", "/", "4", "5", "6", "*"]

for i, label in enumerate(rotulos):
    linha, coluna = divmod(i, 4)
    # BUG: todos os botões imprimem o mesmo valor
    tk.Button(janela, text=label,
              command=lambda: print(f"Clicou: {label}"),
              width=4, height=2).grid(row=linha, column=coluna)

janela.mainloop()
```

**Parte do Projeto Construída:** Compreensão do problema mais comum no binding de botões — evita o bug silencioso que faria todos os botões da calculadora executar a mesma ação.

---

### **Tópico 2: Implementando o Controller (45 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Coding com Arquitetura Explícita:**
O docente implementa o `controller.py` ao vivo, pausando em cada método para explicar a decisão:

```python
"""Controller: conecta Model e View.

Recebe eventos da View, aciona o Model e devolve o resultado
de volta para a View atualizar o display.
"""
from app.model import CalculatorModel
from app.view import CalculatorView, LAYOUT


class CalculatorController:
    """Intermediário entre a interface gráfica e a lógica de cálculo."""

    def __init__(self, model: CalculatorModel, view: CalculatorView):
        self.model = model  # referência ao Model
        self.view = view    # referência à View
        self._bind_buttons()   # conecta cliques dos botões
        self._bind_keyboard()  # conecta teclado físico

    def _bind_buttons(self):
        """Associa cada botão ao _on_press com seu rótulo correto.

        Usa lambda com argumento padrão (l=label) para capturar
        o valor correto em cada iteração do loop.
        """
        for row in LAYOUT:
            for label in row:
                self.view.bind_button(
                    label, lambda l=label: self._on_press(l)
                )

    def _bind_keyboard(self):
        """Registra listener de teclado na janela principal."""
        self.view.bind("<Key>", self._on_key)

    def _on_press(self, label: str):
        """Processa o pressionamento de um botão ou tecla.

        Decide qual ação executar no Model com base no rótulo
        e atualiza o display da View em seguida.
        """
        if label == "C":
            self.model.clear()
        elif label == "⌫":
            self.model.backspace()
        elif label == "=":
            result = self.model.evaluate()
            self.view.set_display(result, result)
            return  # sai antes de atualizar com expression
        else:
            self.model.append(label)

        expr = self.model.expression
        self.view.set_display(expr, expr or "0")

    def _on_key(self, event):
        """Converte eventos de teclado em rótulos e repassa ao _on_press."""
        key_map = {
            "Return":    "=",
            "BackSpace": "⌫",
            "Escape":    "C",
        }
        label = key_map.get(event.keysym, event.char)
        valid = set("0123456789+-*/().")
        if label in valid or label in ("=", "⌫", "C"):
            self._on_press(label)
```

O docente destaca os três pontos críticos:
- *"`_bind_buttons()` usa `LAYOUT` importado da View — o Controller sabe quais botões existem sem tocar nos widgets"*
- *"`_on_press()` é o único lugar onde se decide o que fazer — toda lógica de fluxo está aqui"*
- *"`_on_key()` reutiliza `_on_press()` — não duplica código para teclado e mouse"*

#### 📌 Atividade Prática 2:
🎯 **Objetivo:** Implementar o `controller.py` e criar o `main.py` para integrar as três camadas.
📝 **Tarefa:**
- **Metodologia Ativa — Construção Guiada do Projeto:**
O aluno implementa o `app/controller.py` seguindo o código demonstrado. Em seguida cria o `main.py`:

```python
# main.py
"""Ponto de entrada da calculadora MVC.

Instancia as três camadas e inicia o loop da interface.
"""
from app.model import CalculatorModel
from app.view import CalculatorView
from app.controller import CalculatorController

if __name__ == "__main__":
    model = CalculatorModel()          # camada de lógica
    view  = CalculatorView()           # camada de interface
    CalculatorController(model, view)  # conecta as duas camadas
    view.mainloop()                    # inicia o loop de eventos
```

O aluno executa `python main.py` e verifica se a calculadora abre e responde aos cliques.

**Parte do Projeto Construída:** Projeto completo e funcional — as três camadas MVC integradas e rodando.

---

### **Tópico 3: Depuração com o VS Code (30 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Live Debugging:**
O docente configura e usa o depurador do VS Code ao vivo para inspecionar o fluxo de execução da calculadora:

**Passo 1 — Configurar o launch.json:**
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Calculadora",
            "type": "debugpy",
            "request": "launch",
            "program": "${workspaceFolder}/main.py"
        }
    ]
}
```

**Passo 2 — Colocar breakpoints estratégicos:**
- Linha do `_on_press()` no Controller — para ver qual `label` chega
- Linha do `evaluate()` no Model — para ver a `expression` antes do cálculo
- Linha do `set_display()` na View — para ver o que será exibido

**Passo 3 — Executar em modo debug e demonstrar:**
- Clicar no botão `3` e pausar no breakpoint do `_on_press`
- Inspecionar o valor de `label` no painel de variáveis
- Avançar passo a passo (`F10`) até o `model.append()`
- Inspecionar `model.expression` após o append
- Continuar (`F5`) e clicar em `=`
- Pausar no `evaluate()` e inspecionar a `expression` antes do `eval()`

O docente pergunta: *"Sem o depurador, como vocês descobririam que o lambda estava errado e todos os botões chamavam o mesmo label?"*

#### 📌 Atividade Prática 3:
🎯 **Objetivo:** Usar o depurador para inspecionar o fluxo e encontrar um bug proposital.
📝 **Tarefa:**
- **Metodologia Ativa — Caça ao Bug:**
O docente introduz propositalmente um bug no `_on_press()` — troca a ordem dos `elif`:

```python
# VERSÃO COM BUG — o aluno deve encontrar com o depurador
def _on_press(self, label: str):
    if label == "C":
        self.model.clear()
    elif label == "=":          # ← trocado de lugar
        result = self.model.evaluate()
        self.view.set_display(result, result)
        return
    elif label == "⌫":         # ← trocado de lugar
        self.model.backspace()
    else:
        self.model.append(label)

    expr = self.model.expression
    self.view.set_display(expr, expr or "0")
    # BUG: após o "=", o display mostra o resultado mas
    # a expressão continua acumulando na linha superior
```

O aluno deve:
1. Executar a calculadora e identificar o comportamento incorreto
2. Colocar um breakpoint no `_on_press()` e usar o depurador para rastrear o fluxo
3. Identificar a causa do bug e corrigir

**Parte do Projeto Construída:** Habilidade de depuração — competência profissional essencial para qualquer desenvolvedor.

---

### **Tópico 4: Teste de Requisitos e Revisão Final (25 minutos)**

#### 📌 Demonstração Prática:
**Metodologia Ativa — Checklist de Requisitos ao Vivo:**
O docente executa a calculadora e testa cada requisito do projeto sistematicamente, marcando no quadro:

```
CHECKLIST DE REQUISITOS
────────────────────────────────────────────
☐ Operação: adição          3 + 5 = 8
☐ Operação: subtração       10 - 3 = 7
☐ Operação: multiplicação   4 * 6 = 24
☐ Operação: divisão         15 / 4 = 3.75
☐ Operação: parênteses      (3+5)*2 = 16
☐ Botão C limpa tudo
☐ Botão ⌫ apaga último caractere
☐ Divisão por zero → mensagem de erro
☐ Expressão inválida → mensagem de erro
☐ Tecla Enter → calcula
☐ Tecla Backspace → apaga
☐ Tecla Esc → limpa
☐ Encadeamento: resultado vira nova expressão
```

#### 📌 Atividade Prática 4:
🎯 **Objetivo:** Executar o checklist de requisitos e registrar os resultados.
📝 **Tarefa:**
- **Metodologia Ativa — Teste Sistemático:**
O aluno executa `python main.py` e testa cada item do checklist acima, registrando:
- ✅ Passou
- ❌ Falhou — descreve o comportamento observado
- 🐛 Bug encontrado — descreve o bug e tenta corrigir

Ao final, o aluno deve ter todos os 13 itens marcados como ✅. Qualquer ❌ deve ser investigado com o depurador antes de encerrar a aula.

**Parte do Projeto Construída:** Projeto validado contra todos os requisitos — produto pronto para apresentação na Aula 7.

---

### Encerramento e Reflexão (20 minutos)

#### 📌 Discussão em grupo:
**Metodologia Ativa — Retrospectiva do Projeto:**
O docente conduz uma retrospectiva rápida percorrendo a evolução do projeto aula a aula:

```
Aula 1 → variáveis e operadores
Aula 2 → condicionais e laços
Aula 3 → funções e exceções        → model_funcional.py
Aula 4 → MVC + classes             → app/model.py  ✅
Aula 5 → tkinter + Pillow          → app/view.py   ✅
Aula 6 → Controller + integração   → app/controller.py + main.py ✅
                                      PRODUTO ENTREGUE 🎉
```

Perguntas para reflexão:
- *"Se o cliente pedisse para trocar o tkinter por outra biblioteca de interface, qual arquivo você mudaria? Apenas ele?"*
- *"Se a lógica de cálculo precisasse mudar (ex: suportar frações), qual arquivo você tocaria?"*
- *"O que o MVC nos deu que o código procedural da Aula 2 não tinha?"*

#### 📌 Desafio para a próxima aula:
**Metodologia Ativa — Preparação para Apresentação:**
O aluno deve preparar uma explicação de **2 minutos** sobre a camada que implementou com mais dificuldade (Model, View ou Controller), respondendo:
1. Qual é a responsabilidade dessa camada?
2. Qual foi o maior desafio ao implementá-la?
3. Como ela se comunica com as outras camadas?

---

### 📌 Objetos de Aprendizagem
📝 **Materiais Didáticos Utilizados:**
- Arquivo `atividades_aula6.md` com 3 atividades práticas contextualizadas
- Código-fonte: `app/controller.py`, `main.py`
- Checklist de requisitos impresso ou projetado
- Configuração do `launch.json` para depuração no VS Code
- Documentação tkinter — eventos: [https://docs.python.org/3/library/tkinter.html#bindings-and-events](https://docs.python.org/3/library/tkinter.html#bindings-and-events)

---

## 🎯 Avaliação

### **Avaliação Formativa (Durante a aula):**
✅ Correção do bug do lambda na Atividade Prática 1
✅ Entrega do `app/controller.py` e `main.py` com a calculadora funcionando
✅ Uso do depurador para identificar e corrigir o bug proposital na Atividade 3
✅ Checklist de requisitos com todos os 13 itens validados

### **Avaliação Somativa (Entregáveis):**
✅ Projeto completo executando sem erros: `python main.py`
✅ Todos os 13 requisitos do checklist validados e registrados
✅ Preparação da explicação de 2 minutos para a Aula 7
✅ Atividade da lista resolvida e entregue

### **Critérios de Qualidade:**
- **Excelente (9-10):** Projeto completo, todos os requisitos passando, bug encontrado e corrigido com o depurador, resolve atividade difícil
- **Bom (7-8):** Projeto funcional com pelo menos 10 requisitos passando, usou o depurador com auxílio, resolve atividade média
- **Satisfatório (6-7):** Projeto funciona com auxílio do docente, pelo menos 7 requisitos passando, resolve atividade fácil
- **Insatisfatório (<6):** `main.py` não executa ou Controller não conecta Model e View corretamente

---

## 🎓 Conclusão

### **Aprendizado Esperado:**

🎯 **Conhecimento Técnico:**
- Implementa o Controller como intermediário sem violar o desacoplamento MVC
- Resolve o problema do `lambda` em loops com argumento padrão
- Utiliza o depurador do VS Code com breakpoints para rastrear o fluxo de execução

🎯 **Aplicação Prática:**
- Integra três camadas de software independentes em um produto funcional
- Testa sistematicamente todos os requisitos do projeto com um checklist
- Identifica e corrige bugs usando ferramentas profissionais de depuração

🎯 **Competências Profissionais:**
- Compreende que entregar um produto funcional exige teste sistemático, não apenas execução casual
- Desenvolve o hábito de usar o depurador em vez de `print()` para investigar problemas
- Reconhece o valor do MVC ao responder: "qual arquivo eu mudo se o cliente pedir X?"

### **Conexão com o Projeto:**
O projeto calculadora está completo. As três camadas MVC foram implementadas, testadas isoladamente e integradas em um produto funcional. O aluno passou por todo o ciclo de desenvolvimento: requisitos → arquitetura → implementação → teste → entrega.

### **Preparação para Próxima Aula:**
Na Aula 7 o aluno apresentará o projeto para a turma, explicando as escolhas técnicas e demonstrando o produto funcionando. A preparação da explicação de 2 minutos solicitada como desafio é o roteiro dessa apresentação.
