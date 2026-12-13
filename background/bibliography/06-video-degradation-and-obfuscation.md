# Bystander image degradation and face obfuscation

Privadome references: `[40]`, `[105]` (cited on p. 39).
Existing overview: [`../10-video-sanitisation.md`](../10-video-sanitisation.md).
Slides: [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works teach

| Ref | Paper | Domain & obfuscation | Key empirical findings | Explicit privacy limits |
|---|---|---|---|---|
| `[40]` | Dimiccoli, Marín, Thomaz, *Mitigating Bystander Privacy Concerns in Egocentric Activity Recognition with Deep Learning and Intentional Image Degradation*, PACM IMWUT 1(4), Art. 132, Dec 2017, pp. 132:1–132:18 | Wearable lifelogging cameras; **whole-image** Mean (`k=10,20,40`), Gaussian (`k=11,25,45`), and Bilateral (`k=10,20,40`) blur — chosen for `100%` recall unlike face detectors | **640-worker MTurk survey** (Gaussian blur, Table 1 p. 132:5): positive willingness rose **`36.25%` (`NF`) → `42.40%` ($k=11$) → `49.99%` ($k=25$) → `53.75%` ($k=45$)** (`+17.5 pp`, $r=.99, p<.05$); objections dropped `54.37% → 38.12%`. **Activity recognition (`CNN+RF`, GoogLeNet)** trained *and* tested on blurred photos stayed high (NTCIR-12 `85% → 83%/79%/76%`, Table 4 p. 132:14), **but models trained on sharp images collapsed on blurred inputs** (NTCIR-12 `85% → 42%` at $k=25$, **`16%` at $k=45$**; Mean $k=40$ **`11%`**) | Subjective perception only (no adversarial re-ID test); **`38.12%` still objected at $k=45$**; close/intimate scenes (`party`, `grocery store`) showed **virtually zero gain** (p. 132:8); survey skewed young/tech-savvy; informal irreversibility claim (`k>8`) ignores direct ML recognition on blurred images |
| `[105]` | Yang, Yau, Fei-Fei, Deng, Russakovsky, *A Study of Face Obfuscation in ImageNet*, ICML 2022 (PMLR 162), 18p | Object-recognition benchmark (ILSVRC, `1,431,093` images, `1,000` classes); **face-only** soft-boundary Gaussian blur ($r = d_{\max}/10$) and ImageNet-mean gray box overlay, using Amazon Rekognition + MTurk human refinement | **`17%`** of ImageNet (`243,198` images, `562,626` faces) contain faces. Across **15 CNNs** trained & evaluated on obfuscated images (Table 3, p. 6): **Blur** drops Top-1 by **`-0.7%`** (`70.0 → 69.4%`) and Top-5 by **`-0.4%`**; **Overlay** drops Top-1 by **`-0.9%`** (`70.0 → 69.1%`). Largest drops hit face-overlapping classes (`harmonica -8.93%`, `mask -8.71%`). Transfer to **PASCAL VOC** Faster R-CNN keeps **`person` AP `84.80` (blur) / `84.47` (overlay) vs. `84.40` (original)** (Table 6) | **Explicitly declares empirical privacy evaluation *"beyond the scope of this paper"*** (§2, p. 3). Notes obfuscation gives **no formal privacy guarantee** and cites *other* papers (Chang et al. 2006; Oh et al. 2016) on re-ID via non-face cues (height, clothing). Requires human crowdsourcing to fix detector FNs/FPs and demographic bias |

## 2. How Privadome uses and connects to them

- **Where cited**: Section 4.3 (p. 39), justifying the `Pd-Ros` prototype's whole-frame box-blur filter:
  *"While prior user studies in a related domain have shown that even a simple blur filter can improve the perception of privacy for bystander citizens [40], recent work has shown that some facial features can still be identified with blurring [105]."*
- **Citation audit of Dimiccoli et al. (`[40]`) (own analysis)**:
  - **Accurate in spirit, with three important caveats**: (1) `[40]` evaluated strong *whole-image Gaussian blur* ($k$ up to `45`) on static wearable photos, not a `3×3` drone video box-blur; (2) even at $k=45$, **`38.12%` of respondents still objected** and intimate/close scenes (comparable to a citizen's private backyard) showed virtually no gain; (3) `[40]` proves that **unmodified vision models trained on sharp images collapse on blurred frames** (`85% → 16%` on NTCIR-12), so downstream drone navigation apps must be retrained if fed whole-frame blurred video.
  - **Bibliographic errors in Privadome `[40]`**: Privadome misspells author **Edison Thomaz** as *"E. Thomasz"*, drops the accent in *Marín*, and omits `Vol. 1, No. 4` (year `2017` is correct per PDF p. 1 `December 2017`).
- **Citation audit of Yang et al. (`[105]`) (extends [`../../analysis/paper-errata.md`](../../analysis/paper-errata.md) E7; own analysis)**:
  - **Misattributed / inaccurate**: Yang et al. **never showed that facial features can still be identified with blurring**. They explicitly state privacy/attack evaluation is *"beyond the scope of this paper"* (§2, p. 3); their CelebA transfer test (§5, p. 9) fine-tunes on *unobfuscated* headshots (testing pretraining representation quality, not de-blurring), and their §2 remarks on re-identification cite *other* papers about **non-face cues** (height, clothing).
  - **A point in favour of Privadome**: Yang et al.'s actual conclusion — that face-only blurring or overlaying barely hurts object classification (`-0.7%` to `-0.9%` Top-1) and leaves `person` detection unchanged (`84.80` vs. `84.40` AP) — would actually **support** Privadome's TZPC vision of selective on-board face sanitization (p. 48), provided an accurate real-time face detector fits in the TEE!
  - A primary source that *does* demonstrate neural-network recognition directly through blurring and mosaicing is McPherson, Shokri & Shmatikov (2016) (`mcpherson2016defeating`, cited by Yang et al. but not by Privadome).

## 3. Limitations, gaps and Q&A takeaways

- **Whole-frame blur vs. selective face obfuscation**:
  - Whole-frame blur (`[40]`, `Pd-Ros` prototype) guarantees `100%` recall without a detector, but degrades downstream sharp-trained vision apps (`[40]` Table 4) and still leaves `38.1%` of bystanders uncomfortable (and offers no formal privacy guarantee against ML recognition, `mcpherson2016defeating`).
  - Selective face obfuscation (`[105]`, `Pd-Ros` TZPC vision on p. 48) preserves object/person detection utility (`-0.7%` Top-1, `84.80` person AP), **but** `[105]` needed human crowdsourcing to fix automated face-detector false negatives (`2.15 → 0.95` FNs per 50 hard images, Table 1) — impossible in a live drone TEE — and still leaks body/clothing/context cues.
- **Artifact contrast**: As verified in [`../../analysis/artifact-review.md`](../../analysis/artifact-review.md) (R24), Privadome's published `Pd-Ros` blur omits division by 9 and leaves a black grid, making shapes even easier to recognize than an actual box blur.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What happens to unmodified sharp-trained vision models under whole-image blur in `[40]`? | `[40]` Tables 3–4, pp. 132:13–14 (NTCIR-12 drops `85% → 16%` at Gaussian $k=45$) |
| Why is Privadome's p. 39 citation of `[105]` inaccurate, and which paper actually proves recognition through blur? | `[105]` §2 p. 3 (privacy evaluation explicitly out of scope); `mcpherson2016defeating` |
| Why can't a drone TEE easily replicate `[105]`'s face-obfuscation recall? | `[105]` §3 Table 1 (automated detector required MTurk human audit to cut FNs/FPs and bias) |

## 5. References

`dimiccoli2017degradation`, `yang2022faceobf`, `mcpherson2016defeating`, `pillai2024privadome`.
