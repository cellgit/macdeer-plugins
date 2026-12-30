# MacDeer plugins

Plugins for Claude Code, Codex, and Antigravity. Free, no sign-up.

| Plugin | What it does |
| --- | --- |
| `markdown-to-pdf` | Turns Markdown into PDFs, with 97 templates |

`markdown-to-pdf` is installed on your own computer. The Document and Minimal templates run there; other templates are typeset on our server in the US (or in China if that one is down), then deleted. It needs Node.js 20 or later. See the [guide](https://pdf.macdeer.com/ai).

## Install

Install only what you need. The examples use `markdown-to-pdf`; swap in any name from the table.

Claude Code:

```bash
claude plugin marketplace add cellgit/macdeer-plugins
claude plugin install markdown-to-pdf@macdeer
```

Codex:

```bash
codex plugin marketplace add cellgit/macdeer-plugins
codex plugin add markdown-to-pdf@macdeer
```

Antigravity:

```bash
agy plugin install https://github.com/cellgit/macdeer-plugins/tree/main/plugins/markdown-to-pdf
```

### Install everything

Antigravity can install every plugin at once:

```bash
agy plugin install https://github.com/cellgit/macdeer-plugins
```

In Claude Code and Codex, install them one at a time.

## Development

`python3 build.py` generates the manifests; edit names, descriptions, and versions there. Edit `skills/` and `assets/` directly. `server/server.mjs` is built from the website's code, so don't edit it here. Then validate:

```bash
claude plugin validate --strict . && for p in plugins/*; do claude plugin validate --strict $p; agy plugin validate $p; done
```

Antigravity warns about files it ignores. That's expected: each folder holds manifests for several tools.
