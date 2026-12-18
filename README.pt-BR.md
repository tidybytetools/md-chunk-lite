# md-chunk-lite
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-tidybytetools-md-chunk-lite-6b65db73/badge.svg)](https://www.tensorblock.co/mcp/servers/github-tidybytetools-md-chunk-lite-6b65db73)


🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Grátis. Sem chave de API. Roda no seu próprio computador, então seus arquivos ficam com você.**

Uma ferramenta que divide Markdown por títulos em chunks prontos para RAG (busca com IA) e salva em JSONL. Cada chunk leva o caminho de títulos (heading_path).

Quer usar na nuvem sem instalar? A versão paga por uso está no Apify: [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_pt-br)

## Instalar

```
pip install md-chunk-lite
```

```
pipx install md-chunk-lite
```

## Como usar

```
md-chunk-lite guide.md                     # -> guide.chunks.jsonl
md-chunk-lite docs/*.md -o all.jsonl
md-chunk-lite guide.md --max-chars 800
md-chunk-lite guide.md --outline
cat guide.md | md-chunk-lite -
```

Precisa de chunks de PDF, Word ou páginas web (com número de página no PDF) ou pastas inteiras? Use a versão paga doc2md: **[Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme_pt-br&utm_campaign=md-chunk-lite)**

Python 3.10 ou mais novo / Windows, Mac e Linux / licença MIT

## Links

- [Site](https://tidybytetools.com/pt/)
- [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_pt-br)
- [PyPI](https://pypi.org/project/md-chunk-lite/)
- As instruções completas, opções e limites estão no README em inglês: [README.md](README.md)

> Esta tradução é um resumo do README em inglês. Se algo não bater, vale a versão em inglês.
