# md-chunk-lite
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-tidybytetools-md-chunk-lite-6b65db73/badge.svg)](https://www.tensorblock.co/mcp/servers/github-tidybytetools-md-chunk-lite-6b65db73)


🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Gratis. Sin clave de API. Funciona en tu propia computadora, así que tus archivos no salen de ella.**

Una herramienta que divide Markdown por títulos en fragmentos listos para RAG (búsqueda con IA) y los guarda en JSONL. Cada fragmento lleva su ruta de títulos (heading_path).

¿La quieres en la nube sin instalar nada? La versión de pago por uso está en Apify: [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_es)

## Instalar

```
pip install md-chunk-lite
```

```
pipx install md-chunk-lite
```

## Cómo usarla

```
md-chunk-lite guide.md                     # -> guide.chunks.jsonl
md-chunk-lite docs/*.md -o all.jsonl
md-chunk-lite guide.md --max-chars 800
md-chunk-lite guide.md --outline
cat guide.md | md-chunk-lite -
```

¿Necesitas fragmentar PDF, Word o páginas web (con número de página en PDF) o carpetas enteras? Usa la versión de pago doc2md: **[Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme_es&utm_campaign=md-chunk-lite)**

Python 3.10 o más nuevo / Windows, Mac y Linux / licencia MIT

## Enlaces

- [Sitio web](https://tidybytetools.com/es/)
- [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_es)
- [PyPI](https://pypi.org/project/md-chunk-lite/)
- Las instrucciones completas, opciones y límites están en el README en inglés: [README.md](README.md)

> Esta traducción es un resumen del README en inglés. Si algo no coincide, vale la versión en inglés.
