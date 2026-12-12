#!/usr/bin/env python3
"""Check that bibliography keys, the source register and Markdown links agree.

Checks:
1. every key in background/references.bib is in docs/sources.md, and vice versa;
2. every backticked key in the "References" section of a background note is in the .bib;
3. every relative Markdown link in the repository points to an existing file.

Exit status 1 if any check fails.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"node_modules", "dist", ".git", ".slidev", "local"}
SKIP_FILES = {ROOT / "MEMORY.md"}  # local notes, not in git

BIB_KEY = re.compile(r"^@\w+\{([^,\s]+),", re.M)
REGISTER_KEY = re.compile(r"^\| `([^`]+)` \|", re.M)
REGISTER_INLINE_KEY = re.compile(r"^\| [^|]+ \| `([^`]+)`\.", re.M)
BACKTICK = re.compile(r"`([A-Za-z0-9][A-Za-z0-9_.-]*)`")
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")


def markdown_files() -> list[Path]:
    return [
        p for p in ROOT.rglob("*.md")
        if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts) and p not in SKIP_FILES
    ]


def main() -> int:
    errors: list[str] = []

    bib = set(BIB_KEY.findall((ROOT / "background/references.bib").read_text()))
    register_text = (ROOT / "docs/sources.md").read_text()
    register = set(REGISTER_KEY.findall(register_text)) | set(REGISTER_INLINE_KEY.findall(register_text))

    for key in sorted(bib - register):
        errors.append(f"references.bib key not in docs/sources.md: {key}")
    for key in sorted(register - bib):
        errors.append(f"docs/sources.md key not in references.bib: {key}")

    notes = (
        sorted((ROOT / "background").glob("[0-9][0-9]-*.md"))
        + sorted((ROOT / "background/bibliography").glob("[0-9][0-9]-*.md"))
        + sorted((ROOT / "background/topics").glob("[0-9][0-9]-*.md"))
    )
    for note in notes:
        text = note.read_text()
        _, _, refs = text.partition("## 5. References")
        if not refs:
            errors.append(f"{note.relative_to(ROOT)}: no '## 5. References' section")
            continue
        for key in BACKTICK.findall(refs):
            if key not in bib:
                errors.append(f"{note.relative_to(ROOT)}: unknown key `{key}`")

    for md in markdown_files():
        for target in MD_LINK.findall(md.read_text()):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).exists():
                errors.append(f"{md.relative_to(ROOT)}: broken link {target}")

    for line in errors:
        print("FAIL", line)
    print(f"{len(bib)} bib keys, {len(register)} register keys, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
