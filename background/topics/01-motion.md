# MOTION (`[20]`)

Standalone guide to **MOTION** (*A Framework for Mixed-Protocol Multi-Party Computation*; Braun, Demmler, Schneider, and Tkachenko, ACM TOPS 25(2), Article 8, February 2022; cited by Privadome as `[20]` on pp. 35–36 and 44–47).
Related repo notes: [`../04-mpc-foundations.md`](../04-mpc-foundations.md), [`../05-mpc-frameworks.md`](../05-mpc-frameworks.md), [`../06-fixed-point-in-mpc.md`](../06-fixed-point-in-mpc.md), [`../bibliography/04-mpc-and-urban-sensing.md`](../bibliography/04-mpc-and-urban-sensing.md).
Slides: [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md), [12 results](../../slides/pages/12-results.md), [14 leaks](../../slides/pages/14-leaks.md), [15 code and text](../../slides/pages/15-code-and-text.md).

## 1. Overview and motivation

Secure Multi-Party Computation (MPC) lets $N \ge 2$ mutually distrustful parties evaluate a public function $f(x_1, \dots, x_N)$ on their private inputs so that each party learns only its designated output and nothing else about the other parties' inputs.
In practice, however, no single MPC protocol is best for every part of a real program.
Arithmetic secret sharing evaluates integer additions and multiplications cheaply, Boolean secret sharing suits bitwise operations and shallow logical circuits, and garbled circuits (or their multi-party generalization, BMR) evaluate deep non-linear logic such as integer division or comparisons in a constant number of communication rounds.

Early mixed-protocol frameworks such as ABY (`[35]`) showed that combining protocols inside a single computation yields orders-of-magnitude speedups, but ABY was restricted to two parties ($N = 2$).
Subsequent frameworks such as ABY3, BLAZE, and ASTRA targeted three- or four-party honest-majority settings, while general $N$-party suites like SCALE-MAMBA or MP-SPDZ incurred heavy overhead in the full-threshold setting or lacked efficient multi-party garbled-circuit conversions.
MOTION was designed by the ENCRYPTO group (TU Darmstadt, with collaborators at Aarhus University and University of Hamburg) to provide an open-source, modular C++20 framework for **mixed-protocol MPC with an arbitrary number of parties $N \ge 2$** and **full-threshold passive (semi-honest) security**, meaning security holds even when up to $N - 1$ parties collude, provided they follow the protocol specification (`braun2022motion`, §§1, 3.4, 4).

## 2. How it works

### Security model and split setup/online execution

MOTION operates in the **passive (honest-but-curious)** adversary model with a dishonest majority of up to $t = N - 1$ statically corrupted parties (`braun2022motion`, §3.4).
Parties execute the prescribed protocol steps honestly, but a colluding subset tries to infer the honest party's private inputs from the protocol transcript.
To minimize latency once real inputs become available, MOTION splits computation into two phases: an **input-independent setup phase** that precomputes correlated randomness (oblivious transfers, multiplication triples, square pairs, and shared conversion masks) and an **input-dependent online phase** that consumes that randomness to evaluate the circuit on actual inputs.
MOTION also supports **pipelining**, overlapping setup and online work across independent gates, and uses asynchronous C++ futures/fibers so gates evaluate as soon as their input wires are ready (`braun2022motion`, §4.1).

### Engineering architecture and communication serialization

A distinguishing engineering choice in MOTION is **full communication serialization** (`braun2022motion`, §4.1.1).
Earlier MPC libraries assumed exclusive ownership of raw TCP sockets and depended on strict in-order delivery across synchronous rounds.
In MOTION, every outgoing protocol message is serialized into self-describing packets carrying explicit gate and wire metadata.
This decouples the cryptographic engine from the network transport: MOTION can run over TCP, QUIC, UDP-based reliable transports, RPC layers, or web services without owning raw sockets, and its `OTProvider` exposes a non-blocking, portable C++ API (avoiding x86-only assembly so that the code compiles cleanly on ARM platforms such as smartphones and embedded boards; `braun2022motion`, §8.1.1).

Developers interact with MOTION through layered abstractions (`braun2022motion`, §4.1.3).
At the high level, `ShareWrapper` and typed secure integer wrappers overload standard C++ operators (`+`, `-`, `*`, `&`, `^`) so ordinary C++ code constructs a circuit graph rather than requiring a bespoke domain-specific language.
Single Instruction Multiple Data (SIMD) batching packs vectors of independent values into a single gate node, dramatically reducing memory and per-gate scheduling overhead for parallel workloads such as vector math or batched queries.
At the low level, researchers can directly call oblivious-transfer primitives, insert custom gates, or import hybrid circuits compiled with HyCC.

