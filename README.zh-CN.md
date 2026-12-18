# md-chunk-lite
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-tidybytetools-md-chunk-lite-6b65db73/badge.svg)](https://www.tensorblock.co/mcp/servers/github-tidybytetools-md-chunk-lite-6b65db73)


🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**免费，无需 API 密钥，在你自己的电脑上运行，文件不会上传到任何地方。**

按标题把 Markdown 切分成适合 RAG（AI 检索）的分块，并输出为 JSONL。每个分块都带有标题层级（heading_path）。

不想安装、想在云端使用？按用量付费的版本在 Apify 上: [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_zh-cn)

## 安装

```
pip install md-chunk-lite
```

```
pipx install md-chunk-lite
```

## 用法

```
md-chunk-lite guide.md                     # -> guide.chunks.jsonl
md-chunk-lite docs/*.md -o all.jsonl
md-chunk-lite guide.md --max-chars 800
md-chunk-lite guide.md --outline
cat guide.md | md-chunk-lite -
```

需要把 PDF、Word 或网页切成分块（PDF 带页码），或批量处理整个文件夹？请用付费版 doc2md: **[Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme_zh-cn&utm_campaign=md-chunk-lite)**

Python 3.10 及以上 / Windows、Mac、Linux / MIT 许可证

## 链接

- [网站](https://tidybytetools.com/zh/)
- [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_zh-cn)
- [PyPI](https://pypi.org/project/md-chunk-lite/)
- 完整说明、选项和限制请看英文 README: [README.md](README.md)

> 本翻译是英文版的摘要。如有不一致，以英文版为准。
