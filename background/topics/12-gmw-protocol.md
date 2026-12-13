# GMW protocol (`[51]`)

Goldreich, Micali, Wigderson, *How to Play Any Mental Game*, ACM STOC 1987, pp. 218–229. Cited by Privadome on p. 34.
Read first: [MPC foundations](../04-mpc-foundations.md).
Slides: [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md), [12 results](../../slides/pages/12-results.md), [14 leaks](../../slides/pages/14-leaks.md).

## 1. Overview

GMW is the origin of MPC by secret sharing. The 1987 paper proves that any function can be computed securely "with any number of passive adversaries or with < n/2 malicious adversaries". Passive means semi-honest.
Today "the GMW protocol" means something simpler: evaluating a circuit gate by gate on shares. This is what [MOTION](01-motion.md), and so PD-MPC, does.

## 2. How it works

```mermaid
flowchart LR
  In["Private inputs"] --> Share["1. Split every input\ninto random shares"]
  Share --> Lin["2a. Additions (XOR)\nlocal, no messages"]
  Share --> NonLin["2b. Multiplications (AND)\none round of messages per layer"]
  Lin --> Rec["3. Send the output shares\nto whoever may learn the result"]
  NonLin --> Rec
```

**Two versions.** In *Boolean* GMW every bit is split with XOR. In *arithmetic* GMW every number is split into shares that add up to it modulo 2^ℓ. One share alone is random and reveals nothing.

**Additions are free.** Each party adds its own shares.

**Multiplications need help**: a *multiplication triple*, or Beaver triple: shares of random a and b and of c = a·b, prepared in advance (Evans et al. 2018, §3.4).
1. To multiply x and y, the parties open d = x − a and e = y − b. Both look random, because a and b are.
2. Each computes its share of the product: [xy] = [c] + e[x] + d[y] − d·e, where one party alone subtracts d·e.

**A small example, modulo 16** (own example, checked by `scripts/check_numbers.py`). Take x = 3, y = 5 and the triple a = 7, b = 2, c = 14.
Then d = 3 − 7 = −4 ≡ 12 and e = 5 − 2 = 3.
The result is c + e·x + d·y − d·e = 14 + 9 + 60 − 36 = 47 ≡ 15, which is 3 · 5.

**Rounds.** Independent multiplications share one round. Dependent ones wait for each other, so the number of rounds grows with the multiplicative depth of the circuit.

## 3. Role in Privadome

- **The computation fits the protocol.** The field-of-view math is the same short formula for every drone: wide and shallow. All n copies run in parallel, with few rounds.
- **Only the citizen learns the output.** The authority sends its output shares to the citizen, "but not vice-versa" (p. 34).
- **All drones must be processed.** Every multiplication sends messages. Skipping a far drone would change their number, and reveal how many drones are near (pp. 34–35).

## 4. Limitations

- Rounds cost time on a slow network: with n = 1000, the query takes 78.66 ms on LAN and 16.33 s on 4G (Fig. 4, p. 37).
- PD-MPC uses the semi-honest version. The 1987 protection against malicious parties needs an honest majority, which cannot exist with two parties when one is corrupt.

## 5. References

`gmw1987`, `evans2018pragmatic`, `braun2022motion`, `pillai2024privadome`.