### The three sharing schemes

MOTION implements three secret-sharing representations and allows a single circuit to mix all three (`braun2022motion`, §6):

```mermaid
flowchart LR
  A["Arithmetic GMW (A)\nAdditive shares mod 2^l\nCheap +, -, *, x^2"]
  B["Boolean GMW (B)\nXOR bit shares\nDepth-dependent AND"]
  Y["OT-based BMR (Y)\nMulti-party garbled circuits\nConstant online rounds"]
  Y -- "Y2B: free (local)" --> B
  Y -- "Y2A: 0 online comm (ESB)" --> A
  B -- "B2A: 1 online round" --> A
  B -- "B2Y: optimized wire mask" --> Y
  A -- "A2Y: 2 online rounds + BMR add" --> Y
  A -- "A2B: via A2Y + Y2B (or log l rounds)" --> B
```

1. **Arithmetic GMW ($\langle x \rangle^A$, §6.1).** An $\ell$-bit value $x \in \mathbb{Z}_{2^\ell}$ (for $\ell \in \{8, 16, 32, 64\}$) is split additively across the $N$ parties so that $x \equiv \sum_{i=1}^N \langle x \rangle_i^A \pmod{2^\ell}$.
   Additions, subtractions, and multiplications by public constants require zero communication.
   Multiplying two shared values $\langle x \rangle^A$ and $\langle y \rangle^A$ uses a precomputed **Arithmetic Multiplication Triple** (Beaver triple) $(\langle a \rangle^A, \langle b \rangle^A, \langle c \rangle^A)$ with $c = a \cdot b \pmod{2^\ell}$: parties open $d = x - a$ and $e = y - b$ in one online round and locally compute $\langle z \rangle^A = \langle c \rangle^A + e \langle x \rangle^A + d \langle y \rangle^A - d \cdot e$.
   For squaring ($\langle x \rangle^A \cdot \langle x \rangle^A$), MOTION introduces **Square Pairs** $(\langle a \rangle^A, \langle c \rangle^A)$ with $c = a^2$, cutting both setup OT cost and online communication in half compared to a general multiplication triple (`braun2022motion`, §§5.3, 6.1).
2. **Boolean GMW ($\langle x \rangle^B$, §6.2).** Each bit is XOR-shared across the $N$ parties ($x = \bigoplus_{i=1}^N \langle x \rangle_i^B$).
   XOR and NOT gates are free; AND gates consume Boolean multiplication triples generated via correlated OT ($\text{C}^\oplus\text{-OT}$) or precomputed correlated OTs directly (which Braun et al. optimize to require one setup round instead of two; §5.1).
   Online round complexity grows linearly with the multiplicative (AND) depth of the Boolean circuit.
3. **OT-based BMR ($\langle x \rangle^Y$, §6.3).** The Beaver–Micali–Rogaway protocol generalizes Yao's garbled circuits to $N$ parties.
   In the setup phase, all parties jointly garble each Boolean gate using symmetric-key primitives and OT extension so that no coalition of $N - 1$ parties can inspect wire values.
   In the online phase, once inputs are shared, every party evaluates the garbled circuit **locally with no further interaction**, yielding constant online round complexity at the price of much larger setup communication than GMW.

### Oblivious transfer and conversions between worlds

All correlated randomness in MOTION's setup phase is built on **Oblivious Transfer (OT) extension** (IKNP with ALSZ optimizations for General OT, Random OT, and additive/XOR Correlated OT; §5.1).
Braun et al. deliberately leave Silent OT (such as Silver `[29]`) as future work (§5.1.4).

Conversions between the three sharing types are central to mixed-protocol performance (`braun2022motion`, §7):

