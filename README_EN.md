# ppt-to-markdown

[简体中文](README.md) | **English**

An [Agent Skills](https://agentskills.io)-compatible skill that converts PowerPoint files (`.pptx` / `.ppt`) into clean Markdown, so any AI agent can read, summarize, translate, or analyze slide decks as text.

Works with **Claude Code, OpenClaw, WorkBuddy, Cursor**, and any other agent that supports the `SKILL.md` convention — or any agent that can simply run a Python script.

## What it does

- Converts slides to Markdown: titles, bullet lists, tables, speaker notes
- Adds `<!-- Slide number: N -->` markers so the agent can cite slides
- Strips image tags / base64 data by default (token-efficient, text-only output)
- Cleans up excess blank lines
- Legacy `.ppt` support via LibreOffice (auto-converts to `.pptx` first)

## Repository structure

```
ppt-to-markdown/
├── SKILL.md            # Agent instructions (metadata + workflow)
├── requirements.txt    # Python dependencies
└── scripts/
    └── ppt_to_md.py    # The converter (also usable standalone)
```

## Installation

### As an agent skill

Copy this folder into your agent's skills directory:

| Agent | Skills directory |
|---|---|
| Claude Code | `~/.claude/skills/` (user) or `.claude/skills/` (project) |
| WorkBuddy | `~/.workbuddy/skills/` (user) or `.workbuddy/skills/` (project) |
| OpenClaw | your workspace skills directory |

Then install the Python dependency into the interpreter your agent uses:

```bash
pip install -r ppt-to-markdown/requirements.txt
```

### Standalone (no agent)

```bash
pip install "markitdown[pptx]"
python scripts/ppt_to_md.py slides.pptx -o slides.md
```

## Usage

```bash
# Convert to a .md file
python3 scripts/ppt_to_md.py "/path/to/slides.pptx" -o "/path/to/slides.md"

# Print to stdout
python3 scripts/ppt_to_md.py "/path/to/slides.pptx"

# Keep image tags in the output
python3 scripts/ppt_to_md.py slides.pptx --keep-images
```

**Legacy `.ppt` files** require LibreOffice (`soffice`) on `PATH`; the script converts them to `.pptx` in a temp directory first.

**Exit codes:** `0` success · `2` bad input file · `3` missing `markitdown`

## Limitations

- Text extraction only: charts become their text/table content; purely visual slides (screenshots, diagrams) yield little or no text.
- Speaker notes are included under a `### Notes:` heading when present.

## License

MIT
