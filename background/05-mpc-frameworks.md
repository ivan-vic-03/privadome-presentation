# MPC frameworks: ABY, ABY2.0, MOTION, EMP

Slides: [10 PD-MPC](../slides/pages/10-pdmpc-mpc.md), [14 leaks](../slides/pages/14-leaks.md).

## 1. What it is

| Framework | Parties, security | Main idea | Source |
|---|---|---|---|
| ABY | 2 parties, semi-honest | Mixes arithmetic, Boolean (GMW) and Yao sharing, with conversions between them | Demmler et al. 2015 |
| ABY2.0 | 2 parties, semi-honest, over rings | Cheaper online phase for mixed protocols | Patra et al. 2021 |
| MOTION | N parties, up to N−1 passive corruptions | Arithmetic and Boolean GMW plus BMR; multiplication triples for arithmetic GMW over Z_2^ℓ | Braun et al. 2022, §3.4, §6.1 |
| MOTION2NX | 2 parties | Built on MOTION; adds fixed-point helpers (`encode`, `decode`, `truncate_shared`) | `fixed_point.h` (source) |
| EMP-toolkit (`emp-sh2pc`) | 2 parties, semi-honest | Garbled circuits | GitHub description; paper ref. [95] |

## 2. How Privadome uses it

- PD-MPC is implemented in MOTION, with MOTION2NX's fixed-point encoding (p. 36; artifact `PD-MPC/README.md`).
- The GC variant (Algorithm 3, Appendix A1) uses EMP: the citizen is the garbler, the regulatory authority the evaluator (pp. 44–45).
- ABY and ABY2.0 are cited as frameworks that make mixed Boolean/arithmetic computation cheaper, a possible improvement (p. 36). Two Privadome authors (Patra, Suresh) co-authored ABY2.0.

## 3. Limitations and open points

- All three frameworks used or cited are semi-honest.
- MOTION reveals an output to all parties unless an owner is given (`Out()` default `kAll`). In the artifact this lets each party compute the other's positions ([`analysis/artifact-review.md`](../analysis/artifact-review.md) R5, R16).
- The paper cites MOTION's journal data wrongly ([`analysis/paper-errata.md`](../analysis/paper-errata.md) B1).
- The phone was emulated because, the authors say, no public MPC framework for Android existed (p. 36). Abidi et al. (2022) had ported an EMP client to an Android phone ([errata](../analysis/paper-errata.md) E9).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why MOTION rather than EMP? | pp. 35, 44 |
| Who garbles in the GC variant, and why does it matter? | Appendix A1, pp. 44–45 |
| Which future optimisation does the paper suggest for OT traffic? | pp. 36, 40 (OT pre-computation, ref. [29], Silver: silent OT) |

## 5. References

`demmler2015aby`, `patra2021aby2`, `braun2022motion`, `motion-src`, `motion2nx-src`, `abidi2022urbansensing`, `pillai2024privadome`.
