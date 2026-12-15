# Slides

Slidev deck. Entry point [`slides.md`](slides.md) holds the configuration and imports one file per slide from [`pages/`](pages/).

| Path | Content |
|---|---|
| `pages/01-…16-*.md` | Cover, 14 content slides, closing slide: one file each, with presenter notes in the final `<!-- -->` block |
| `components/` | `WhyPaper`, `Dfd` (data flow diagram, three modes), `ProblemScope`, `FovExample`, `MpcFlow`, `PdRosFlow`, `BarChart`, `Cite` |
| `styles/index.css` | Sapienza institutional style: Open Sans, Rosso Sapienza for what Privadome adds, gold fills for threats, warm grey for the existing system |
| `slide-bottom.vue` | Bottom footer: 6-part section timeline and `<current>/<total>` counter |

Run from the repository root: `pnpm dev`, then open `/presenter` for notes and the timer (10 minutes, counting down).

## Clicks

Nine in all: slides 3, 4, 8 and 10 have one, slide 11 two, slide 9 three; every other slide is complete when it opens.
A click stays only where the next part would give away something not yet introduced, or would overload a drawing.
