# GMW protocol (`[51]`)

Standalone guide to the **Goldreich–Micali–Wigderson (GMW) protocol** (Oded Goldreich, Silvio Micali, and Avi Wigderson, *How to Play Any Mental Game — A Completeness Theorem for Protocols with Honest Majority*, ACM STOC 1987, pp. 218–229; cited by Privadome as `[51]` on p. 34).
Related repo notes: [`../04-mpc-foundations.md`](../04-mpc-foundations.md), [`01-motion.md`](01-motion.md), [`02-emp-toolkit.md`](02-emp-toolkit.md), [`../bibliography/04-mpc-and-urban-sensing.md`](../bibliography/04-mpc-and-urban-sensing.md).
Slides: [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md), [12 results](../../slides/pages/12-results.md), [14 leaks](../../slides/pages/14-leaks.md).

## 1. Overview and motivation

In 1986, Andrew Yao (`[106]`) introduced garbled circuits for secure **two-party** computation.
One year later, Oded Goldreich, Silvio Micali, and Avi Wigderson published **GMW (`[51]`, STOC 1987)**—the foundational **completeness theorem for general multi-party computation (MPC)** (`gmw1987`, pp. 218–229).
Their central question came from game theory and distributed cryptography: given *any* $n$-player probabilistic computation ("Turing-machine game") or interactive game with incomplete information, can the $n$ players execute it themselves without invoking an extra trusted third party, so that every player learns the right outcome and **nothing about anyone else's private inputs beyond what the output itself implies**?

GMW answered affirmatively under standard cryptographic assumptions (the existence of trapdoor permutations) and introduced the paradigm that still underpins modern secret-sharing MPC frameworks like ABY (`[35]`), ABY2.0 (`[75]`), and MOTION (`[20]`): **every wire of the circuit is secret-shared across all parties, linear gates are evaluated locally for free, and non-linear gates are evaluated interactively using Oblivious Transfer (or precomputed multiplication triples).**

## 2. How it works

To understand both the theoretical milestone cited as `[51]` and the protocol actually implemented in Privadome, it is essential to separate (a) what the original 1987 STOC paper proved, and (b) the streamlined Boolean and Arithmetic GMW protocols used in modern MPC libraries.

### The original STOC 1987 paper (`gmw1987`, pp. 218–229)

1. **Formal security definition (§3, pp. 220–221).** GMW defines a secure "Tm-game solver" via three requirements: *Agreement* (all parties output the same string), *Correctness* (the output distribution matches $M(x_1, \dots, x_n)$), and *Privacy*—early simulation-based security requiring a probabilistic polynomial-time simulator $B$ that, given only the corrupted subset $T$'s inputs and the final output $M(x_1, \dots, x_n)$, produces a view computationally indistinguishable from the real protocol transcript.
2. **Passive (semi-honest) adversaries up to $n - 1$ corruptions (§4, pp. 221–225).** Assuming any **trapdoor permutation** $f$ with a hardcore ("random") bit $B_f$, GMW constructs:
   - a general **1-out-of-2 Oblivious Transfer (OT)** protocol (§4.1, pp. 222–223), removing earlier reliance on specific factoring assumptions;
   - a strengthened two-party **Combined Oblivious Transfer (COT)** primitive (§4.2, p. 223) evaluating any two-input gate without revealing intermediate wire values;
   - an $n$-party evaluation protocol tolerating up to $n - 1$ passive adversaries (§4.3, pp. 224–225)—presented in the 1987 extended abstract by compiling Boolean circuits via Barrington's theorem into branching programs over the non-Abelian group $S_5$, splitting each 5-permutation into $n$ random multiplicative factors, and using pairwise COT swaps to compose shared variables.
3. **Malicious (active) adversaries with honest majority $t < n/2$ — the GMW compiler (§5, pp. 225–226).** To defeat parties that deviate arbitrarily or abort mid-protocol, GMW introduces a generic passive-to-active **compiler** requiring an honest majority ($< n/2$ corrupted players):
   - *Engagement protocol:* First, every player distributes its private input via **Verifiable Secret Sharing (VSS)** so that no minority learns anything while any honest majority $> n/2$ can reconstruct the input if the player drops out. Second, the players run multi-party coin flipping to deal every player an encrypted, committed random tape.
   - *Step-by-step zero-knowledge proofs:* Using Goldreich, Micali, and Wigderson's concurrent result that **every NP language has a zero-knowledge proof**, each player proves in zero knowledge that every outgoing message equals what the *passive* protocol would output given its committed input, committed random tape, and public transcript so far.
   - *Abort recovery:* If a cheating party is caught or refuses to continue, the honest majority reconstructs its input and random tape from the VSS shares and completes the computation cleanly—yielding **guaranteed output delivery**.

