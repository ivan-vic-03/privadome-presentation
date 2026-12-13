# MPC frameworks compared: ABY, ABY2.0, MOTION, EMP

Slides: [10 PD-MPC](../slides/pages/10-pdmpc-mpc.md), [14 leaks](../slides/pages/14-leaks.md).
Background: [MPC foundations](04-mpc-foundations.md). Full guides: [MOTION](topics/01-motion.md), [EMP](topics/02-emp-toolkit.md).

## 1. What it is

A *mixed-protocol* framework lets one program use arithmetic shares, Boolean shares and garbled circuits, and convert between them.

| | ABY (2015) | ABY2.0 (2021) | MOTION (2022) | EMP `emp-sh2pc` |
|---|---|---|---|---|
| Parties | 2 | 2 | any number N ≥ 2 | 2 |
| Security | semi-honest | semi-honest | semi-honest, up to N − 1 parties colluding | semi-honest |
| Techniques | arithmetic, Boolean, Yao | arithmetic, Boolean, Yao | arithmetic, Boolean, garbled circuits for N parties (BMR) | garbled circuits only |
| Online traffic of one multiplication of ℓ-bit values (2 parties) | 4ℓ bits | 2ℓ bits | 4ℓ bits | not applicable |
| Online traffic of a dot product of length n (2 parties) | 4nℓ bits | 2ℓ bits, whatever n is | 4nℓ bits | not applicable |
| Role in Privadome | option to explore (p. 36) | option to explore (p. 36) | runs PD-MPC | runs the garbled-circuit variant |

**MOTION2NX** is a two-party extension of MOTION. It adds the fixed-point helpers that PD-MPC uses ([fixed point](06-fixed-point-in-mpc.md)).

**Is MOTION slower because it supports N parties?** It depends on the workload (Braun et al. 2022, §8.2, Tables 7 and 9):
- for a two-party neural network, MOTION is 7× slower than ABY on LAN and 2× slower on WAN;
- for biometric matching, the result is mixed: ABY goes from slightly slower to 1.8× faster on LAN; MOTION goes from 2.0× faster to 1.4× slower on WAN. Here MOTION runs with three parties and many copies of the circuit at once (SIMD, time per copy), ABY with two parties. Without SIMD, MOTION is far slower: at least 5.71 s on LAN where ABY takes 0.24 s.

## 2. How Privadome uses it

- PD-MPC is implemented in MOTION with the fixed-point encoding of MOTION2NX (p. 36; artifact `PD-MPC/README.md`).
- Leaving arithmetic sharing for one comparison is expensive in MOTION ([guide](topics/01-motion.md), §3). The paper names ABY and ABY2.0 as frameworks where the switch is efficient (p. 36).
- The paper does not compare MOTION with them. Two of its authors, Patra and Suresh, are also authors of ABY2.0.

## 3. Limitations and open points

- Nobody has measured PD-MPC on a two-party framework. ABY2.0 is the natural candidate to bring the comparison back into MPC (own analysis).
- The phone was emulated because, the authors say, no public MPC framework for Android existed (p. 36). Abidi et al. (2022) had ported an EMP client to an Android phone ([errata](../analysis/paper-errata.md) E9).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why MOTION rather than EMP? | pp. 35, 44 |
| Which frameworks does the paper name as possible improvements, and for what? | p. 36, refs. [35, 75] |

## 5. References

`demmler2015aby`, `patra2021aby2`, `braun2022motion`, `wang2016emp`, `motion2nx-src`, `abidi2022urbansensing`, `pillai2024privadome`.
