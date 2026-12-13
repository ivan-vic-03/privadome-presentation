# MOTION (`[20]`)

Braun, Demmler, Schneider, Tkachenko, *MOTION – A Framework for Mixed-Protocol Multi-Party Computation*, ACM TOPS 25(2), Article 8, 2022.
Cited by Privadome on pp. 35–36 and 44–47.
Read first: [MPC foundations](../04-mpc-foundations.md), [GMW](12-gmw-protocol.md).
Slides: [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md), [12 results](../../slides/pages/12-results.md), [14 leaks](../../slides/pages/14-leaks.md), [15 code and text](../../slides/pages/15-code-and-text.md).

## 1. Overview

MOTION is an open-source C++ framework for secure computation among N ≥ 2 parties.
It is secure against semi-honest parties, even if all but one collude (§§1, 3.4).

No single technique is best for a whole program.
Adding and multiplying is cheap on arithmetic shares; comparing needs the single bits.
A *mixed-protocol* framework lets one program use several representations and convert between them.

## 2. How it works

**Two phases.** The *setup* phase does not need the inputs: it prepares correlated randomness with oblivious transfer, such as multiplication triples.
The *online* phase uses it on the real inputs, and is therefore faster.

**Three representations of a secret value** (§6):

| Representation | How the value is hidden | Cheap | Expensive |
|---|---|---|---|
| Arithmetic GMW | shares that add up to the value modulo 2^ℓ | additions are free; a multiplication takes one round | comparisons are not possible directly |
| Boolean GMW | XOR shares of every bit | XOR and NOT are free | AND gates: rounds grow with the depth |
| BMR | a garbled circuit built by all parties together | constant number of online rounds | heavy setup |

**Conversions** (§7). Going from BMR to Boolean shares is free, and entering arithmetic is cheap.
*Leaving* arithmetic is the expensive direction: each party shares its own share again, bit by bit, and Boolean adder circuits sum them (§§7.5–7.6).

**Real numbers.** MOTION works on integers only (paper, p. 45). See [fixed point in MPC](../06-fixed-point-in-mpc.md).

## 3. Role in Privadome

PD-MPC runs on MOTION with 32-bit integers (pp. 35–36, 46). The whole computation stays in arithmetic shares, and this choice explains its shape:

1. **No comparison inside MPC.** Testing whether a drone is near would need Boolean shares. With n = 1000 drones, the traffic grows from 6.59 MB to 104.7 MB, 15.9 times as much (p. 36).
   Algorithm 2 instead multiplies the difference by positive random masks and lets the phone read the sign (p. 35).
2. **Early termination.** Division, square root and arccos are expensive in MPC. Algorithm 2 stops at the dot product and the squared norms; the phone computes the angle in the clear. One iteration drops from 21.5 MB to 45.1 KB (p. 36).
3. **No Haversine distance** (p. 35): see [Haversine's formula](03-haversine-formula.md).
4. **Two phases against overflow** (Appendix A2): see [fixed point in MPC](../06-fixed-point-in-mpc.md).

Points 1 and 2 save traffic, but reveal intermediate values to the citizen: this is the leak of slide 14 ([hypotheses](../../analysis/hypotheses.md) H1, H2).

In the published code, outputs go to both parties and the masks have the wrong scale, so each party can compute the other's position ([artifact review](../../analysis/artifact-review.md) R4, R5, R16).

## 4. Limitations

- A malicious party can deviate, or feed false coordinates, without being detected.
- MOTION is generic for N parties, while PD-MPC has two: see the [comparison of frameworks](../05-mpc-frameworks.md).
- Its oblivious transfer is of the older, interactive kind; silent OT is discussed but not used (§5.1.4). What it would save: [Silver](../bibliography/04-mpc-and-urban-sensing.md), §1.

## 5. References

`braun2022motion`, `motion-src`, `pillai2024privadome`, `privadome2022code`.