### Modern secret-sharing GMW in practical MPC (`evans2018pragmatic` §§3.2, 3.4; `braun2022motion` §§6.1–6.2)

Practical MPC frameworks do not use Barrington's $S_5$ branching programs or per-gate NP zero-knowledge proofs.
Instead, "the GMW protocol" in modern literature refers to direct **gate-by-gate evaluation over additive secret shares**—in either its **Boolean** or **Arithmetic** form:

```mermaid
flowchart LR
  In["Private Inputs\nx (Party 1), y (Party 2)"] --> Share["1. Input Sharing\nSplit each wire into random shares\nBoolean: x = x1 XOR x2\nArithmetic: x = x1 + x2 mod 2^l"]
  Share --> Lin["2a. Linear Gates (FREE, 0 rounds)\nBoolean: XOR, NOT\nArithmetic: +, -, const * x"]
  Share --> NonLin["2b. Non-Linear Gates (Interactive)\nBoolean AND: 1-out-of-4 OT or Boolean Beaver triple\nArithmetic MUL: Beaver triple (a, b, c = a*b)\nOpen d = x - a, e = y - b (1 round per depth layer)"]
  Lin --> Rec["3. Output Reconstruction\nSend output wire shares only to designated receiver(s)"]
  NonLin --> Rec
```

- **Boolean GMW ($\mathbb{Z}_2$, `evans2018pragmatic` §3.2).** Every wire bit $v \in \{0, 1\}$ is split across $N$ parties as $v = \bigoplus_{i=1}^N v_i$.
  - `XOR` and `NOT` gates are evaluated **locally** (`(x_i XOR y_i)`), requiring zero communication.
  - Evaluating a two-party `AND` gate on $(x_1 \oplus x_2) \land (y_1 \oplus y_2)$ classically uses **1-out-of-4 OT**: Party 1 picks a random mask bit $r_1$, computes the four possible masked outputs $r_1 \oplus ((x_1 \oplus \alpha) \land (y_1 \oplus \beta))$ for $(\alpha, \beta) \in \{0, 1\}^2$, and Party 2 retrieves the entry matching its shares $(x_2, y_2)$ as its output share $r_2$, ensuring $r_1 \oplus r_2 = x \land y$.
  - In high-throughput frameworks like MOTION (`braun2022motion`, §§5.2.2, 6.2), online 1-out-of-4 OTs are replaced by **precomputed Boolean Beaver triples** generated during the input-independent setup phase via OT extension, reducing online cost to exchanging two masked bits per `AND` gate.
- **Arithmetic GMW ($\mathbb{Z}_{2^\ell}$, `braun2022motion` §6.1; `evans2018pragmatic` §3.4).** Every $\ell$-bit integer $v \in \mathbb{Z}_{2^\ell}$ is split additively as $v \equiv \sum_{i=1}^N v_i \pmod{2^\ell}$.
  - Additions, subtractions, and multiplications by public constants are **local and free**.
  - Multiplying two shared integers $\langle x \rangle^A$ and $\langle y \rangle^A$ consumes a precomputed **Arithmetic Multiplication Triple** (Beaver triple) $(\langle a \rangle^A, \langle b \rangle^A, \langle c \rangle^A)$ with $c \equiv a \cdot b \pmod{2^\ell}$: parties broadcast shares to open $d = x - a$ and $e = y - b$ in one round, then compute $\langle x \cdot y \rangle^A = \langle c \rangle^A + e \langle x \rangle^A + d \langle y \rangle^A - d \cdot e$ locally (with a `2×` cheaper *Square Pair* variant for squaring in MOTION).
- **Round complexity vs. garbled circuits.** Independent multiplications at the same level of the circuit execute in parallel within a single round (SIMD batching), but dependent multiplications require sequential rounds. Thus GMW's round complexity is **proportional to the multiplicative depth** of the circuit—unlike Yao's garbled circuits (`[106]`), which finish in constant rounds at the cost of much larger circuit ciphertexts (`evans2018pragmatic`, §§3.1–3.2).

## 3. Role in Privadome

