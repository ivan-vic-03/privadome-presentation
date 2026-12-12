# Slides

Slidev deck. Entry point [`slides.md`](slides.md) holds the configuration and imports one file per slide from [`pages/`](pages/).

| Path | Content |
|---|---|
| `pages/01-…18-*.md` | Cover, 16 content slides, closing slide: one file each, with presenter notes in the final `<!-- -->` block |
| `components/` | `WhyPaper`, `Dfd` (data flow diagram, three modes), `ProblemScope`, `FovExample`, `MpcFlow`, `PdRosFlow`, `BarChart`, `Cite` |
| `styles/index.css` | Sapienza institutional style: Open Sans, Rosso Sapienza for what Privadome adds, gold fills for threats, warm grey for the existing system |
| `slide-bottom.vue` | Bottom footer: 6-part section timeline and `<current>/<total>` counter |

Run from the repository root: `pnpm dev`, then open `/presenter` for notes and the timer (10 minutes, counting down).

## Timing

| # | Slide | Section | Time | Course item |
|---|---|---|---|---|
| 1 | Title & presenter | — | 0:15 | paper, presenter |
| 2 | Why Privadome | Intro | 0:20 | presenter (motivation) |
| 3 | 88% hook | Scenario & DFD | 0:25 | scenario |
| 4 | DFD | Scenario & DFD | 0:50 | scenario, DFD |
| 5 | Threats on the DFD | Threats | 0:35 | threat analysis |
| 6 | LINDDUN table | Threats | 0:45 | threat analysis |
| 7 | STRIDE table | Threats | 0:30 | threat analysis |
| 8 | Two questions & scope | Problem | 0:40 | problem |
| 9 | Privadome on the DFD | Solution | 0:40 | solution: idea |
| 10 | Worked example | Solution | 1:00 | solution: how |
| 11 | PD-MPC | Solution | 0:35 | solution: how |
| 12 | PD-ROS | Solution | 0:50 | solution: how |
| 13 | Results | Results & Limits | 0:40 | solution: results |
| 14 | Three gaps | Results & Limits | 0:35 | solution: limitations |
| 15 | What each design leaks | Results & Limits | 0:35 | solution: limitations |
| 16 | Code and text | Results & Limits | 0:25 | solution: limitations |
| 17 | Clincher | Results & Limits | 0:20 | closing summary |
| 18 | Thank you & links | — | applause | then back to slide 17 for questions |
| | **Total** | | **10:00** | then 2 minutes of questions |
