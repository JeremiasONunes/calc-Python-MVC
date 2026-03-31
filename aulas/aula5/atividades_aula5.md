# 📝 Atividades — Aula 5
## Interface Gráfica com tkinter: Construindo a View

> Salve cada atividade em um arquivo `.py` separado com o nome indicado.
> Nenhuma atividade deve conter lógica de cálculo — apenas interface.

---

## 🟢 Fácil — `atividade1_janela_display.py`

### Contexto
Antes de construir a View completa da calculadora, você precisa dominar o básico do tkinter: criar uma janela, posicionar widgets e atualizar o display dinamicamente com `StringVar`.

### Tarefa
Crie uma janela com tema escuro que simule apenas o **display** da calculadora:

- Fundo da janela: `#1A1A2E`
- Um `tk.Frame` com fundo `#16213E` ocupando toda a largura
- Dentro do frame, dois `tk.Label`:
  - Superior: fonte Consolas 13px, cor `#888888`, alinhado à direita — exibe a expressão
  - Inferior: fonte Consolas 28px bold, cor `#E0E0E0`, alinhado à direita — exibe o resultado
- Quatro botões abaixo do display (`7`, `8`, `9`, `C`) usando `grid()`
- Ao clicar em `7`, `8` ou `9`: o número é concatenado no label superior e exibido no inferior
- Ao clicar em `C`: ambos os labels voltam ao estado inicial (`""` e `"0"`)

**Saída esperada:**
```
┌──────────────────┐
│              7+8 │  ← label superior (expressão)
│               15 │  ← label inferior (resultado)
├────┬────┬────┬───┤
│  7 │  8 │  9 │ C │
└────┴────┴────┴───┘
```

> 💡 Use `StringVar.get()` para ler o valor atual antes de concatenar.

---

## 🟡 Médio — `atividade2_botoes_imagem.py`

### Contexto
A calculadora usa imagens PNG nos botões para garantir aparência consistente em qualquer sistema operacional. Você precisa gerar e exibir essas imagens corretamente, resolvendo o problema do garbage collector.

### Tarefa
Crie um arquivo que gere **4 imagens PNG** de botões e as exiba em uma janela tkinter:

**Parte 1 — Gerar as imagens com Pillow:**
Crie a função `gerar_botao(label, cor, caminho)` que:
- Cria uma imagem `80x70` RGBA transparente
- Desenha um retângulo com cantos arredondados (`radius=14`) na cor informada
- Centraliza o texto `label` em branco com fonte Arial 22px
- Salva em `caminho`

Gere os 4 botões abaixo:
| Label | Cor |
|-------|-----|
| `+` | `#3498DB` |
| `-` | `#3498DB` |
| `*` | `#3498DB` |
| `/` | `#3498DB` |

**Parte 2 — Exibir na janela:**
- Crie uma janela com fundo `#1A1A2E`
- Carregue as 4 imagens com Pillow + `ImageTk.PhotoImage`
- Exiba os 4 botões em linha usando `grid()`
- Guarde as referências em um dicionário `self._images` para evitar o garbage collector
- Ao clicar em qualquer botão, exiba no terminal: `"Botão [label] clicado"`

> ⚠️ Demonstre o problema do GC: comente a linha que guarda a referência, execute e veja o botão em branco. Depois descomente e execute novamente.

---

## 🔴 Difícil — `atividade3_view_gorjeta.py`

### Contexto
Retomando o sistema de gorjetas da Aula 4, agora você deve construir a **View** da calculadora de gorjetas seguindo rigorosamente as responsabilidades da camada View do MVC:
- Nenhum `input()` na View
- Nenhum cálculo na View
- A View apenas exibe dados e expõe métodos para o Controller

### Tarefa
Crie a classe `GorjetaView` que herda de `tk.Tk` com a seguinte interface:

```
┌─────────────────────────────┐
│   CALCULADORA DE GORJETAS   │
├─────────────────────────────┤
│  Valor da conta:  R$ 0.00   │
│  Gorjeta (10%):   R$ 0.00   │
│  Total:           R$ 0.00   │
├──────────┬──────────────────┤
│  10%     │      15%         │
├──────────┼──────────────────┤
│  20%     │      Limpar      │
└──────────┴──────────────────┘
```

A classe deve ter:

| Método | Descrição |
|--------|-----------|
| `__init__()` | Constrói a janela, labels e botões |
| `set_valores(conta, gorjeta, total)` | Atualiza os três `StringVar` do display |
| `bind_botao(percentual, command)` | Associa callback ao botão do percentual |
| `bind_limpar(command)` | Associa callback ao botão Limpar |
| `pedir_valor()` | Abre um `simpledialog.askfloat()` e retorna o valor digitado |

Ao final, instancie `GorjetaView` e teste os métodos `set_valores` e `bind_botao` com callbacks temporários — sem usar o `GorjetaModel` ainda:

```python
view = GorjetaView()
view.set_valores(150.0, 22.50, 172.50)
view.bind_botao(10, lambda: print("10% clicado"))
view.bind_botao(15, lambda: print("15% clicado"))
view.bind_limpar(lambda: view.set_valores(0, 0, 0))
view.mainloop()
```

> 💡 `simpledialog` faz parte do tkinter: `from tkinter import simpledialog`
