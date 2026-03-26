# 📚 Documentação — Calculadora MVC

Bem-vindo à documentação técnica do projeto. Navegue pelos arquivos abaixo para entender cada aspecto da aplicação.

---

## Índice

| Arquivo | Conteúdo |
|---------|----------|
| [01-arquitetura.md](01-arquitetura.md) | Visão geral da arquitetura MVC, fluxo de dados e decisões de design |
| [02-model.md](02-model.md) | Documentação completa da camada Model |
| [03-view.md](03-view.md) | Documentação completa da camada View |
| [04-controller.md](04-controller.md) | Documentação completa da camada Controller |
| [05-assets.md](05-assets.md) | Como as imagens dos botões são geradas e personalizadas |

---

## Visão Rápida do Projeto

```
calculadora/
├── main.py              # Ponto de entrada
├── app/
│   ├── model.py         # Lógica e estado
│   ├── view.py          # Interface gráfica
│   └── controller.py    # Intermediário
├── assets/              # Imagens PNG dos botões
├── scripts/
│   └── gerar_assets.py  # Gerador de imagens
└── docs/                # Esta documentação
```

---

## Tecnologias

| Tecnologia | Uso |
|------------|-----|
| Python 3.10+ | Linguagem principal |
| tkinter | Interface gráfica |
| Pillow | Geração das imagens dos botões |
