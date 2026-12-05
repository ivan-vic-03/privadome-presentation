# Slides

Slidev deck. Entry point [`slides.md`](slides.md) holds the configuration and imports one file per slide from [`pages/`](pages/).

| Path | Content |
|---|---|
| `pages/01-…12-*.md` | Main slides, one file each, with presenter notes in the final `<!-- -->` block |
| `pages/backup.md` | Backup slides for questions (13–20) |
| `components/` | `Dfd` (data flow diagram, three modes), `FovExample`, `MpcFlow`, `PdRosFlow`, `BarChart`, `Cite` |
| `styles/index.css` | High-contrast theme: black on white, blue for Privadome, orange for threats |
| `slide-bottom.vue` | Slide number in the lower-right corner, so questions can name a slide |

Run from the repository root: `pnpm dev`, then open `/presenter` for notes and the timer (12 minutes, counting down).

## Timing

| # | Slide | Time | Course item |
|---|---|---|---|
| 1 | Title, presenter, why this paper | 0:45 | paper, presenter |
| 2 | 88% hook | 0:45 | scenario |
| 3 | DFD | 1:15 | scenario, DFD |
| 4 | LINDDUN and STRIDE | 1:30 | threat analysis |
| 5 | Two questions | 0:45 | problem |
| 6 | Privadome on the DFD | 1:00 | solution: idea |
| 7 | Worked example | 1:15 | solution: how |
| 8 | PD-MPC | 1:00 | solution: how |
| 9 | PD-ROS | 1:15 | solution: how |
| 10 | Results | 1:00 | solution: results |
| 11 | Three gaps | 1:00 | solution: limitations |
| 12 | Clincher, "Thank you" | 0:30 | |
| | **Total** | **12:00** | 3 minutes left for questions |

Before the talk: replace `[TO FILL]` (presenter name) in `slides.md` and `pages/01-title.md`.
