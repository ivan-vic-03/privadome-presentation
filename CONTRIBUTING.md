# Contributing

## Workflow

1. Open an issue for a correction or a slide change (templates in `.github/ISSUE_TEMPLATE/`).
2. Create a branch from `main`, for example `fix/fig9-error` or `slides/timing`.
3. Make the change. Run `pnpm check`; for slide changes, look at the slides with `pnpm dev`.
4. Open a pull request and fill in the checklist. CI runs the checks, builds the site and exports the PDFs as an artifact.
5. Merge after review and a green CI.

## What a reviewer checks

- **Sources.** Each new claim has a printed page of the paper or a key from `docs/sources.md`. Quotes are exact.
- **Numbers.** New figures are re-computed by a script, or clearly taken from the paper.
- **Criticism.** Our own analysis is labelled as such and shown next to the paper's words.
- **Slides.** The lint passes and the rendered slide is readable on a weak projector.

## Style

- English, sentence case, short sentences.
- Markdown: one sentence per line where practical; tables for parallel facts.
- Commit messages: imperative mood, at most 72 characters in the subject (for example `Fix Fig. 9 error in background note`).
