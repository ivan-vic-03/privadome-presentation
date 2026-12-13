# Video sanitisation and its limits

Slides: [11 PD-ROS](../slides/pages/11-pdros.md), [13 limitations](../slides/pages/13-limitations.md).

## 1. What it is

Sanitisation removes or degrades the sensitive regions of an image: blurring, mosaicing (pixelation), covering with a box, or editing a person out.
What counts as sanitised depends on the region, and the paper leaves it open on purpose (p. 48).

## 2. How Privadome uses it

- The trusted sanitizer applies "a simple box blur filter" to every frame. It is kept simple to measure the cost of redirection (p. 39). Measured cost: [questions](../analysis/questions.md) Q3.
- On a chip with [TZPC](topics/05-arm-tzpc.md), a trusted application could find and blur only the faces (p. 48).

## 3. Limitations and open points

**Whole frame or faces only?**

| | Whole frame (prototype) | Faces only (proposed with TZPC) |
|---|---|---|
| Misses | Nothing: no detector is needed | Every face the detector does not find |
| Cost for the drone | Vision models trained on sharp images lose accuracy on strongly blurred ones, for example from 85% to 16% with a Gaussian blur (Dimiccoli et al. 2017, Table 4) | Object recognition accuracy "drops only slightly (≤ 1.0%)" (Yang et al. 2022) |

In both cases the privacy is not guaranteed:
- face obfuscation "does not provide any formal guarantee of privacy": identity may still be inferred, presumably from "cues outside faces such as height and clothing" (Yang et al. 2022);
- neural networks recognise faces and objects through mosaicing, blurring and P3 encryption (McPherson et al. 2016).

The evidence behind these statements, and how the paper cites it, is in [bibliography note 6](bibliography/06-video-degradation-and-obfuscation.md).

Further points:
- Without TZPC the raw frames pass through the normal world (p. 48).
- A camera attached to the drone, outside the attested software, escapes the sanitizer (p. 33).
- The published filter is not a real blur: it never divides by 9 ([artifact review](../analysis/artifact-review.md) R24).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why a box blur? | p. 39 |
| What would change with TZPC? | Appendix A3, p. 48 |

## 5. References

`yang2022faceobf`, `mcpherson2016defeating`, `dimiccoli2017degradation`, `pillai2024privadome`.
