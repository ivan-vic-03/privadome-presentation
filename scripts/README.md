# Scripts

Python 3.10 or later, standard library only. Run from the repository root, or all at once with `pnpm check`.

| Script | Checks |
|---|---|
| `lint_slides.py` | Slide rules: title and body word limits (text cards included), keyword-only notes; warns on slides per minute and placeholders |
| `check_refs.py` | `background/references.bib` matches `docs/sources.md`; note keys exist; Markdown links resolve |
| `check_numbers.py` | Ratios and percentages printed in the paper, recomputed |
| `check_fixed_point.py` | Fig. 9 (precision against overflow) reproduced; behaviour of the artifact's encoding |
| `check_geometry.py` | The field-of-view test of Algorithm 1 and the worked example on slide 9 |
| `check_leakage.py` | Own analysis: what Algorithm 2's outputs reveal about the drones (hypotheses H1–H3) |
| `check_artifact.py` | Own analysis: what the recorded runs of the authors' code show (`analysis/artifact-review.md`) |
| `check_contrast.py` | Colour contrast of text and graphics against WCAG 2.2 (4.5:1 text, 3:1 graphics) |
| `check_pdf.py` | Exported PDFs are not blank: at least one page and one embedded font (run after `pnpm export`) |
| `retry_export.sh` | Runs an export again, up to 3 times, until `check_pdf.py` accepts the PDF (used by CI) |
| `run_checks.py` | Runs the checks above, except `check_pdf.py`, which needs an exported PDF; exit status 1 if any fails |

[`artifact/run.py`](artifact/run.py) builds and runs the authors' code in Docker and compares the output with the one recorded in `check_artifact.py`.
It is not part of `pnpm check`: it needs Docker and the authors' archive in `docs/local/PrivaDome-master` (its header explains how).

Each script prints what it compares and exits with status 1 on a mismatch.
Expected differences from the paper are printed as `DIFF` and listed in `analysis/paper-errata.md`.