- **Y2B (BMR to Boolean)** is completely free (local) because each BMR wire already carries a public masked bit $\alpha = x \oplus \lambda$ and XOR shares of the mask $\lambda$.
- **Y2A (BMR to Arithmetic)** achieves **zero online communication** using precomputed *Extended Shared Bits* (ESBs): random pairs $(\langle r \rangle^A, \langle r \rangle^Y)$ allow parties to mask $x$ with $r$ in BMR, reconstruct $t = x - r$ locally, and add $\langle r \rangle^A$ back arithmetically (§7.7).
- **B2A (Boolean to Arithmetic)** requires one online round via additive masking with ESBs (§7.4).
- **A2Y and A2B (Arithmetic to BMR/Boolean)** are the heaviest conversions: each party must share its additive share $\langle x \rangle_i^A$ into BMR (or Boolean GMW) and sum all $N$ shares using $N - 1$ Boolean addition circuits (`braun2022motion`, §§7.5–7.6).
  Converting `A2B` either incurs $O(\log \ell)$ online rounds in a depth-optimized Boolean adder or pays the full BMR setup cost of `A2Y` followed by free `Y2B`.

### Fixed-point arithmetic and MOTION2NX

Core MOTION operates strictly over unsigned integers in $\mathbb{Z}_{2^\ell}$ and has no native IEEE-754 floating-point circuits (`pillai2024privadome`, p. 45).
To support real-valued numbers, downstream extensions such as **MOTION2NX** add fixed-point helpers (`fixed_point.h`, `motion2nx-src`): a real number $x$ with $b$ fractional bits is encoded as the integer $E_b(x) = \text{lround}(x \cdot 2^b) \pmod{2^\ell}$.
Multiplying two encoded values yields scale $2^{2b}$, so a truncation (right shift by $b$ bits) is needed to keep the scale invariant and prevent wrap-around overflow in $\mathbb{Z}_{2^\ell}$.
MOTION2NX provides a `truncate_shared` routine to perform this shift on secret shares inside MPC, though programmers must still balance fractional precision ($b$) against integer headroom ($\ell - b$).

### Performance profile in the original paper

For $N = 3$ parties in a full-threshold LAN setting, MOTION achieves `10.4×–17.6×` faster biometric matching than passively secure MP-SPDZ and `190×–586×` faster performance than actively secure SCALE-MAMBA, and sustains 16 AES-128 evaluations per second in WAN using OT-based BMR (`braun2022motion`, §1, §8.2).
Crucially for Privadome, however, Braun et al. also show that **for $N = 2$ parties**, MOTION's $N$-party generality carries overhead relative to specialized 2PC frameworks: on two-party CryptoNets inference, MOTION is `7×` slower on LAN and `2×` slower on WAN than ABY (`[35]`), and its 2-party BMR is `25×` slower than Yao's garbled circuits on SHA-256 over WAN (`braun2022motion`, §§8.2.2–8.2.3). The gap depends on the workload: for biometric matching (Table 7, MOTION with three parties against ABY with two), ABY is from slightly slower to `1.8×` faster on LAN, and MOTION from `2.0×` faster to `1.4×` slower on WAN (§8.2.1).

## 3. Role in Privadome

Privadome implements its core two-party protocol **PD-MPC** (Algorithm 2 and its overflow-mitigated split, Algorithm 4) atop **MOTION** using **MOTION2NX's fixed-point encoding** over 32-bit unsigned integers (`pillai2024privadome`, pp. 35–36, 45–47; `privadome2022code`).
The two parties are the citizen's mobile device (emulated on an NVIDIA Xavier NX because, the authors say, no public MPC framework for Android was available, p. 36; but see `analysis/paper-errata.md`, E9) and the regulatory authority (an Azure cloud server).

Privadome's choice of MOTION shapes almost every design compromise in PD-MPC:

1. **Pure Arithmetic GMW, no Boolean comparisons.** Because MOTION's `A2B` conversion is expensive, evaluating the vicinity check `LatitudeDiff <= LatVicinity` inside Boolean GMW inflated total mobile data for $n = 1{,}000$ drones from **`6.59 MB` to `104.7 MB`** (a `15.9×` increase; p. 36).
   To stay entirely inside Arithmetic GMW, Algorithm 2 replaces the Boolean inequality with a masked arithmetic subtraction `(LatDiff - LatVicinity) * c_mask * r_mask`, reveals the masked result to the citizen, and delegates the sign check (`<= 0`) to the phone in the clear (p. 35).
