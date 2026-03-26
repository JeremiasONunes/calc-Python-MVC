# 🧮 Calculadora MVC

Calculadora desktop desenvolvida em **Python** com interface gráfica **tkinter**, seguindo a arquitetura **MVC (Model-View-Controller)**. Os botões são renderizados com imagens PNG geradas dinamicamente via **Pillow**, com tema escuro e cores por categoria de operação.

---

## 📋 Funcionalidades

| Funcionalidade | Descrição |
|----------------|-----------|
| Operações básicas | Adição `+`, subtração `-`, multiplicação `*`, divisão `/` |
| Agrupamento | Parênteses `(` `)` para controle de precedência |
| Display duplo | Linha superior mostra a expressão; linha inferior o resultado |
| Limpar | Botão `C` apaga toda a expressão |
| Apagar | Botão `⌫` remove o último caractere digitado |
| Decimal | Suporte ao ponto `.` para números fracionários |
| Encadeamento | Após `=`, o resultado vira base para a próxima operação |
| Teclado | Todas as ações disponíveis via teclado físico |
| Tratamento de erros | Divisão por zero e expressões inválidas exibem mensagem amigável |

---

## ⌨️ Atalhos de Teclado

| Tecla | Ação |
|-------|------|
| `0` a `9` | Inserir dígito |
| `+`  `-`  `*`  `/` | Inserir operador |
| `(` `)` | Inserir parêntese |
| `.` | Inserir ponto decimal |
| `Enter` | Calcular resultado (`=`) |
| `Backspace` | Apagar último caractere (`⌫`) |
| `Esc` | Limpar tudo (`C`) |

---

## 🗂️ Estrutura do Projeto

```
calculadora/
│
├── main.py                  # Ponto de entrada: instancia Model, View e Controller
│
├── app/                     # Pacote principal com as 3 camadas MVC
│   ├── __init__.py          # Marca a pasta como pacote Python
│   ├── model.py             # Camada Model: lógica e estado do cálculo
│   ├── view.py              # Camada View: interface gráfica tkinter
│   └── controller.py        # Camada Controller: intermediário entre Model e View
│
├── assets/                  # Imagens PNG dos botões geradas pelo Pillow
│   ├── btn_0.png ... btn_9.png
│   ├── btn_plus.png         # +
│   ├── btn_minus.png        # -
│   ├── btn_mul.png          # *
│   ├── btn_div.png          # /
│   ├── btn_lpar.png         # (
│   ├── btn_rpar.png         # )
│   ├── btn_equal.png        # =
│   ├── btn_dot.png          # .
│   ├── btn_C.png            # Limpar
│   └── btn_back.png         # ⌫ Apagar
│
└── scripts/
    └── gerar_assets.py      # Utilitário para regenerar todas as imagens
```

---

## 🏗️ Arquitetura MVC

O padrão **MVC** separa a aplicação em três responsabilidades distintas, facilitando manutenção e evolução do código:

```
  Usuário clica ou digita
          │
          ▼
  ┌───────────────┐        evento         ┌────────────────────┐
  │     VIEW      │ ────────────────────► │    CONTROLLER      │
  │  (view.py)    │                       │  (controller.py)   │
  │               │ ◄──── atualiza UI ─── │                    │
  └───────────────┘                       └────────┬───────────┘
                                                   │ chama método
                                                   ▼
                                          ┌────────────────────┐
                                          │      MODEL         │
                                          │   (model.py)       │
                                          │                    │
                                          │  - expression      │
                                          │  - append()        │
                                          │  - clear()         │
                                          │  - backspace()     │
                                          │  - evaluate()      │
                                          └────────────────────┘
```

### Responsabilidades de cada camada

**Model — `app/model.py`**
- Armazena a expressão atual como string
- Expõe métodos para manipular e avaliar a expressão
- Valida os caracteres antes de executar o `eval`
- Trata erros de divisão por zero e expressões malformadas
- Não conhece nada sobre a interface gráfica

**View — `app/view.py`**
- Cria a janela principal com tkinter
- Renderiza o display duplo (expressão + resultado)
- Carrega as imagens PNG dos botões via Pillow
- Posiciona os botões em grade com `grid()`
- Não contém lógica de cálculo — apenas exibe e delega eventos

**Controller — `app/controller.py`**
- Recebe o clique de cada botão via `bind_button()`
- Recebe eventos de teclado via `bind("<Key>")`
- Decide qual método do Model chamar com base no rótulo
- Após cada ação, lê o estado do Model e atualiza o display da View

---

## 🎨 Interface e Design

### Tema de cores

| Elemento | Cor HEX | Descrição |
|----------|---------|-----------|
| Fundo da janela | `#1A1A2E` | Azul muito escuro |
| Fundo do display | `#16213E` | Azul escuro |
| Texto da expressão | `#888888` | Cinza médio |
| Texto do resultado | `#E0E0E0` | Branco suave |

### Cores dos botões

| Categoria | Cor HEX | Botões |
|-----------|---------|--------|
| Números | `#2C3E50` | `0` a `9` e `.` |
| Operadores | `#3498DB` | `+` `-` `*` `/` |
| Parênteses | `#9B59B6` | `(` `)` |
| Igual | `#FF6B35` | `=` |
| Ações | `#E74C3C` | `C` `⌫` |

### Layout da grade de botões

```
┌───┬───┬───┬───┐
│ C │ ⌫ │ ( │ ) │
├───┼───┼───┼───┤
│ 7 │ 8 │ 9 │ / │
├───┼───┼───┼───┤
│ 4 │ 5 │ 6 │ * │
├───┼───┼───┼───┤
│ 1 │ 2 │ 3 │ - │
├───┼───┼───┼───┤
│ 0 │ . │ = │ + │
└───┴───┴───┴───┘
```

---

## 🔒 Segurança

O uso de `eval()` é protegido por uma validação de lista branca de caracteres antes da execução:

```python
allowed = set("0123456789+-*/().% ")
if not all(c in allowed for c in self.expression):
    raise ValueError("Expressão inválida")
```

Qualquer caractere fora desse conjunto lança uma exceção antes de chegar ao `eval`, impedindo injeção de código arbitrário.

---

## 🚀 Como Executar

### Pré-requisitos

- Python **3.10** ou superior
- Biblioteca **Pillow**

> O tkinter já vem incluído na instalação padrão do Python no Windows.

### 1. Criar e ativar ambiente virtual (recomendado)

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Instalar dependências

```bash
pip install pillow
```

### 3. Executar a calculadora

```bash
cd calculadora
python main.py
```

### 4. Regenerar imagens dos botões (opcional)

Necessário apenas se quiser alterar cores, tamanhos ou fontes dos botões:

```bash
python scripts/gerar_assets.py
```

---

## 🛠️ Tecnologias

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| [Python](https://www.python.org/) | 3.10+ | Linguagem principal |
| [tkinter](https://docs.python.org/3/library/tkinter.html) | built-in | Interface gráfica desktop |
| [Pillow](https://python-pillow.org/) | 10+ | Geração das imagens PNG dos botões |

---

## 🧩 Como Estender o Projeto

Algumas sugestões para evoluir a calculadora:

- **Histórico de cálculos** — adicionar um método `history` no Model e um painel lateral na View
- **Tema claro** — criar constantes de cor alternativas e um botão de toggle na View
- **Mais operadores** — adicionar `%` (módulo) ou `**` (potência) seguindo o mesmo padrão de botão
- **Testes unitários** — o Model é totalmente independente da UI, facilitando testes com `unittest` ou `pytest`
