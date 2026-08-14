#!/usr/bin/env python3
"""Convert .pptx / .ppt to Markdown using MarkItDown.

Usage:
    python ppt_to_md.py <input.pptx> [-o output.md] [--keep-images]

Behavior:
    - Converts slides to Markdown text (titles, bullets, tables, speaker notes).
    - Strips image tags by default (use --keep-images to keep them).
    - Cleans up 3+ consecutive blank lines.
    - Legacy .ppt files are first converted to .pptx via LibreOffice (soffice)
      if available on PATH.
    - Prints the Markdown to stdout when -o is omitted.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile


def strip_images(text: str) -> str:
    """Remove markdown image tags and base64 data URIs."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r'<img[^>]*>', "", text)
    return text


def clean_empty_lines(text: str) -> str:
    """Collapse 3+ consecutive newlines into 2."""
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def convert_ppt_to_pptx(ppt_path: str) -> str:
    """Convert legacy .ppt to .pptx using LibreOffice. Returns pptx path."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise RuntimeError(
            "Legacy .ppt files require LibreOffice (soffice) for conversion, "
            "but it was not found on PATH. Convert the file to .pptx manually "
            "and retry."
        )
    out_dir = tempfile.mkdtemp(prefix="ppt2md_")
    subprocess.run(
        [soffice, "--headless", "--convert-to", "pptx", "--outdir", out_dir, ppt_path],
        check=True,
        capture_output=True,
        timeout=300,
    )
    base = os.path.splitext(os.path.basename(ppt_path))[0] + ".pptx"
    pptx_path = os.path.join(out_dir, base)
    if not os.path.exists(pptx_path):
        raise RuntimeError(f"LibreOffice conversion produced no output: {pptx_path}")
    return pptx_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert PPT/PPTX to Markdown")
    parser.add_argument("input", help="Path to .pptx or .ppt file")
    parser.add_argument("-o", "--output", help="Output .md path (default: stdout)")
    parser.add_argument(
        "--keep-images",
        action="store_true",
        help="Keep image tags in the Markdown (default: strip them)",
    )
    args = parser.parse_args()

    src = os.path.abspath(args.input)
    ext = os.path.splitext(src)[1].lower()
    if ext not in (".pptx", ".ppt"):
        print(f"Unsupported file type: {ext} (expected .pptx or .ppt)", file=sys.stderr)
        return 2
    if not os.path.exists(src):
        print(f"File not found: {src}", file=sys.stderr)
        return 2

    try:
        from markitdown import MarkItDown
    except ImportError:
        print(
            "markitdown is not installed. Install it with:\n"
            '  pip install "markitdown[pptx]"',
            file=sys.stderr,
        )
        return 3

    work_path = src
    if ext == ".ppt":
        work_path = convert_ppt_to_pptx(src)

    md_converter = MarkItDown()
    result = md_converter.convert(work_path)
    text = result.text_content or ""

    if not args.keep_images:
        text = strip_images(text)
    text = clean_empty_lines(text)

    if args.output:
        out = os.path.abspath(args.output)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"OK: {src} -> {out} ({len(text)} chars)", file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