Privadome cites GMW `[51]` in **§3.2 (p. 34)** when contrasting the two major MPC paradigms—Yao garbled circuits (`[106]`) versus secret-sharing MPC (*"as exemplified by the GMW protocol [51]"*)—to explain the architectural foundation of **PD-MPC**.

1. **Why Privadome chooses Arithmetic GMW (via MOTION) over Garbled Circuits (EMP).** Privadome's field-of-view math (Algorithm 2, p. 35) is **wide and shallow**: it performs the same low-depth arithmetic operations (subtractions, equirectangular scaling, dot product, squared norms, multiplicative masking) in parallel across $n = 100\text{–}10{,}000$ drones. In GMW, all $n$ iterations run in parallel within a tiny multiplicative depth, consuming only **`6.59 MB`** for $n = 1{,}000$ drones—versus **`685 MB`** (`105×` larger) for an oblivious Yao garbled circuit in EMP (pp. 35–36, 44).
2. **One-sided output reconstruction (p. 34).** To prevent the regulatory authority from learning which drones are near the citizen, Privadome notes that in GMW *"only the regulatory authority reveals its wire shares for the output gates to the citizen, but not vice-versa"* (p. 34). *(In the published MOTION artifact, calling `Out()` without an explicit owner accidentally sent shares both ways; `analysis/artifact-review.md`, R5.)*
3. **Why GMW forces oblivious execution across all $n$ drones (pp. 34–35).** Because every GMW multiplication or `AND` gate triggers interactive network traffic, skipping the dot-product computation for distant drones would immediately leak the number of nearby drones via packet counts. Privadome therefore runs Algorithm 2 unconditionally over every drone in the city.
4. **Why Privadome avoids Boolean GMW comparisons (p. 36).** Although GMW supports both arithmetic and Boolean shares, switching from Arithmetic GMW to Boolean GMW (`A2B`) in MOTION to evaluate `LatDiff <= LatVicinity` inflated traffic `15.9×` (`6.59 MB → 104.7 MB`), pushing Privadome to stay purely in Arithmetic GMW with masked subtractions and early termination on the citizen's phone.

## 4. Limitations, nuances, and exam takeaways

- **WAN latency sensitivity.** Because GMW's round complexity grows with multiplicative depth (and setup OT extension adds interactive rounds), GMW is much more sensitive to network round-trip time than constant-round garbled circuits. In Privadome's 4G WAN evaluation (`114 ms` ping to Azure US East), $n = 1{,}000$ drones jump from **`78.66 ms` on LAN to `16.33 ± 4.09 s` on 4G** (Fig. 4, p. 37).
- **Semi-honest only—and why GMW's malicious compiler does not directly rescue 2PC (own analysis).** Privadome uses **passive** Arithmetic GMW (via MOTION), not the actively secure GMW compiler from §5 of `[51]`. Even conceptually, the 1987 compiler's VSS abort-recovery guarantee requires an **honest majority ($t < n/2$)**, which is impossible in a **two-party ($n = 2$)** setting like citizen vs. regulator (where 1 corrupt party is already 50%!). Defending against a malicious regulator or citizen in 2PC therefore requires dishonest-majority malicious 2PC techniques (such as authenticated shares/SPDZ or authenticated garbling) and still cannot prevent a party from lying about its own GPS input or aborting after seeing the output (`evans2018pragmatic`, §2.3.3).
- **Historical vs. modern GMW.** If a professor asks how `[51]` works, be ready to distinguish the two layers cleanly: the **1987 STOC paper** proved general completeness from any trapdoor permutation (OT + Barrington $S_5$ sharing for passive $t < n$, plus VSS + coin-flipping + NP zero-knowledge proofs for malicious $t < n/2$), while **modern GMW in Privadome/MOTION** evaluates arithmetic/Boolean circuits over $\mathbb{Z}_{2^\ell}$ using free linear gates and precomputed Beaver multiplication triples generated by OT extension.
- **Q&A takeaway.** If asked *why GMW fits Privadome better than Yao's garbled circuits*, summarize in one line: Algorithm 2 is **shallow, arithmetic-heavy, and massively parallel across $n$ drones**, which plays directly to Arithmetic GMW's free additions and low bandwidth (`6.59 MB` vs. `685 MB`), while its interactive rounds remain acceptable (`~16 s` over 4G) for periodic background privacy checks.

## 5. References

`gmw1987`, `evans2018pragmatic`, `braun2022motion`, `demmler2015aby`, `patra2021aby2`, `pillai2024privadome`, `privadome2022code`.
