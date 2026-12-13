# Privadome: paper presentation

[![Slides: live](https://img.shields.io/badge/slides-live-822433)](https://ivan-vic-03.github.io/privadome-presentation/)
[![PDF: download](https://img.shields.io/badge/PDF-download-822433)](https://ivan-vic-03.github.io/privadome-presentation/privadome-slides.pdf)
[![GitHub Pages: deployments](https://img.shields.io/badge/GitHub%20Pages-deployments-000000)](https://github.com/ivan-vic-03/privadome-presentation/deployments/github-pages)

A 10-minute talk, followed by 2 minutes of questions, on

> G. M. Pillai, A. Suresh, E. Gupta, V. Ganapathy, A. Patra. *Privadome: Delivery Drones and Citizen Privacy.*
> Proceedings on Privacy Enhancing Technologies 2024(2), 29–48. [doi:10.56553/popets-2024-0039](https://doi.org/10.56553/popets-2024-0039)

for the course *Security and Privacy of Smart Environments* (MSc in Cybersecurity, Sapienza University of Rome, 2026/27).

## Layout

| Folder | What is in it |
|---|---|
| [`slides/`](slides/) | The Slidev deck: 16 slides (14 content slides, cover and closing slide), presenter notes |
| [`background/`](background/) | What you need to understand the paper: short notes, topic guides, notes on the cited works, a glossary and a BibTeX file |
| [`analysis/`](analysis/) | Our DFD, LINDDUN and STRIDE, hypotheses, errata, code review, likely questions |
| [`scripts/`](scripts/) | Checks: slide lint, references, and re-computation of the paper's numbers |
| [`docs/`](docs/) | The register of every source used, and how to get the paper |

The slides and their PDF are built by CI and published on GitHub Pages ([`.github/workflows/pages.yml`](.github/workflows/pages.yml)); no PDF is kept in git.

## Quick start

Requires Node.js 22.22 or later, pnpm 12 and Python 3.10 or later.

```sh
pnpm install          # also downloads the Chromium used for PDF export
pnpm dev              # slides at http://localhost:3030, presenter view at /presenter
pnpm check            # all checks
pnpm build            # refreshes dist/: the same slides as a site (dist/site) and as a PDF
pnpm export           # the PDF only: dist/privadome-slides.pdf
```

## Licence

Text, slides and figures: [CC BY 4.0](LICENSE), © 2026 Ivan Viceconti.
Code (`scripts/`, `slides/components/`, `slides/styles/`, configuration): [MIT](LICENSE-CODE).
Quoted sources keep their own terms; the paper is not part of this repository.

## Rules

Every claim cites the paper by printed page, or a source in [`docs/sources.md`](docs/sources.md) with the date it was checked.
Unverified claims are marked `[TO VERIFY]`. See [CONTRIBUTING.md](CONTRIBUTING.md).
