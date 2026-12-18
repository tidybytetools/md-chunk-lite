# md-chunk-lite
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-tidybytetools-md-chunk-lite-6b65db73/badge.svg)](https://www.tensorblock.co/mcp/servers/github-tidybytetools-md-chunk-lite-6b65db73)


🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**無料・APIキー不要・自分のパソコンで動くので、ファイルは外に送られません。**

Markdownを見出しごとにRAG(AI検索)向けのチャンクへ分割し、JSONLで書き出すツールです。各チャンクに見出しの階層(heading_path)が付きます。

インストールせずクラウドで使いたい場合は、従量課金版が Apify にあります: [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_ja)

## インストール

```
pip install md-chunk-lite
```

```
pipx install md-chunk-lite
```

## 使い方

```
md-chunk-lite guide.md                     # -> guide.chunks.jsonl
md-chunk-lite docs/*.md -o all.jsonl
md-chunk-lite guide.md --max-chars 800
md-chunk-lite guide.md --outline
cat guide.md | md-chunk-lite -
```

PDF・Word・Webページからのチャンク化(PDFはページ番号付き)やフォルダ一括処理は有料版doc2mdへ: **[Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme_ja&utm_campaign=md-chunk-lite)**

Python 3.10 以上 / Windows・Mac・Linux / MITライセンス

## リンク

- [Webサイト](https://tidybytetools.com/ja/)
- [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_ja)
- [PyPI](https://pypi.org/project/md-chunk-lite/)
- 詳しい説明・オプション・制限事項は英語の README をご覧ください: [README.md](README.md)

> この翻訳は英語版の要約です。内容が違う場合は英語版が正しいです。
