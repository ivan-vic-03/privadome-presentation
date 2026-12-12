# Docs

| Path | Content |
|---|---|
| [`sources.md`](sources.md) | Every source used: what was checked, and when. Add new sources here first. |
| `local/` | Not in git. Sources kept on your machine only: the paper, the Lafferty guide, EU regulations and other PDFs listed in `sources.md`, and the authors' code (`PrivaDome-master/`). |

## The paper

The paper is not in this repository. Download it and check that it is the version every page reference was taken from:

```sh
curl -L -o docs/local/pillai2024privadome.pdf https://petsymposium.org/popets/2024/popets-2024-0039.pdf
sha256sum docs/local/pillai2024privadome.pdf   # must match docs/sources.md
```

Cite it by its printed page numbers (29–48), not by PDF page.
