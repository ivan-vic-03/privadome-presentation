#!/usr/bin/env python3
"""Check that exported PDFs are not blank.

A rendering race in headless Chromium can produce PDFs whose pages are empty.
Such a file still has pages but no embedded font, so this check requires at
least one page and one embedded font program (/FontFile, /FontFile2 or
/FontFile3), looking inside compressed object streams too.

Usage: check_pdf.py FILE.pdf [FILE.pdf ...]   (exit status 1 if any looks blank)
"""
from __future__ import annotations

import re
import sys
import zlib
from pathlib import Path


def probe(path: Path) -> tuple[int, int]:
    raw = path.read_bytes()
    chunks = [raw]
    for m in re.finditer(rb"stream\r?\n", raw):
        end = raw.find(b"endstream", m.end())
        if end < 0:
            continue
        try:
            chunks.append(zlib.decompress(raw[m.end():end].rstrip(b"\r\n")))
        except zlib.error:
            pass
    data = b"\n".join(chunks)
    pages = len(re.findall(rb"/Type\s*/Page\b", data))
    fonts = len(re.findall(rb"/FontFile[23]?\b", data))
    return pages, fonts


def main(paths: list[str]) -> int:
    bad = 0
    for name in paths:
        path = Path(name)
        if not path.is_file() or not path.read_bytes().startswith(b"%PDF-"):
            print(f"FAIL {name}: missing or not a PDF")
            bad += 1
            continue
        pages, fonts = probe(path)
        ok = pages > 0 and fonts > 0
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {pages} pages, {fonts} embedded fonts, {path.stat().st_size} bytes")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
