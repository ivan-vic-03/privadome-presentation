# Fixed-point arithmetic in MPC: precision, overflow, masking

Slides: [15 code and text](../slides/pages/15-code-and-text.md) (overflow in the published code). Script: [`scripts/check_fixed_point.py`](../scripts/check_fixed_point.py).
Why it matters: GPS coordinates are real numbers, but [MOTION](topics/01-motion.md) computes on integers only (p. 45).

## 1. What it is

- Arithmetic MPC works on integers modulo 2^ℓ. Reals are encoded in fixed point: E_b(x) = round(x · 2^b), with b fractional bits.
  - MOTION2NX: `encode` = `lround(x · 2^b)`; `decode` reads two's complement.
- **Product.** E_b(x) · E_b(y) carries scale 2^(2b). Shifting right by b bits restores scale 2^b, at the cost of truncation error.
- **Precision against overflow.** In ℓ = 32 bits:
  - more fractional bits give more precision but fewer integer bits, so a product overflows sooner;
  - fewer fractional bits give more headroom and less precision.
- **Masking a value before revealing it.**
  - A uniform mask over the whole ring Z_2^ℓ is a one-time pad: the result is uniform whatever the secret.
  - A mask that must stay a meaningful real number (no wrap-around) hides only statistically. Two secrets V apart are distinguished with statistical distance V/M for a mask range M.

## 2. How Privadome uses it

- PD-MPC uses 32-bit integers; the programmer chooses #b (Appendix A2, p. 46).
- Fig. 9 (p. 46): p = 79.234, q = r = 89.312, computing p·q, then ·r.

  | #b | p·q | p·q·r |
  |---|---|---|
  | 4 | 7078 (0.020%) | 632154 (0.021%) |
  | 5 | 7075.22 (0.018%) | 631905 (0.018%) |
  | 6 | 7076.61 (0.0008%) | overflow |

- Fix: decode after the first product and re-encode with another #b: #b = 9 for p·q (7076.62), then #b = 5 for ·r (632031) (p. 47).
- Algorithm 4 does this inside PD-MPC. It reveals X + x_α + x_β to *both* parties, then re-encodes "in the clear" (lines MFP7–MFP13, p. 46).
- The script reproduces every printed value with round-to-nearest encoding and a truncating shift. #b = 9 and #b = 5 are exactly the largest values that avoid signed 32-bit overflow for the two products.

## 3. Limitations and open points

- Because re-encoding is done in the clear, the masks cannot wrap around the ring. Hiding is therefore statistical and bounded by the 32-bit range, and every drone adds one observation ([hypotheses](../analysis/hypotheses.md) H3).
- The mask distribution ("from ℝ+") is not specified.
- MOTION2NX offers `truncate_shared` (truncation inside MPC), which would avoid revealing intermediates. The published code does not use it, and its products overflow ([artifact review](../analysis/artifact-review.md) R1, R2).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why does #b = 6 overflow while #b = 5 does not? | Fig. 9, p. 46; script output |
| What does Algorithm 4 reveal, and to whom? | Algorithm 4, lines MFP7, MFP11, p. 46 |
| Why 32-bit and not 64-bit? | p. 46 (larger circuits, more communication) |

## 5. References

`pillai2024privadome` (Appendix A2), `motion2nx-src`, `braun2022motion`.
