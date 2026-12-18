#!/usr/bin/env python3
"""Check a .docx resume the way an applicant tracking system (ATS) would see it.

What it checks:
  1. Text order: prints the plain text in reading order, so you can confirm
     nothing is out of place or missing.
  2. ATS red flags: tables, text boxes, images, and text hidden in the Word
     header or footer.
  3. Page count: converts to PDF with LibreOffice (if installed) and counts pages.

Usage:
    python3 scripts/check_resume.py path/to/First_Last_Resume.docx [--max-pages 1]

Needs: pip install python-docx
Optional (page count): LibreOffice (`soffice`) on your PATH.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import docx
except ImportError:
    sys.exit("Missing dependency: run `pip install python-docx` first.")


def red_flags(document):
    flags = []
    body = document.element.body
    if document.tables:
        flags.append(f"{len(document.tables)} table(s): many ATS parsers scramble tables.")
    if body.xpath(".//*[local-name()='txbxContent']"):
        flags.append("Text box found: ATS parsers often skip text inside text boxes.")
    if body.xpath(".//*[local-name()='drawing']") or body.xpath(".//*[local-name()='pict']"):
        flags.append("Image or drawing found: ATS can't read images.")
    for i, section in enumerate(document.sections, start=1):
        for part, name in ((section.header, "header"), (section.footer, "footer")):
            text = " ".join(p.text for p in part.paragraphs).strip()
            if text:
                flags.append(f"Section {i} {name} has text ({text[:40]!r}): put contact info in the body.")
    return flags


def page_count(path):
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    with tempfile.TemporaryDirectory() as out:
        subprocess.run(
            [soffice, "--headless", "--convert-to", "pdf", "--outdir", out, str(path)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False, timeout=180,
        )
        pdf = Path(out) / (path.stem + ".pdf")
        if not pdf.exists():
            return None
        data = pdf.read_bytes()
        return len(re.findall(rb"/Type\s*/Page[^s]", data))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("resume", type=Path)
    parser.add_argument("--max-pages", type=int, default=1)
    args = parser.parse_args()

    if not args.resume.exists():
        sys.exit(f"File not found: {args.resume}")

    document = docx.Document(str(args.resume))

    print("=" * 70)
    print("TEXT IN READING ORDER (what an ATS sees)")
    print("=" * 70)
    for p in document.paragraphs:
        if p.text.strip():
            print(p.text)

    print()
    print("=" * 70)
    print("CHECKS")
    print("=" * 70)
    problems = 0
    flags = red_flags(document)
    for flag in flags:
        print(f"WARN  {flag}")
    problems += len(flags)

    pages = page_count(args.resume)
    if pages is None:
        print("SKIP  Page count: LibreOffice not found (install it to check length).")
    elif pages > args.max_pages:
        print(f"FAIL  {pages} pages (limit {args.max_pages}).")
        problems += 1
    else:
        print(f"OK    {pages} page(s) (limit {args.max_pages}).")

    if not flags:
        print("OK    No tables, text boxes, images, or header/footer text.")

    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
