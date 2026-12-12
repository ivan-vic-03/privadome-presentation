# Secure multi-party computation: foundations

Slides: [10 PD-MPC](../slides/pages/10-pdmpc-mpc.md), [14 leaks](../slides/pages/14-leaks.md).

## 1. What it is

**Goal.** Secure multi-party computation (MPC) lets parties compute a function of their private inputs and learn only the output.

**Real/ideal paradigm** (Evans et al. 2018, §2.3).
- A protocol is secure if whatever an adversary can do in the real execution, it could also do in an ideal world where a trusted party computes the function.
- Proof: a simulator, given only the corrupt party's input and output, produces a view indistinguishable from the real one.

**Adversaries** (§2.3.2–2.3.3; *Privacy-Preserving Computation*, slide 23).
- *Semi-honest* (honest-but-curious): follows the protocol and tries to learn from its view.
- *Malicious*: may deviate. The ideal functionality still accepts whatever input the corrupt party chooses ("extraction"), so even a perfect protocol lets a party lie about its input.
- *Covert*: cheating is caught with some probability.

**Secret sharing.**
- Additive (arithmetic) sharing over Z_2^ℓ: x = x_0 + x_1 mod 2^ℓ.
- Boolean sharing: the same with XOR, bit by bit.
- Additions are local. Multiplications need interaction.

**Oblivious transfer (OT)** (§3.7). The sender holds two messages; the receiver learns the one it chooses; the sender does not learn which.

**GMW protocol** (§3.2).
- Gates are evaluated on shares.
- AND / multiplication gates need OT or precomputed **multiplication triples** (Beaver 1992; §3.4), with c = a·b.
- To multiply [x] and [y], the parties open d = x − a and e = y − b, then compute locally [z] = [c] + e[x] + d[y] − d·e. These are the same equations as MOTION (Braun et al. 2022, §6.1).
- Rounds grow with the circuit's multiplicative depth.

**Yao's garbled circuits (GC)** (§3.1; *Privacy-Preserving Computation*, slides 61–84).
- The garbler encrypts each gate's truth table under random wire keys.
- The evaluator gets the keys for its own inputs by OT and decrypts one row per gate.
- Constant rounds, but a fresh garbled circuit is needed for every evaluation.

**Oblivious `if` statement** (paper, p. 44).
- The parties do the same work whatever the condition is: dummy statements run when it is false.
- Timing and traffic then do not reveal the condition. The price is a larger circuit.
- Some frameworks offer it (e.g. Obliv-C); EMP does not.

## 2. How Privadome uses it

- PD-MPC is two-party MPC between the citizen and the regulatory authority, in MOTION's arithmetic GMW (pp. 35–36).
- It avoids Boolean sharing, because switching from arithmetic to Boolean is expensive: 104.7 MB against 6.59 MB for n = 1000 (p. 36).
- It runs obliviously over all n drones, so that message counts do not reveal how many drones are nearby (pp. 34–35). Algorithm 2 has no `if` inside the MPC part; the tests are on the phone (lines M13–M15).
- A GC variant with EMP (Algorithm 3, citizen as garbler, regulator as evaluator) is described and rejected. With an oblivious `if` the circuit takes about 685 MB for n = 1000; without it, the regulator learns the number of nearby drones (p. 44).

## 3. Limitations and open points

- The adversary is semi-honest at the MPC layer: MOTION gives passive security only (Braun et al. 2022, §3.4).
- The paper gives no ideal functionality and no simulation proof for PD-MPC ([`analysis/paper-errata.md`](../analysis/paper-errata.md) A5).
- What the protocol *outputs* is part of the functionality. Revealing intermediates (DotP, NormSquare, masked values) widens what a simulator must be given ([`analysis/hypotheses.md`](../analysis/hypotheses.md) H1–H3).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why is PD-MPC run over all drones, not only the nearby ones? | pp. 34–35 |
| Why does the GC variant leak, and how much does it cost? | pp. 35, 44–45, Fig. 7 |
| Which party learns the output of Algorithm 2? | Algorithm 2, p. 35 |

## 5. References

`evans2018pragmatic` (§2.3, §3.1, §3.2, §3.4, §3.7), `braun2022motion`, `pillai2024privadome`. Course: *Privacy-Preserving Computation*, slides 14, 23, 61–84, 87–90, 147.
