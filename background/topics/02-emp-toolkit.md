# EMP-toolkit (`[95]`)

Standalone guide to **EMP-toolkit** (*Efficient MultiParty computation toolkit*; Wang, Malozemoff, and Katz, 2016; cited by Privadome as `[95]` on pp. 35 and 44–45).
Related repo notes: [`../04-mpc-foundations.md`](../04-mpc-foundations.md), [`../05-mpc-frameworks.md`](../05-mpc-frameworks.md), [`01-motion.md`](01-motion.md).
Slides: [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md), [14 leaks](../../slides/pages/14-leaks.md), [15 code and text](../../slides/pages/15-code-and-text.md).

## 1. Overview and motivation

**EMP-toolkit** is an open-source C++ framework for secure two-party computation (2PC), multi-party computation (MPC), and zero-knowledge proofs created by Xiao Wang, Alex J. Malozemoff, and Jonathan Katz (`wang2016emp`).
Whereas MOTION (`[20]`) centers on mixed-protocol arithmetic and Boolean secret sharing across $N$ parties, EMP-toolkit's flagship 2PC backend (`emp-sh2pc`) is a high-speed implementation of **Yao's Garbled Circuits (GC)** optimized with modern cryptographic techniques.

Garbled circuits solve a complementary problem to secret-sharing protocols like GMW: because the entire Boolean circuit is encrypted by one party (the **garbler**) and evaluated locally by the other party (the **evaluator**), Yao's protocol finishes in a **constant number of communication rounds**, regardless of how deep the circuit is (`evans2018pragmatic`, §3.1).
This makes EMP attractive for high-latency WAN links and for comparison-heavy or floating-point Boolean circuits—precisely the operations that are painful in Arithmetic GMW.
However, garbled circuits pay a steep bandwidth price: every non-free Boolean gate requires sending encrypted ciphertexts over the wire, and a fresh garbled circuit must be generated and transmitted for every evaluation.

## 2. How it works

### Modular library stack

EMP-toolkit is organized as a layered family of C++ repositories (`wang2016emp`):

- **`emp-tool`** provides the core cryptographic primitives (hardware-accelerated AES-NI, pseudorandom generators, hashes, $\text{GF}(2^{128})$ arithmetic), TCP/TLS network channels (`NetIO`), the garbling engine, and high-level secure data types (`Bit`, `Integer`, and IEEE-754 `Float`).
- **`emp-ot`** implements base Oblivious Transfers and fast OT extensions, including IKNP, SoftSpokenOT, and **Ferret** (a silent correlated-OT extension that dramatically reduces OT bandwidth).
- **`emp-sh2pc`** builds **semi-honest two-party garbled circuits** on top of `emp-tool` and `emp-ot`, designating the two roles as `ALICE` (generator/garbler) and `BOB` (evaluator).
- Additional repositories in the ecosystem (not used by Privadome) extend the stack to malicious 2PC (`emp-ag2pc`, authenticated garbling), malicious multi-party computation (`emp-agmpc`), and zero-knowledge proofs (`emp-zk`).

### Garbled-circuit execution and streaming

In `emp-sh2pc`, `ALICE` acts as the garbler and `BOB` acts as the evaluator (`evans2018pragmatic`, §3.1; `wang2016emp`):

```mermaid
sequenceDiagram
  participant G as Garbler (ALICE / Citizen)
  participant E as Evaluator (BOB / Regulator)
  G->>E: Wire labels for ALICE's private inputs
  Note over G,E: Oblivious Transfer (emp-ot) for BOB's input wire labels
  loop Streaming gate by gate
    G->>E: Half-Gate ciphertexts (2 x 128-bit per AND gate, 0 for XOR)
    E->>E: Decrypt active wire label locally
  end
  E->>G: Output wire labels (or reveal<T>(ALICE))
```

