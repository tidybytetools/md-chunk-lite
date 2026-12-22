<p>
  <a href="https://github.com/tidybytetools">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tidybytetools/md-chunk-lite/main/assets/tidybytetools-lockup-dark.png">
      <img alt="Tidy Byte Tools" src="https://raw.githubusercontent.com/tidybytetools/md-chunk-lite/main/assets/tidybytetools-lockup-light.png" height="44">
    </picture>
  </a>
</p>

# md-chunk-lite

<!-- tbt-top-cta -->
[![Run it hosted, no install](https://img.shields.io/badge/Run%20it%20hosted-no%20install-0b7285?style=for-the-badge)](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme_top_button)

**One-line install:** `pipx install md-chunk-lite` (or `pip install md-chunk-lite`). Hosted runs are pay per use on Apify. Apify's free plan includes monthly credit, enough to try it.

**Install in Claude Code:** `claude mcp add md-chunk-lite -- uvx --from "md-chunk-lite[mcp]" md-chunk-lite-mcp`  
**Use it when you ask:** "Split this Markdown file into chunks by heading."

[![Tests](https://github.com/tidybytetools/md-chunk-lite/actions/workflows/tests.yml/badge.svg)](https://github.com/tidybytetools/md-chunk-lite/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/tidybytetools/md-chunk-lite/blob/main/LICENSE)
[![Version](https://img.shields.io/github/v/release/tidybytetools/md-chunk-lite?label=version)](https://github.com/tidybytetools/md-chunk-lite/releases)
[![Apify](https://apify.com/actor-badge?actor=tidybytetools/markdown-rag-chunker)](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme)
[![PyPI](https://img.shields.io/pypi/v/md-chunk-lite)](https://pypi.org/project/md-chunk-lite/)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/tidybytetools/md-chunk-lite/badge)](https://scorecard.dev/viewer/?uri=github.com/tidybytetools/md-chunk-lite)
[![Glama](https://glama.ai/mcp/servers/tidybytetools/md-chunk-lite/badges/score.svg)](https://glama.ai/mcp/servers/tidybytetools/md-chunk-lite)

🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Free tool that splits Markdown into chunks by heading. Every chunk knows its heading path and the line numbers it came from.

Need it in the cloud with no install? The pay-per-use version is on [Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme).

## Is this the right tool?

**Use it when** you want to split Markdown by heading, keep each chunk's heading path and line numbers, and run it as a command, in GitHub Actions or as an MCP tool.

**Skip it when:**
- You need chunks cut by meaning (embeddings). Look at [Chonkie](https://github.com/chonkie-inc/chonkie) or [semchunk](https://github.com/isaacus-dev/semchunk).
- You already use LangChain or LlamaIndex and want a splitter object inside your code. LangChain's `MarkdownHeaderTextSplitter` fits that.
- Your files are PDF, Word or HTML. This tool reads Markdown and text only.

**Alternative to:** LangChain `MarkdownHeaderTextSplitter`, Chonkie and semchunk, for the heading-based case. It has no AI or tokenizer parts unless you ask for exact token counts.

## Example

Input:

````markdown
# Garden Guide

Welcome! This guide helps you start a small garden.

## Tools

You need a shovel, a rake and gloves.

## Planting

Plant tomatoes after the last frost. Give them sun.

```python
def water(plant):
    return plant + " is wet"
```
````

Output from an actual run (3 chunks, with heading path, line numbers, and text):

```
{"heading_path": ["Garden Guide"], "start_line": 1, "end_line": 3, "text": "# Garden Guide\n\nWelcome! This guide helps you start a small garden."}
{"heading_path": ["Garden Guide", "Tools"], "start_line": 5, "end_line": 7, "text": "## Tools\n\nYou need a shovel, a rake and gloves."}
{"heading_path": ["Garden Guide", "Planting"], "start_line": 9, "end_line": 16, "text": "## Planting\n\nPlant tomatoes after the last frost. Give them sun.\n\n```python\ndef water(plant):\n    return plant + \" is wet\"\n```"}
```

A code block or table is not cut in the middle when it fits.

Need PDF, Word or web page files turned into chunks (with page numbers for PDFs), or whole folders? The paid doc2md does that: **[doc2md on Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme&utm_campaign=md-chunk-lite)**

Good for AI search (RAG), embeddings, and docs bots. Plain code, not AI, so the same file always gives the same chunks. Runs on your own computer. MIT license. Python 3.10 or newer, on Windows, Mac and Linux.

Also searched as: ES: dividir Markdown en chunks para RAG / PT: dividir Markdown em chunks / DE: Markdown in Chunks teilen / FR: découper du Markdown / JA: Markdownチャンク分割、RAG

## Benchmark

- md-chunk-lite breaks 0 table pieces and 0 code pieces, and 0.0% of its chunks go over 512 tokens. LangChain breaks 20 table pieces and 10 code pieces.

![Benchmark chart](https://tidybytetools.com/benchmarks/charts/chunk-quality.png)

All numbers, charts, losses and how to rerun it: [tidybytetools.com/benchmarks](https://tidybytetools.com/benchmarks/). Benchmark run: 2026-12-21 17:01 UTC.

## Links

- **[Website](https://tidybytetools.com/tools/markdown-chunker/?utm_source=github&utm_medium=readme&utm_campaign=md-chunk-lite)** — product page with prices and options
- **[Apify (no-install cloud version)](https://apify.com/tidybytetools/markdown-rag-chunker?ref=readme)** — pay only for what you use
- **[Pro version on Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme&utm_campaign=md-chunk-lite)** — PDF/Word/HTML to chunks (doc2md Pro)

<!-- mcp-name: io.github.tidybytetools/md-chunk-lite -->
<!-- mcp-name: com.tidybytetools/md-chunk-lite -->

## Install

```
pip install md-chunk-lite
```

The basic install is small. The MCP server for your AI app is optional and needs the `mcp` extra, which pulls in a bigger package:

```
pip install "md-chunk-lite[mcp]"
```

Or use pipx, which keeps it in its own space:

```
pipx install md-chunk-lite
```

Want the newest code from GitHub instead?

```
pip install git+https://github.com/tidybytetools/md-chunk-lite
```

## Use it

```
md-chunk-lite guide.md                     # writes guide.chunks.jsonl
md-chunk-lite docs/*.md -o all.jsonl       # many files into one file
md-chunk-lite guide.md -o -                # print the chunks on screen
md-chunk-lite guide.md --max-chars 800     # smaller chunks
md-chunk-lite guide.md --outline           # just show the headings
cat guide.md | md-chunk-lite -             # read from stdin
```

Example run:

```
Saved: guide.chunks.jsonl  (7 chunks, biggest 151 chars)
```

Each line of the `.jsonl` file is one chunk:

```json
{
  "id": "guide.md#3",
  "source": "guide.md",
  "index": 3,
  "heading_path": ["Garden Guide", "Planting", "Tomatoes"],
  "heading_level": 3,
  "anchor": "tomatoes",
  "start_line": 16,
  "end_line": 24,
  "part": 1,
  "parts": 1,
  "chars": 151,
  "text": "### Tomatoes\n\nPlant tomatoes after the last frost. Give them sun.\n\n```python\n..."
}
```

- `heading_path`: all the headings above this chunk, from the top.
- `anchor`: the `#link` GitHub makes for that heading, so you can link straight to it.
- `start_line` and `end_line`: where the chunk is in the file (the first line is 1).
- `part` and `parts`: a big section is split into parts. `part 2, parts 3` means the 2nd of 3.
- `chars`: how long `text` is.

`--outline` prints the headings:

```
Garden Guide  [line 8, #garden-guide, 14 chars]
  Tools  [line 10, #tools, 47 chars]
  Planting  [line 14, #planting, 11 chars]
    Tomatoes  [line 16, #tomatoes, 151 chars]
```

When you run it in a terminal it ends with one short line about the paid doc2md. `--quiet` turns it off, and it never shows when output is piped or redirected.

## How it splits

1. Each heading starts a new section. A chunk never mixes two sections, so every chunk has one clear heading path.
2. A small section becomes one chunk. Its text is copied straight from your file, so the line numbers match.
3. A big section is split at blank lines. Lists, tables and code blocks stay whole when they fit.
4. A table that is too big is split by rows, and each part gets the header row again.
5. A code block that is too big is split by lines, and each part gets its own ``` fence again, with the same language.
6. A very long line is cut at the end of a sentence, then at a space if it has to be.
7. A heading with no text of its own (just more headings under it) does not get its own chunk, but it still shows in the `heading_path` of the chunks under it.

It knows `#` headings and underlined headings (`===` and `---`). It skips headings inside code blocks and YAML front matter (the `---` block at the very top).

Options:

- `--max-chars N`: biggest chunk, in characters (default 1500, smallest 200). About 4 characters make 1 token in English.
- `--overlap-chars N`: when a section is split, start each part with up to N characters from the end of the part before it (default 0). It is never added inside a code block or table, and never between two different sections.
- `--max-tokens N`: biggest chunk, in tokens. This one is enforced. A table that is too big is split by rows and the header row is repeated in every piece. Code that is too big is split at line ends and the fence is reopened with its language. Chunks also get a `tokens` count. When you use it, `--max-chars` only matters if you set it too.
- `--min-tokens N`: merge pieces smaller than this into a neighbour under the same parent heading, as long as the result still fits `--max-tokens`. The default with `--max-tokens` is 100 (or a quarter of it, if that is smaller). Merged chunks keep the first heading path and list the other headings in `merged_anchors`.
- `--tokenizer`: how tokens are counted. `auto` (default) uses tiktoken if it is installed and a built-in estimate if not. `estimate`, `cl100k_base` and `o200k_base` are also allowed. For exact counts install it with `pip install "md-chunk-lite[tokens]"`. The estimate has no dependencies and errs a little on the high side, so the budget is not overshot.
- `--prefix-path`: start each chunk's text with its heading path, like `Garden Guide > Planting > Tomatoes`. This often helps search. It counts toward `--max-chars`.
- `--json`: print one JSON object for scripts and AI agents instead of saving a file.

## Known limits

- **Sizes are in characters unless you ask for tokens.** `--max-tokens` is enforced, with an estimate by default; install the `tokens` extra for exact tiktoken counts.
- **Markdown and plain text only.** PDF, Word and HTML are not read. The paid doc2md turns those into chunks (with page numbers for PDFs).
- **No folders.** Give it files (your shell can expand `docs/*.md`). The paid doc2md walks whole folders.
- **Not a full Markdown parser.** A heading inside an HTML block, or an underlined heading that spans more than one line, may be handled wrong.
- **Overlap uses whole words** from the part before, so it can be a little shorter than you asked for.

## Lite vs paid

| | md-chunk-lite (free) | [doc2md](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme&utm_campaign=md-chunk-lite) (paid) |
|---|---|---|
| Reads | Markdown and text files | PDF, Word (.docx) and HTML |
| Chunks with the heading path | yes | yes |
| Line numbers and anchors | yes | no (page numbers for PDFs instead) |
| Rough token count on each chunk | no | yes |
| Whole folders, sub-folders too | no | yes |
| MCP server | yes | no |

## Other good free tools

Pick what fits you. If you already use LangChain, its `MarkdownHeaderTextSplitter` also splits by heading. [Chonkie](https://github.com/feyninc/chonkie) and [semchunk](https://github.com/isaacus-dev/semchunk) split any text by token count. md-chunk-lite is small, MIT, has no AI or tokenizer parts, gives you line numbers and anchors, and has an MCP server built in.

## Use it from Claude Desktop or Cursor (MCP)

There is a small free MCP server (it needs the `mcp` extra: `pip install "md-chunk-lite[mcp]"`, or just use the `uvx` command below). It needs [uv](https://docs.astral.sh/uv/).

Run it by hand to check it starts (it waits quietly for an app to talk to it):

```
uvx --from "md-chunk-lite[mcp]" md-chunk-lite-mcp
```

Claude Desktop (`claude_desktop_config.json`) or Cursor (`~/.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "md-chunk-lite": {
      "command": "uvx",
      "args": ["--from", "md-chunk-lite[mcp]", "md-chunk-lite-mcp"]
    }
  }
}
```

`uvx --from "md-chunk-lite[mcp]" md-chunk-lite-mcp` starts the same server.

Tools (each one takes a file `path` or Markdown `text`):

| Tool | What it does | Changes files? |
|---|---|---|
| `chunk_markdown` | Splits into chunks. Returns 100 at a time; use `start` for more. | No |
| `outline_markdown` | Lists the headings with line numbers and anchors. | No |
| `get_section` | Gets one section by heading or anchor. | No |
| `save_chunks_jsonl` | Saves the chunks to a `.jsonl` file. | Writes one `.jsonl` file (replaces it if it is there) |

None of them use the internet.

## Use it in GitHub Actions

Chunk your docs on every push, so your AI search or docs bot always gets fresh chunks. It also warns you when a section is too big for one chunk, right on the line in the pull request.

```yaml
name: Docs chunks
on: [push, pull_request]
permissions:
  contents: read
jobs:
  chunks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: tidybytetools/md-chunk-lite@v1
        with:
          files: docs/**/*.md
          max-chars: "1500"
          artifact-name: docs-chunks   # download the JSONL from the run page
```

Want a big section to fail the check instead of just warn? Add `fail-on-split: "true"`.

It runs the code in the same tag you pick, with only Python's standard library. No API key, no account, and nothing is sent outside GitHub. It works on Linux, Windows and Mac runners.

### Inputs

| Input | Default | What it does |
|---|---|---|
| `files` | `**/*.md` | Which files to read. Glob patterns, one per line or split by commas. |
| `exclude` | `node_modules/**`, `**/node_modules/**`, `vendor/**` | Patterns to skip. |
| `max-chars` | `1500` | Biggest chunk, in characters (200 or more). |
| `overlap-chars` | `0` | Characters from the part before to repeat at the start of the next part. |
| `prefix-path` | `false` | Start each chunk's text with its heading path. |
| `output` | `md-chunks.jsonl` | Where to save the chunks. |
| `fail-on-split` | `false` | Fail when a section is too big for one chunk. |
| `fail-if-no-files` | `true` | Fail when no files match. |
| `artifact-name` | (empty) | If set, upload the JSONL as an artifact with this name. Hidden folders like `.github/` are included. |
| `python-version` | (empty) | Python to set up. Empty uses the runner's Python (3.10 or newer). |

### Outputs

| Output | What it is |
|---|---|
| `files` | How many files were read. |
| `chunks` | How many chunks were made. |
| `biggest` | Size of the biggest chunk, in characters. |
| `split-sections` | How many sections were too big and got split. |
| `output` | Path of the JSONL file. |

The run page also gets a short report: chunks per file, and a list of every section that got split, with its line number.

## For AI agents

- **Use when:** you have a Markdown or text file (docs, notes, a README) and need chunks with heading paths and line numbers for search, embeddings or citing sources. Use `outline_markdown` and `get_section` to read just one part of a long file.
- **Don't use when:** the file is PDF, Word or HTML (convert it first), or you need token-exact sizes.
- **Input:** a file path or Markdown text, plus `max_chars` (default 1500), `max_tokens` (default off), `overlap_chars` (default 0) and `prefix_path` (default false).
- **Output:** chunks with `id`, `source`, `index`, `heading_path`, `heading_level`, `anchor`, `start_line`, `end_line`, `part`, `parts`, `chars`, `text`.
- CLI exit code is 0 on success and 1 on error (message on stderr, or `{"ok": false, "error": ...}` with `--json`). See also [`llms.txt`](https://github.com/tidybytetools/md-chunk-lite/blob/main/llms.txt).

## Python

```python
from md_chunk_lite import chunk_file, chunk_markdown, outline, get_section

chunks = chunk_file("guide.md", max_chars=1000)
chunks = chunk_file("guide.md", max_tokens=512)   # tokens are a hard limit; each chunk has "tokens"
for c in chunks:
    print(c["heading_path"], c["start_line"], c["end_line"])

install = get_section(open("README.md").read(), heading="Install")
```

The chunker file uses only Python's standard library. The MCP server is optional: add the extra with `pip install "md-chunk-lite[mcp]"`.

## Tests

```
pip install "mcp>=1.10,<2"
python3 -m unittest discover -s tests
```

The MCP tests are skipped if `mcp` is not installed.

## FAQ

**What does it do?**
It splits Markdown by heading into chunks, each with a heading path and line numbers. Good for RAG and embeddings.

**Do my files leave my computer?**
No. The tool runs on your computer.

**Can it read PDFs?**
Not this tool. Convert first with doc2md-lite, or use the paid doc2md which chunks PDFs and Word files.

**Does it work with AI apps?**
Yes. It includes a free MCP server. No API key.
## License

MIT. See `LICENSE`.
