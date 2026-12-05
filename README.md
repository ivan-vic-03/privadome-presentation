# Privadome: paper presentation

A 15-minute talk, questions included, on

> G. M. Pillai, A. Suresh, E. Gupta, V. Ganapathy, A. Patra. *Privadome: Delivery Drones and Citizen Privacy.*
> Proceedings on Privacy Enhancing Technologies 2024(2), 29–48. [doi:10.56553/popets-2024-0039](https://doi.org/10.56553/popets-2024-0039)

for the course *Security and Privacy of Smart Environments* (MSc in Cybersecurity, Sapienza University of Rome, 2026/27).

## Layout

| Folder | What is in it |
|---|---|
| [`slides/`](slides/) | The Slidev deck: 12 slides, backup slides, presenter notes |
| [`background/`](background/) | Short notes on every concept the talk relies on, with a glossary and a BibTeX file |
| [`analysis/`](analysis/) | Our DFD, LINDDUN and STRIDE, hypotheses, errata, code review, likely questions |
| [`scripts/`](scripts/) | Checks: slide lint, references, and re-computation of the paper's numbers |
| [`docs/`](docs/) | The register of every source used, and how to get the paper |

## Quick start

Requires Node.js 22.22 or later, pnpm 12 and Python 3.10 or later.

```sh
pnpm install          # also downloads the Chromium used for PDF export
pnpm dev              # slides at http://localhost:3030, presenter view at /presenter
pnpm check            # all checks
pnpm build            # static site in dist/site
pnpm export           # dist/privadome-slides.pdf
pnpm export:notes     # dist/privadome-notes.pdf
```

## Rules

Every claim cites the paper by printed page, or a source in [`docs/sources.md`](docs/sources.md) with the date it was checked.
Unverified claims are marked `[TO VERIFY]`. See [CONTRIBUTING.md](CONTRIBUTING.md).
