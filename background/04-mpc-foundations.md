# Secure multi-party computation: foundations

Slides: [10 PD-MPC](../slides/pages/10-pdmpc-mpc.md), [14 leaks](../slides/pages/14-leaks.md).

## 1. What it is

**Goal.** Secure multi-party computation (MPC) lets parties compute a function of their private inputs and learn only the output.

**Two families** (paper, p. 34; Evans et al. 2018, §§3.1–3.2).

| | Secret sharing (GMW) | Garbled circuits (Yao) |
|---|---|---|
| Idea | Every party holds a share of every value; the gates are evaluated on shares | One party encrypts the circuit, the other evaluates it |
| Communication | Little data, many rounds: they grow with the depth of the circuit | Constant rounds, much data: a fresh circuit for every run |
| In Privadome | PD-MPC (Algorithm 2), with MOTION | The variant of Appendix A1 (Algorithm 3), with EMP |
| Full description | [GMW](topics/12-gmw-protocol.md), [MOTION](topics/01-motion.md) | [EMP and garbled circuits](topics/02-emp-toolkit.md) |

**Oblivious transfer (OT)** (Evans et al., §3.7). The sender holds two messages; the receiver learns the one it chooses; the sender does not learn which. Both families are built on it.

**What "secure" means: the real/ideal paradigm** (Evans et al., §2.3).
- A protocol is secure if whatever an adversary can do in the real execution, it could also do in an ideal world where a trusted party computes the function.
- Proof: a simulator, given only the corrupt party's input and output, produces a view indistinguishable from the real one.

**Adversaries** (Evans et al., §§2.3.2–2.3.3, 7.3; *Privacy-Preserving Computation*, slide 23).
- *Semi-honest* (honest-but-curious): follows the protocol and tries to learn from what it sees.
- *Malicious*: may deviate. Even a perfect protocol cannot stop a party from lying about its own input.
- *Covert*: cheating is caught with some probability.

## 2. How Privadome uses it

- PD-MPC is a two-party computation between the citizen and the regulatory authority (p. 34).
- Only the citizen receives the output: the authority sends its output shares, the citizen does not (p. 34).
- The computation runs over all n drones of the city. If it stopped early for far drones, the number of messages would tell the authority how many drones are near the citizen (pp. 34–35).

## 3. Limitations and open points

- The protection holds against semi-honest parties only, as in MOTION (Braun et al. 2022, §3.4).
- The paper gives no ideal functionality and no simulation proof for PD-MPC ([errata](../analysis/paper-errata.md) A5).
- What the protocol *outputs* is part of what it reveals. PD-MPC outputs intermediate values for every drone ([hypotheses](../analysis/hypotheses.md) H1–H3).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why is PD-MPC run over all drones, not only the nearby ones? | pp. 34–35 |
| Which party learns the output of Algorithm 2? | Algorithm 2, p. 35 |
| Why secret sharing and not garbled circuits? | p. 35; Appendix A1, pp. 44–45 |

## 5. References

`evans2018pragmatic` (§§2.3, 3.1, 3.2, 3.7), `braun2022motion`, `pillai2024privadome`. Course: *Privacy-Preserving Computation*, slides 14, 23, 61–84 (garbled circuits), 87–90 (secret sharing), 147.