2. **Early termination for trigonometry.** Because MOTION lacks cheap division, square root, and $\arccos$ circuits, Algorithm 2 terminates early after computing `DotP` and `NormSquare` in Arithmetic GMW and reveals them to the citizen to evaluate $\phi_i = \arccos(\text{DotP}_i / \sqrt{\text{NormSquare}_i})$ locally (pp. 35–36).
3. **Avoiding Haversine.** Computing a single pair's Haversine distance in MOTION required `284` gates and `179.9 KB`, whereas the equirectangular coordinate-difference check uses `6` gates and `0.239 KB` (p. 35).
4. **Two-phase re-encoding for 32-bit overflow.** Because Privadome uses 32-bit MOTION integers ($\ell = 32$) to keep traffic down, chaining multiplications overflows fixed-point headroom (Fig. 9, p. 46).
   Appendix A2 (Algorithm 4, pp. 46–47) splits PD-MPC into two runs: Phase 1 computes masked equirectangular coordinates `X_i + x_alpha_i + x_beta_i` and reveals them to **both** parties so they can decode and re-encode with a smaller `#b` before Phase 2 computes `DotP` and `NormSquare`.
5. **Published artifact behavior (`PD-MPC/GMW-MOTION/`).** Own analysis of `privadome2022code` (`analysis/artifact-review.md`, R1–R8, R16–R20) shows how subtle MOTION API details broke the published prototype:
   - Calling `ShareWrapper::Out()` without an explicit party ID defaults to `kAll` in MOTION (`motion-src`), sending every output to **both** parties instead of only the citizen (R5). Combined with Phase 1 adding only the regulator's mask (R4), the regulator directly recovers the citizen's coordinates.
   - The prototype encodes all inputs with `16` fractional bits and never calls MOTION2NX's `truncate_shared` (R1), so multiplying three 16-bit-scaled values wraps at $2^{48} \bmod 2^{32}$, destroying the vicinity sign (R2), while the mismatched scale of additive masks lets the citizen recover every drone's exact coordinates (R16).
   - Running the published two-phase binaries for $n = 1{,}000$ produces `7.14 MB` regulator-to-citizen traffic and `15.06 MB` bidirectional traffic (`scripts/check_artifact.py`, R20), close to the paper's `6.59 MB` (Fig. 3, p. 36) if Fig. 3 counts one direction.

## 4. Limitations and nuances

- **Semi-honest security only.** MOTION defends solely against passive adversaries (`braun2022motion`, §3.4). A malicious regulatory authority or malicious citizen can deviate arbitrarily from PD-MPC or feed false coordinates without being detected.
- **2PC overhead of an $N$-party framework (own analysis).** PD-MPC is strictly a two-party protocol, yet Privadome chose $N$-party MOTION over specialized 2PC frameworks like ABY (`[35]`) or **ABY2.0 (`[75]`)**—even though two Privadome co-authors (Patra and Suresh) co-authored ABY2.0, which supports `2ℓ`-bit dot products independent of vector length and 3-round `LT` comparisons without MOTION's `15.9×` `A2B` blowup. Privadome mentions `[35, 75]` only as future work (p. 36).
- **OT setup cost and Silver (`[29]`).** MOTION uses IKNP-style OT extension, not Silent OT (`braun2022motion`, §5.1.4). Privadome suggests Silent OT (`[29]`) could cut live OT traffic by `1300×` (p. 40), but even if OT setup shrinks dramatically, online Arithmetic GMW reconstructions (`4ℓ` bits per multiplication) still remain (own analysis; see `background/bibliography/04-mpc-and-urban-sensing.md`).
- **Bibliographic erratum (B1).** Privadome's reference `[20]` (p. 42) cites MOTION as `ACM Transactions on Privacy and Security, 8:8:1–8:35, May 2022`. The actual citation is **Volume 25, Issue 2, Article 8, pp. 8:1–8:35, February 2022**, DOI `10.1145/3490390` (`analysis/paper-errata.md`, B1).
- **Q&A takeaway.** If asked *why Privadome used MOTION instead of garbled circuits*, cite the `100×` circuit-size gap (`6.59 MB` vs. `685 MB` for an oblivious circuit at $n = 1{,}000$, pp. 35, 44). If asked *what MOTION forced Privadome to sacrifice*, cite three concessions: dropping Boolean comparisons (leaking masked vicinity values and drone IDs), early termination (leaking `DotP` and `NormSquare`), and 32-bit fixed-point re-encoding in the clear (Algorithm 4).

## 5. References

`braun2022motion`, `motion-src`, `motion2nx-src`, `demmler2015aby`, `patra2021aby2`, `couteau2021silver`, `evans2018pragmatic`, `pillai2024privadome`, `privadome2022code`.
