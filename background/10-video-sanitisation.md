# Video sanitisation and its limits

Slides: [11 PD-ROS](../slides/pages/11-pdros.md), [13 limitations](../slides/pages/13-limitations.md).

## 1. What it is

- Sanitisation removes or degrades sensitive regions of images: blurring, mosaicing (pixelation), overlaying a box, or editing a person out.
- Yang et al. (2022) find that face obfuscation on ImageNet lowers overall recognition accuracy "only slightly (≤ 1.0%)". They also state that it "does not provide any formal guarantee of privacy": identity can be inferred from "cues outside faces such as height and clothing".
- McPherson et al. (2016) train neural networks that recognise faces and objects through mosaicing, blurring (as used by YouTube) and P3 encryption.

## 2. How Privadome uses it

- The trusted sanitizer in the secure world applies "a simple box blur filter" to every frame. It is kept simple on purpose, to measure the cost of redirection (p. 39).
- The sanitizer applies a "region-specific privacy policy, e.g., blurring faces" (p. 38). Prior MPC-based work lets individuals choose to be blurred or edited out of footage (p. 48, ref. [4], I-Pic).
- Cost on the Xavier NX: 250 frames at 320×240 and 30 fps (Fig. 6c, p. 39):
  - time +0.26%;
  - CPU utilisation 18.68% → 31.82%;
  - CPU+GPU rail power +101.8% (recomputed: +101.9%).

## 3. Limitations and open points

- A whole-frame box blur both over-sanitises (it degrades navigation) and under-sanitises (no privacy guarantee).
- Face detection plus blurring inside the secure world is proposed for TZPC-equipped SoCs (p. 48).
- Raw frames pass through the normal world in the non-TZPC prototype (artifact `dummy_node.cpp`; p. 48).
- The published blur does not average: it stores the sum of nine pixels in one byte, so colours are garbled and shapes stay visible ([`analysis/artifact-review.md`](../analysis/artifact-review.md) R24).
- Sanitisation cannot help against cameras outside the attested stack (p. 33).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why a box blur? | p. 39 |
| What did the blur cost on the board? | Fig. 6c, p. 39 |
| What would change with TZPC? | Appendix A3, p. 48 |

## 5. References

`yang2022faceobf`, `mcpherson2016defeating`, `pillai2024privadome`.
