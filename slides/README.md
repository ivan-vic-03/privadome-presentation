# Slides

Slidev deck. Entry point [`slides.md`](slides.md) holds the configuration and imports one file per slide from [`pages/`](pages/).

| Path | Content |
|---|---|
| `pages/01-…16-*.md` | Cover, 14 content slides, closing slide: one file each, with presenter notes in the final `<!-- -->` block |
| `components/` | `WhyPaper`, `Dfd` (data flow diagram, three modes), `ProblemScope`, `FovExample`, `MpcFlow`, `PdRosFlow`, `BarChart`, `Cite` |
| `styles/index.css` | Sapienza institutional style: Open Sans, Rosso Sapienza for what Privadome adds, gold fills for threats, warm grey for the existing system |
| `slide-bottom.vue` | Bottom footer: 6-part section timeline and `<current>/<total>` counter |

Run from the repository root: `pnpm dev`, then open `/presenter` for notes and the timer (10 minutes, counting down).

## Timing

| # | Slide | Section | Time | Course item |
|---|---|---|---|---|
| 1 | Title & presenter | — | 0:15 | paper, presenter |
| 2 | Why Privadome | Intro | 0:20 | presenter (motivation) |
| 3 | 88% hook and DFD | Scenario & DFD | 1:05 | scenario, DFD |
| 4 | Threats on the DFD | Threats | 0:35 | threat analysis |
| 5 | LINDDUN table | Threats | 0:45 | threat analysis |
| 6 | STRIDE table | Threats | 0:30 | threat analysis |
| 7 | Two questions & scope | Problem | 0:40 | problem |
| 8 | Privadome on the DFD | Solution | 0:40 | solution: idea |
| 9 | Worked example | Solution | 1:10 | solution: how |
| 10 | PD-MPC | Solution | 0:35 | solution: how |
| 11 | PD-ROS | Solution | 0:50 | solution: how |
| 12 | Results | Results & Limits | 0:40 | solution: results |
| 13 | Three gaps | Results & Limits | 0:35 | solution: limitations |
| 14 | What each design leaks | Results & Limits | 0:35 | solution: limitations |
| 15 | Code and text, then back to the 88% | Results & Limits | 0:45 | solution: limitations, closing |
| 16 | Clincher, thank you & links | — | applause | then back to slide 8 for questions |
| | **Total** | | **10:00** | then 2 minutes of questions |

## Clicks

Eleven in all: slides 3, 4, 8, 10, 12 and 14 have one, slide 11 two, slide 9 three; every other slide is complete when it opens.
A click stays only where the next part would give away something not yet introduced, or would overload a drawing.
