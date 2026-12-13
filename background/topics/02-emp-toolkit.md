# Garbled circuits and EMP-toolkit (`[95]`)

Wang, Malozemoff, Katz, *EMP-toolkit: Efficient MultiParty computation toolkit*, 2016. Cited by Privadome on pp. 35 and 44–45.
Read first: [MPC foundations](../04-mpc-foundations.md).
Slides: [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md), [14 leaks](../../slides/pages/14-leaks.md).

## 1. Overview

EMP-toolkit is a C++ library for secure computation. Privadome uses one part of it, `emp-sh2pc`: two-party garbled circuits against semi-honest parties.
Garbled circuits are the alternative to secret sharing. The paper uses them as the comparison that justifies its choice.

## 2. How it works

**Yao's garbled circuits** (Evans et al. 2018, §3.1).

```mermaid
sequenceDiagram
  participant G as Garbler
  participant E as Evaluator
  G->>E: Keys for the garbler's own inputs
  Note over G,E: Oblivious transfer gives the evaluator the keys for its inputs
  G->>E: Encrypted table of every gate
  E->>E: Opens one row per gate, learns only keys
  E->>G: Keys of the result, which the garbler can read
```

- The *garbler* gives every wire two random keys, one for 0 and one for 1, and encrypts the truth table of each gate under them. The *evaluator* opens one row per gate and never learns which bit a key stands for.
- The number of rounds is constant, whatever the depth.
- The price is bandwidth. With the usual optimisations XOR is free, but every AND gate costs two ciphertexts of 128 bits. A garbled circuit cannot be used twice: every query needs a new one.

**The problem of `if`.** A C++ `if` cannot branch on a secret. The programmer has two options:

| Option | What happens | Price |
|---|---|---|
| Oblivious `if`: compute both branches, then select in secret | Time and traffic do not depend on the condition | The expensive branch is always paid |
| Reveal the condition and branch on it | EMP sends the gate tables only for the branch that runs | Traffic and time reveal how often the branch ran |

Some systems, such as Obliv-C, offer the oblivious `if` ready to use; EMP does not (p. 44).

## 3. Role in Privadome

Appendix A1 (pp. 44–45) builds the field-of-view test with garbled circuits: Algorithm 3. The citizen is the garbler, the regulatory authority the evaluator.
Garbled circuits work on bits, so the nearness test is a plain comparison (line GC4). The expensive part runs only for near drones, inside an `if`. For n = 1000 drones:

| | Traffic per query | What the authority learns |
|---|---|---|
| PD-MPC (Algorithm 2, MOTION) | 6.59 MB (p. 36) | nothing about the number of near drones |
| Garbled circuit, oblivious | about 685 MB (pp. 35, 44) | nothing about the number of near drones |
| Garbled circuit, not oblivious (Algorithm 3) | 5.721 MB with 1 near drone, 12.112 MB with 10 (Fig. 8, p. 45) | how many drones are near the citizen |

Algorithm 3 takes 51.9 ± 6.2 s over the mobile network with 10 near drones (Fig. 7, p. 45).
So garbled circuits are either private and about 100 times larger, or practical and leaking. The authority could compare the number of near drones with live density maps to estimate where the citizen is (p. 44).

The published program for this variant computes sums where Algorithm 3 needs products, and contains no `if` ([artifact review](../../analysis/artifact-review.md) R10, R11).

## 4. Limitations

- The semi-honest version does not stop a party that deviates.
- The paper chooses the roles so that the live oblivious transfer carries "only the citizen's inputs" (p. 44). In the textbook protocol it carries the inputs of the *evaluator*, here the positions of all drones; the garbler sends the keys of its own inputs directly (Evans et al., §3.1; own analysis).

## 5. References

`wang2016emp`, `zahur2015oblivc`, `evans2018pragmatic`, `pillai2024privadome`, `privadome2022code`.