1. **Free-XOR and Half-Gates.** Using the Free-XOR optimization, every wire $w$ carries a global secret offset $\Delta$ so that `XOR` and `NOT` gates need **zero** ciphertexts and zero cryptographic calls. Using the **Half-Gates** optimization, every `AND` gate requires transmitting only **two 128-bit ciphertexts (32 bytes)** instead of the textbook four-row garbled truth table (`evans2018pragmatic`, §3.1; `wang2016emp`).
2. **Input transfer via OT.** The garbler sends the wire labels corresponding to its own private inputs directly. For the evaluator's private inputs, the two parties run Oblivious Transfer (`emp-ot`) so the evaluator obtains the wire labels matching its input bits without the garbler learning those bits.
3. **On-the-fly streaming (no upfront circuit materialization).** Crucially, `emp-sh2pc` does **not** compile the entire C++ program into a static circuit file before running. Instead, overloaded operators on `emp::Bit`, `emp::Integer`, and `emp::Float` garble and stream gate tables over the `NetIO` socket **dynamically as C++ execution reaches each operation**.
   This saves memory on huge circuits, but it has a major consequence for control flow.

### Control flow and the absence of an automatic oblivious `if`

Because EMP is a C++ library rather than a dedicated oblivious-execution language like **Obliv-C** (`[108]`, `zahur2015oblivc`), a standard C++ `if (cond)` statement **cannot** branch on a secret `emp::Bit`.
The C++ runtime needs a plaintext `bool` to choose which branch of native machine code to execute.
Programmers therefore face a binary choice:

1. **Data-oblivious multiplexing (`If` / `select`).** Both branches are always evaluated unconditionally, producing garbled wires for every statement in both branches, and a secret multiplexer selects the right output wire afterward (`output = cond.select(false_val, true_val)`). Nothing leaks through timing or traffic, but the garbler must transmit gate tables for **every** iteration and **every** branch, even when the condition is false.
2. **Revealing the branch condition (`.reveal<bool>()`).** If the programmer calls `cond.reveal<bool>()` and uses the plaintext result in a C++ `if`, the program compiles and skips the expensive branch when `cond` is false—streaming gate tables only when the branch is actually taken. That saves bandwidth, but immediately introduces an **implicit information-flow side channel**: both parties' network traffic and execution time reveal how many times (and on which iterations) the branch executed (`pillai2024privadome`, pp. 44–45).

### Native floating-point support (`emp::Float`)

Unlike MOTION (which requires manual fixed-point encoding over $\mathbb{Z}_{2^\ell}$), `emp-tool` ships an IEEE-754 32-bit floating-point type (`emp::Float`) decomposed into Boolean gates.
While convenient for prototyping real-valued geometry, every `Float` addition or multiplication expands into thousands of `AND` gates, each adding 32 bytes of garbled-table traffic.

## 3. Role in Privadome

Privadome does **not** use EMP in its main deployment; instead, it uses `emp-sh2pc` in **§3.2 (p. 35)** and **Appendix A1 (Algorithm 3, pp. 44–45)** as a **garbled-circuit baseline** to justify choosing secret-sharing GMW (MOTION) for PD-MPC.

### Role assignment and why garbled circuits fail the oblivious test

In Algorithm 3 (`pillai2024privadome`, p. 44), Privadome assigns the **citizen as the garbler (`ALICE`)** and the **regulatory authority as the evaluator (`BOB`)**.
The paper's rationale is bandwidth asymmetry: the citizen could hypothetically pre-generate garbled circuits over Wi-Fi and upload them ahead of time, while the live query would pay only the OT cost of the citizen's inputs—whereas reversing the roles would force OT over all $n$ city-wide drones' coordinates on every query (p. 44).
*(Own analysis: this prose description on p. 44 slightly blurs textbook Yao roles—in Yao GC, the **garbler** sends its own input labels directly, while OT transfers the **evaluator's** inputs, which here are the regulator's city-wide drone coordinates!)*

Because garbled circuits work natively on Boolean representations, Algorithm 3 does not suffer from MOTION's `A2B` conversion penalty and can express the vicinity check directly as a Boolean condition (line GC4: `if (LatDiff <= LatVicinity and LongDiff <= LongVicinity)`).
Yet Privadome discovers a fatal bandwidth–privacy dilemma:

