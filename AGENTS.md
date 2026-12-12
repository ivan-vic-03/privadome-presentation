# Instructions for agents and contributors

This repository holds a 10-minute paper talk (Slidev), followed by 2 minutes of questions, and its supporting material.
Read [CONTRIBUTING.md](CONTRIBUTING.md) first; this file adds what an automated assistant must not get wrong.

## Project memory

- `MEMORY.md`, next to this file, holds the state of the project: decisions, open points, history. Read it first if it exists.
- It is a local file, not in git: never add it, and do not quote it in files, commits or pull requests.
- Update it every time something is done in the project, before reporting the work as finished.

## Sources

- Every factual claim must be traceable to the paper (cite **printed** page numbers 29–48), to a work in its bibliography, to the course slides, or to a primary source checked live.
- Never invent references, DOIs, URLs, quotes or numbers. Check that a source exists and says what you attribute to it.
- Cite the course slides by the title of the slide set and the printed slide numbers (list in `docs/sources.md`), never by lesson number.
- Record every new source in `docs/sources.md` (key, what was checked, access date) and in `background/references.bib` with the same key.
- If a claim cannot be checked, drop it or mark it `[TO VERIFY]` and say so in the pull request.
- Label reasoning or computation that is not in the paper as "own analysis", and add a script under `scripts/` for every number you compute.
- The paper is not in git. Get it as described in `docs/README.md` and check its SHA-256 against `docs/sources.md`.
- `docs/local/` is not in git (third-party material, including the paper): never add it.

## Slides

- One idea per slide; a sentence-case assertion as title (at most 12 words); at most 12 words of body text, text cards (`WhyPaper`, `ProblemScope`) included; at most 80, in keywords, on table slides (`table: true`); diagram labels and the pseudocode of slide 9 are not counted.
- Sapienza institutional style (`slides/styles/index.css`): Open Sans; black on white; Rosso Sapienza `#822433` for what Privadome adds; gold `#d7a900` and warm grey `#aaa38e`, `#d7d3c7` only as fills under black (threats and gaps; existing system and bars).
- Sizes: title 26 px, key terms 24, text 22, diagrams and tables 20 (never below), source lines and footer 14. Scope every style to `.slidev-layout` or a `deck-*` class, so nothing leaks into the presenter UI.
- `python3 scripts/check_contrast.py` must pass for any new colour.
- Presenter notes: keywords only, as `- ` lines of at most 10 words, no full sentences.
- Aim for at most one content slide (excluding cover and closing slide) per minute of `duration` in `slides/slides.md`; the linter warns above that.
- `python3 scripts/lint_slides.py` checks these rules; look at the rendered slides after any change, in the live view (`pnpm dev`) as well as in the PDF.

## Git

- English only, in files, commits and pull requests.
- Do not add AI attribution anywhere: no `Co-Authored-By` trailers for assistants, no "Generated with" lines, no session links.
- Work on a branch and open a pull request; merge only with a green CI.
- Never commit `node_modules/`, `dist/`, `docs/local/`, `MEMORY.md` or secrets.

## Commands

| Command | Purpose |
|---|---|
| `pnpm install` | Dependencies, including Chromium for export |
| `pnpm dev` | Live slides |
| `pnpm check` | Slide lint, references and links, re-computed numbers |
| `pnpm build` | Refreshes `dist/`: the live deck as a static site (`dist/site`) and as a PDF, one page per slide |
| `pnpm export` | The PDF only |
