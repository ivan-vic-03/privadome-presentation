#!/usr/bin/env python3
"""Lint the Slidev deck against the talk rules.

Rules (Lafferty's guide; course instructions):
- every slide has a "# " title of at most 12 words;
- main content slides (not cover, end or backup) show at most 12 words of body text,
  text cards (TEXT_CARDS) included; labels of diagrams and charts, the pseudocode
  of slide 8, the <Cite> source line and the notes are not counted;
- every slide has presenter notes: a final HTML comment made of "- " keyword lines,
  each at most 10 words, without full stops (no sentences to read aloud);
- no fixed SVG marker id in components: slides stay in the page when hidden, so a shared id
  resolves to a hidden slide and the arrowheads vanish in the live talk (PDFs do not show it).
Warnings, not failures: more than one content slide (cover and closing slide excluded) per
minute of the planned duration; placeholders "[TO FILL]".

Exit status 1 if any rule fails.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DECK = ROOT / "slides" / "slides.md"
MAX_TITLE = 12
MAX_BODY = 12
MAX_NOTE_WORDS = 10
TEXT_CARDS = ("WhyPaper", "ProblemScope")  # components that show text, not a diagram

YAML_LINE = re.compile(r"^[A-Za-z_][\w-]*:(\s|$)|^\s+\S|^\s*$")
WORD = re.compile(r"[A-Za-z0-9À-ÿ%°φθ×]+(?:[-'’.][A-Za-z0-9]+)*")


def is_frontmatter(segment: str) -> bool:
    lines = [ln for ln in segment.strip("\n").splitlines()]
    return bool(lines) and any(ln.strip() for ln in lines) and all(YAML_LINE.match(ln) for ln in lines)


def split_slides(text: str) -> list[tuple[str, str]]:
    """Return (frontmatter, body) pairs for the slides of one Markdown file."""
    slides: list[tuple[str, str]] = []
    pending_fm = ""
    for seg in re.split(r"^---\s*$", text, flags=re.M):
        if is_frontmatter(seg):
            pending_fm = seg
            continue
        if not seg.strip():
            continue
        slides.append((pending_fm, seg))
        pending_fm = ""
    return slides


def deck_files() -> tuple[str, list[Path]]:
    text = DECK.read_text()
    head = re.split(r"^---\s*$", text, flags=re.M)[1]
    return head, [DECK.parent / m for m in re.findall(r"^src:\s*(\S+)", text, flags=re.M)]


def body_words(body: str) -> list[str]:
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    body = re.sub(r"<Cite>.*?</Cite>", " ", body, flags=re.S)
    body = re.sub(r"<[A-Z]\w*\b[^>]*?/>", " ", body, flags=re.S)  # self-closing components
    body = re.sub(r"<[^>]+>", " ", body)  # remaining HTML tags, keep their text
    body = re.sub(r"^#.*$", " ", body, flags=re.M)  # title
    body = re.sub(r"[*_`|]", " ", body)
    return WORD.findall(body)


def card_words(body: str) -> list[str]:
    """Words shown by the text-card components used on a slide."""
    words: list[str] = []
    for name in TEXT_CARDS:
        if re.search(rf"<{name}\b", body):
            source = (DECK.parent / "components" / f"{name}.vue").read_text()
            for text in re.findall(r"<text\b[^>]*>(.*?)</text>", source, flags=re.S):
                words += WORD.findall(re.sub(r"<[^>]+>", " ", text))
    return words


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    head, files = deck_files()
    duration = re.search(r"^duration:\s*(\d+)min", head, flags=re.M)

    rows = []
    content_count = 0
    main_count = 0
    number = 0
    for path in files:
        for fm, body in split_slides(path.read_text()):
            number += 1
            where = f"slide {number} ({path.relative_to(ROOT)})"
            backup = re.search(r"^backup:\s*true", fm, flags=re.M) is not None
            end = re.search(r"^end:\s*true", fm, flags=re.M) is not None
            cover = (not end) and (re.search(r"^layout:\s*cover", fm, flags=re.M) is not None)

            title = re.search(r"^# (.+)$", body, flags=re.M)
            if not title:
                errors.append(f"{where}: no '# ' title")
                title_words = 0
            else:
                title_text = re.sub(r"<[^>]+>", " ", title.group(1))
                title_words = len(WORD.findall(title_text))
                if title_words > MAX_TITLE:
                    errors.append(f"{where}: title has {title_words} words (max {MAX_TITLE})")

            words = body_words(body) + card_words(body)
            if not backup:
                main_count += 1
            if not backup and not cover and not end:
                content_count += 1
                if len(words) > MAX_BODY:
                    errors.append(f"{where}: {len(words)} body words (max {MAX_BODY}): {' '.join(words)}")

            notes = re.findall(r"<!--(.*?)-->", body, flags=re.S)
            if not notes or body.rstrip().endswith("-->") is False:
                errors.append(f"{where}: no presenter notes at the end of the slide")
                note_lines = 0
            else:
                lines = [ln.strip() for ln in notes[-1].strip().splitlines() if ln.strip()]
                note_lines = len(lines)
                for ln in lines:
                    if not ln.startswith("- "):
                        errors.append(f"{where}: note line is not a '- ' keyword line: {ln}")
                    n = len(WORD.findall(ln))
                    if n > MAX_NOTE_WORDS:
                        errors.append(f"{where}: note line has {n} words (max {MAX_NOTE_WORDS}): {ln}")
                    if ln.endswith(".") or re.search(r"[a-z]\. [A-Z]", ln):
                        errors.append(f"{where}: note line reads as a sentence: {ln}")

            if "[TO FILL]" in body:
                warnings.append(f"{where}: placeholder [TO FILL]")
            kind = "backup" if backup else ("end" if end else ("cover" if cover else "main"))
            rows.append((number, kind, title_words, len(words), note_lines,
                         re.sub(r"<[^>]+>", " ", title.group(1)) if title else ""))

    for vue in sorted((DECK.parent / "components").glob("*.vue")):
        if re.search(r"<marker\s[^>]*(?<![:\w])id=", vue.read_text()):
            errors.append(f"{vue.relative_to(ROOT)}: fixed <marker> id; build it with useId()")

    if "[TO FILL]" in head:
        warnings.append("slides.md headmatter: placeholder [TO FILL]")
    if duration and content_count > int(duration.group(1)):
        warnings.append(f"{content_count} content slides for a {duration.group(1)}-minute talk (aim for one per minute)")

    print(f"{'#':>3}  {'kind':6}  {'title':>5}  {'body':>4}  {'notes':>5}  title")
    for n, kind, tw, bw, nl, t in rows:
        print(f"{n:>3}  {kind:6}  {tw:>5}  {bw:>4}  {nl:>5}  {t}")
    print(f"\n{content_count} content slides, {main_count} main slides (cover + end included), {number} in total"
          + (f"; duration {duration.group(1)} min" if duration else ""))
    for w in warnings:
        print("WARN", w)
    for e in errors:
        print("FAIL", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