- **Oblivious GC (hiding nearby drone count).** Running the full field-of-view math obliviously across all $n = 1{,}000$ drones (or padding both branches of line GC4 with dummy operations) produces a garbled circuit of **`685 MB`** per query—**`105×` larger** than MOTION's `6.59 MB` (pp. 35, 44; noted as N4 in `analysis/paper-errata.md` because the paper describes this as "10–100× larger").
- **Non-oblivious GC (Algorithm 3 as evaluated in Figs. 7–8).** To make EMP finish in seconds, the authors reveal the vicinity predicate on line GC4 and rely on EMP's on-the-fly streaming so that lines GC5–GC8 are garbled and sent *only* for drones that pass the vicinity test (pp. 44–45). Even with only `10` nearby drones out of `n = 1,000`, per-query mobile traffic still reaches **`12.112 MB`** (nearly double MOTION's oblivious `6.59 MB`) and WAN latency reaches **`51.9 ± 6.2 s`** (Figs. 7–8, p. 45). Worse, traffic volume now scales linearly with the number of nearby drones (`5.721 MB` for 1 nearby drone vs. `12.112 MB` for 10 at $n = 1{,}000$), leaking the **citizen's local drone density** to the regulatory authority (pp. 44–45).

### What the published EMP artifact actually does

Own inspection and execution of `PD-MPC/GC-EMP/privadome.cpp` (`privadome2022code`; `analysis/artifact-review.md`, R9–R12, R21) shows that the published EMP code differs significantly from the paper's Algorithm 3:

- It uses `emp::Integer` (32-bit) for the vicinity comparison and `emp::Float` for `Vectorize`, `DotP`, and `NormSquare`, with citizen coordinates parsed via `atoi` (truncating coordinates to whole degrees, ~111 km resolution; R9).
- It computes **sums instead of products** (`x1 + x2` and `x2 + x2`) in `num` and `den_2` (R10). Running the published code for $n = 1{,}000$ transfers **`370.8 MB`**; restoring the missing multiplications raises traffic to **`701.6 MB`**, closely matching the paper's **`685 MB`** oblivious-circuit figure (`scripts/check_artifact.py`, R10).
- It contains **no conditional branch** around lines GC5–GC8: every drone's `nearby`, `num`, `den_1`, and `den_2` are revealed to `ALICE` unconditionally (overwriting scalar variables on each iteration so the final loop uses the last drone's values for all drones; R11, R21). Thus, the non-oblivious conditional implementation measured in Figs. 7–8 was not published in the artifact.

## 4. Limitations and nuances

- **Fresh circuit per query.** Yao garbled circuits cannot safely reuse wire labels across two evaluations with different inputs; every citizen query requires garbling and streaming a brand-new circuit (p. 35).
- **Semi-honest threat model.** `emp-sh2pc` protects only against honest-but-curious parties. Moving to maliciously secure authenticated garbling (`emp-ag2pc`) adds substantial preprocessing cost (as seen in Abidi et al. `[3]`, where malicious EMP preprocessing required hundreds to ~2,000 seconds offline).
- **Implicit-flow leakage when breaking obliviousness.** Revealing a branch condition in EMP immediately exposes loop-execution counts through streamed ciphertext size and timing—a classic implicit information flow (`[36]`, p. 44). Note also that Privadome's p. 44 citation of Abidi et al. `[3]` for a regulator localizing a citizen from drone-density maps does not match the density attack shown in `[3]`, which runs from client to fleet (own analysis; see `background/bibliography/04-mpc-and-urban-sensing.md`).
- **EMP `Float` cost vs. fixed-point.** Using 32-bit IEEE-754 `emp::Float` inside a Boolean garbled circuit avoids fixed-point overflow bugs, but multiplies gate count heavily compared to 32-bit Arithmetic GMW in MOTION.
- **Q&A takeaway.** If asked *why Privadome rejected garbled circuits and EMP*, give the two-pronged trade-off: an **oblivious** EMP circuit costs **`685 MB`** per query for $n = 1{,}000$ (`~105×` MOTION), while a **non-oblivious** EMP circuit still costs **`12.1 MB`** and **`51.9 s`** over 4G with 10 nearby drones *and* leaks the citizen's local drone density through traffic volume (pp. 35, 44–45).

## 5. References

`wang2016emp`, `zahur2015oblivc`, `evans2018pragmatic`, `abidi2022urbansensing`, `pillai2024privadome`, `privadome2022code`.
