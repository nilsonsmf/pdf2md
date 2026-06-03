# PDF to Markdown Converter

Converte arquivos PDF para Markdown utilizando a biblioteca [MarkItDown](https://github.com/microsoft/markitdown) da Microsoft.

## Dependencias

- Python 3.8+
- PyQt5
- markitdown[pdf]

## Instalacao e Uso

### Opcao 1 — Script rapido (dev)

```bash
./run.sh
```

Cria um venv, instala as dependencias e abre a interface.

### Opcao 2 — Instalacao no sistema (Linux)

```bash
./install.sh
```

Instala em `~/.local/share/pdf2md/`, cria um lancador no menu de aplicativos e um comando `pdf2md` no PATH.

Para desinstalar:

```bash
rm -rf ~/.local/share/pdf2md ~/.local/bin/pdf2md ~/.local/share/applications/pdf2md.desktop
```

## Funcionalidades

- Interface com tema escuro (Catppuccin Mocha)
- Drag & drop de arquivos PDF
- Selecao de diretorio de saida
- Conversao assincrona com barra de progresso
- Log de status em tempo real

---

**Disclaimer:** Este projeto foi gerado com assistencia de inteligencia artificial (opencode).
