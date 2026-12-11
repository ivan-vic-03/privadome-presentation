# Slides

Slidev deck. Entry point [`slides.md`](slides.md) holds the configuration and imports one file per slide from [`pages/`](pages/).

| Path | Content |
|---|---|
| `pages/01-…14-*.md` | Main slides (cover, 12 content slides, closing slide), one file each, with presenter notes in the final `<!-- -->` block |
| `pages/backup.md` | Backup slides for questions (`B1/8`–`B8/8`) |
| `components/` | `WhyPaper`, `Dfd` (data flow diagram, three modes), `ProblemScope`, `FovExample`, `MpcFlow`, `PdRosFlow`, `BarChart`, `Cite` |
| `styles/index.css` | Sapienza institutional style: Open Sans, Rosso Sapienza for what Privadome adds, gold fills for threats, warm grey for the existing system |
| `slide-bottom.vue` | Bottom footer: 6-part section timeline and `<current>/<total>` counter (`B<k>/8` on backup slides) |

Run from the repository root: `pnpm dev`, then open `/presenter` for notes and the timer (12 minutes, counting down).

## Timing

| # | Slide | Section | Time | Course item |
|---|---|---|---|---|
| 1 | Title & presenter | — | 0:20 | paper, presenter |
| 2 | Why Privadome | Intro | 0:35 | presenter (motivation) |
| 3 | 88% hook | Scenario & DFD | 0:40 | scenario |
| 4 | DFD | Scenario & DFD | 1:10 | scenario, DFD |
| 5 | LINDDUN and STRIDE | Threats | 1:25 | threat analysis |
| 6 | Two questions & scope | Problem | 0:50 | problem |
| 7 | Privadome on the DFD | Solution | 1:00 | solution: idea |
| 8 | Worked example | Solution | 1:10 | solution: how |
| 9 | PD-MPC | Solution | 1:00 | solution: how |
| 10 | PD-ROS | Solution | 1:10 | solution: how |
| 11 | Results | Results & Limits | 1:05 | solution: results |
| 12 | Three gaps | Results & Limits | 1:05 | solution: limitations |
| 13 | Clincher | Results & Limits | 0:30 | closing summary |
| 14 | Thank you & links | — | Q&A | stays on screen |
| | **Total** | | **12:00** | 3 minutes left for questions |
