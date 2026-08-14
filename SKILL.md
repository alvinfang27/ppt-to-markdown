---
name: ppt-to-markdown
description: Convert PowerPoint files (.pptx/.ppt) into clean Markdown text so an agent can read, summarize, or analyze slide content. This skill should be used when a user uploads or references a ppt/pptx file and asks to read it, extract its text, summarize slides, translate it, or otherwise work with its content as text. Images are stripped by default to keep the output text-only and token-efficient.
agent_created: true
license: MIT
---

# PPT to Markdown

## Overview

Convert PowerPoint files (.pptx/.ppt) to Markdown using the bundled `scripts/ppt_to_md.py` (built on [MarkItDown](https://github.com/microsoft/markitdown)). The output preserves slide titles, bullet lists, tables, and speaker notes as plain Markdown, with image tags stripped and excess blank lines cleaned — ready for agent consumption.

This skill is environment-agnostic: it works with any agent that can run a Python script (Claude Code, OpenClaw, WorkBuddy, Cursor, etc.). All paths below are relative to this skill's directory — resolve them to absolute paths before running.

## Quick Start

```bash
# Convert and write to a .md file (recommended for most decks)
python3 <skill_dir>/scripts/ppt_to_md.py "/path/to/slides.pptx" -o "/path/to/slides.md"

# Print Markdown to stdout (useful for small decks)
python3 <skill_dir>/scripts/ppt_to_md.py "/path/to/slides.pptx"
```

Use whatever Python 3.9+ interpreter is appropriate for the current environment (a project venv, a managed runtime, or `python3` on PATH). Never install packages globally if the environment provides an isolated venv — follow the host environment's own isolation rules.

## Workflow

1. **Check file extension.** `.pptx` converts directly. Legacy `.ppt` requires LibreOffice (`soffice`) on PATH — the script converts it to `.pptx` in a temp dir first; if `soffice` is unavailable, ask the user to save the file as `.pptx` and retry.
2. **Ensure dependencies.** If the script exits with "markitdown is not installed" (exit code 3), install it into the current environment's interpreter:
   ```bash
   pip install "markitdown[pptx]"
   # or: pip install -r <skill_dir>/requirements.txt
   ```
3. **Run the script.** Prefer `-o <output.md>` for decks of any real size; read the resulting `.md` file with the agent's file-reading tool. Use stdout only for quick peeks at small decks.
4. **Read and use the Markdown.** The Markdown is the intermediate artifact for summarizing, translating, extracting action items, etc. Present or reference the `.md` file if the user wants the conversion itself as a deliverable.

Options:

- `--keep-images` — keep image tags/base64 data in the output. Only use when the user explicitly needs image references; default stripping keeps output compact.

## Notes

- Conversion extracts **text only** — charts render as their text/table content; purely visual slides (screenshots, diagrams) yield little or no text. Warn the user if the output is much shorter than expected.
- Very large decks (100+ slides) produce long Markdown; process section by section instead of loading the whole file into context.
- Output includes `<!-- Slide number: N -->` markers so the agent can cite specific slides.
- Exit codes: `0` success, `2` bad input file, `3` missing markitdown.
