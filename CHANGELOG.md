# Changelog

What changed in md-chunk-lite, newest first.

## 1.2.0 - 2026-12-15

- **A real token budget.** New `max_tokens` (`--max-tokens`) is enforced. In our benchmark, with the default 2000-character setting, 24.5% of chunks went over 512 tokens (the biggest had 872). With `max_tokens=512` none do, and no code block or table is broken. Tables that are too big are split by rows with the header row repeated. Code that is too big is split at line ends with the fence reopened and its language kept. Each chunk gets a `tokens` count.
- **No more tiny chunks.** New `min_tokens` (`--min-tokens`) merges small pieces into a neighbour under the same parent heading, while the result still fits `max_tokens`. 21.6% of chunks used to be under 64 tokens; now none are. With `max_tokens` set it is on by default (100 tokens, or a quarter of the budget). Merged chunks keep the first heading path and list the other anchors in `merged_anchors`.
- Token counting: tiktoken if you install the `tokens` extra (`pip install "md-chunk-lite[tokens]"`), otherwise a built-in estimate with no dependencies. Plain calls with no token options give exactly the same chunks as before.
- **Much smaller install.** The `mcp` package is now an optional extra: `pip install "md-chunk-lite[mcp]"`. The basic install no longer pulls in about 30 MB of MCP code. The MCP server works the same when the extra is installed. Without it, `md-chunk-lite-mcp` prints what to install and stops.
- MCP app setups now start the server with `uvx --from "md-chunk-lite[mcp]" md-chunk-lite-mcp`. The old short command `uvx md-chunk-lite mcp` prints the install hint instead of starting.

## 1.1.3 - 2026-12-02

- Links now point to tidybytetools.com. The package is also listed in the MCP Registry as `com.tidybytetools/md-chunk-lite`, under our own domain. No code changes.

## 1.1.2 - 2026-12-02

- MCP Registry listing: plainer description, an icon, and links to the hosted paid version ([Apify](https://apify.com/tidybytetools/markdown-rag-chunker?ref=mcp-registry), [API.market](https://api.market/store/tidy-byte-tools/tidy-byte-tools-api)). No code changes.

## 1.1.1 - 2026-11-09

- Point Homepage, Documentation, and the MCP Registry websiteUrl at the official product page on [tidybytetools.github.io](https://tidybytetools.github.io/tools/markdown-chunker/).
- README: add a clear Links section (Website, Apify cloud version where it exists, Pro on Gumroad) and a short FAQ.

## 1.1.0 - 2026-11-09

- Fix: if the JSONL file was saved under a hidden folder like `.github/`, the artifact upload could miss it. The upload now includes hidden folders.
- New: a GitHub Action (`action.yml`). Add `uses: tidybytetools/md-chunk-lite@v1` to a workflow to chunk your Markdown docs on every push.
- The action saves all chunks to one JSONL file, can upload it as an artifact, and writes a report to the run page.
- It warns on the exact line when a section is too big for one chunk. Set `fail-on-split: "true"` to fail instead.
- The command-line tool and MCP server did not change.

## 1.0.0 - 2026-11-04

- First release.
- Splits Markdown into chunks by heading. Each chunk keeps its heading path, anchor and start and end line numbers.
- Big sections are split at blank lines. Tables repeat their header row and code blocks get their fence again when they must be split.
- Options: `--max-chars`, `--overlap-chars`, `--prefix-path`, `--outline` and `--json`.
- Free MCP server with four tools: `chunk_markdown`, `outline_markdown`, `get_section` and `save_chunks_jsonl`. Start it with `uvx md-chunk-lite mcp`.
- Needs Python 3.10 or newer.
