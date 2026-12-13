# MPC optimizations and urban-sensing dual privacy

Privadome references: `[3]`, `[29]`, `[35]`, `[75]` (cited on pp. 36, 40, 41, 44; compared with `[20]` MOTION).
Existing overviews: [`../04-mpc-foundations.md`](../04-mpc-foundations.md), [`../05-mpc-frameworks.md`](../05-mpc-frameworks.md), [`../06-fixed-point-in-mpc.md`](../06-fixed-point-in-mpc.md).
Slides: [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md), [12 results](../../slides/pages/12-results.md), [13 limitations](../../slides/pages/13-limitations.md), [14 leaks](../../slides/pages/14-leaks.md).

## 1. What the cited works teach

### A. Dual-privacy urban sensing — Abidi et al. (`[3]`, NDSS 2022)

- **Setting (§I, §IV, pp. 1–2, 4–5)**: Instrumented private fleets (taxis, buses, delivery vehicles) collect city-scale air-pollution readings. Both sides need privacy: the **fleet** wants to hide vehicle locations and fleet density from rivals acting as clients, while the **client** wants to hide query locations (commuter routes, environmental enforcement targets).
- **Three-level design (§V–IX, pp. 5–11)**:
  1. *Level 1 — Gaussian Process Regression (GPR)*: Interpolates mean pollution $\mu_p$ and posterior variance $\sigma_p^2$ over a city grid (`500 m` Porto; `100 m` campus). **Key side-channel (§V-C, Fig. 4)**: $\sigma_p^2$ depends *only* on sensor locations $X$, not pollution values $y$, so publishing $\sigma_p^2$ maps directly exposes fleet trajectories and vehicle density.
  2. *Level 2 — Differentially private public maps*: Adding bounded Laplace noise to $\sigma_p^2$ fails the privacy–utility trade-off — at $\epsilon = 10$ empty regions remain visible, while at $\epsilon = 0.5$ utility collapses on high-variance cities like Delhi (§VI, Figs. 5–6).
  3. *Level 3 — `Prac2PC` (2PC + threshold $\alpha$ + in-circuit DP)*: Client embeds cells of interest ($\upsilon_i = 1$) inside a larger obfuscation rectangle ($n$ cells). Inside 2PC, the circuit enforces $\sum \upsilon_j \ge \alpha$, selects $\mu_p$ and $\sigma_p^2$, evaluates Average / Min-Max (`LogSumExp`) / Count-Range (`Sigmoid`), and injects bounded Laplace noise into the aggregated error $E(y)^2$ to defeat overlapping-query differencing attacks (§VII–VIII).
- **Implementation & numbers (§IX–XI, pp. 11–15)**:
  - `Prac2PC-GC` (EMP-toolkit 32-bit FP Yao GC) **beat `Prac2PC-MP` (ABY B+Y)** in both runtime and bandwidth (because ABY's Arithmetic sharing lacked FP support, forcing costly B-to-Y conversions).
  - Android client (Samsung Galaxy M21, `20–80 ms` ping, Table V p. 12): Average takes **`0.57 s`** ($\upsilon=10$) to **`2.67 s`** ($\upsilon=100$, `10.27%` CPU); Min takes `3.56–31.18 s`; Range takes `6.03–57.5 s` (`0.24%` power at $\upsilon=100$).
  - Malicious 2PC (`Prac2PC-Malicious`, authenticated garbling): online phase `< 1 s` and a few KBs, but preprocessing takes hundreds to `~2,000 s` and MBs (must run offline on Wi-Fi, §X-D).

### B. Silent OT extension and VOLE — Silver (`[29]`, Couteau, Rindal, Raghuraman, CRYPTO 2021, LNCS 12827, pp. 502–534)

- **Core idea (§1.3, §4, §6)**: Instantiates the silent OT extension framework of Boyle et al. (`[BCG+19a]`) and generalizes it to VOLE over larger fields. After a short interactive seed setup with $O(\log m)$ communication (excluding `128` base OTs) generating additive shares of $x \cdot \mathbf{e}$ (for sparse $\mathbf{e} \in \mathbb{F}^n$), the two parties expand seeds **locally offline** via matrix multiplication $\mathbf{e} \cdot G^\intercal$ (pseudorandom under **dual-LPN**, equivalent to primal-LPN with parity-check matrix $H$, $G^\intercal H = 0$) to obtain $m$ correlated OTs ($m_b = m_0 + b\Delta$, $\Delta \in \{0,1\}^{128}$), hashable into random or chosen-message OTs (§7).
- **Structured LDPC code design (`Silver Codes`, §§4–6)**: Replaces `[BCG+19a]`'s slow quasi-cyclic FFT multiplication with rate-$1/2$ structured LDPC matrices $H = [L \mid R]$ ($k = m = n/2$) encoded in strict $O(n)$ time via **$g$-Approximate Lower Triangularization ($g$-ALT)** and the **transposition principle** (§4). Starting from Tillich–Zémor codes (whose degree-2 columns force sub-linear distance $O(n^{1-1/t})$, §6.2), five refinements (`Slv 1`–`Slv 5`, §6.3) eliminate degree-2 columns (odd weight $t \in \{5, 11\}$, gap $g \in \{24, 32\}$), add two weight-1 diagonal bands at offsets `5` and `31` below $R$'s main diagonal, replace random $L$ with $t$ irregularly spaced cyclic diagonals (`~25×` faster $L$-encoding via cache locality), repeat $R$'s diagonal every $p = g$ columns (`24` for $t=5$), and enforce row-regularity (`Slv 5`).
- **Heuristic security methodology (§1.2, §3, §5)**: Explicitly gives up provable reductions to standard assumptions, adopting a **bottom-up symmetric-primitive design philosophy** (§1.2). Casts known LPN/syndrome-decoding attacks into the **linear test framework** (§3.1, Lemma 6: high dual distance $\mathsf{dd}(H) \ge d$ bounds linear-test bias by $e^{-2rd}$). Because computing minimum distance is NP-complete, authors validate the heuristic noisy-impulse estimator against exact Brouwer–Zimmerman ($n \le 160$) for $n \le 4000$ (§5) and extrapolate to $n = 2^{20}$; formally proving Silver's minimum distance is explicitly left open (§6.2).
- **Headline numbers (§1.5, §7; single-thread Intel i7-9750H, 16 GB RAM, localhost, $\kappa=128, \lambda=40$, excluding 128 base OTs; open-source in `libOTe`)**:
  - *Encoding ($n = 2^{20}$)*: `Slv 5` is **`31×` faster** than `[BCG+19a]`'s polynomial multiplication.
  - *Correlated OT ($m = 10^7$)*: **`300 ms`** computation and **`122 KB`** communication — **`37%` less compute (`1.5×` faster) and `~1300×` less communication** than IKNP; **`~4×` faster and `~14×` less communication** (`13×` including setup, §7) than Ferret (`[YWL+20]`); **`19×` faster** (same $O(\log m)$ communication) than `[BCG+19a]`. At `100 Mbps`, at least `50×` faster than IKNP on communication alone (§1.5).
  - *VOLE ($\mathbb{F}_{2^{128}}$, $m = 4 \times 10^7$)*: `4×` faster and `5–8×` less comm than Wolverine (`[WYKW20]`, $\mathbb{F}_{2^{61}-1}$), and `22×` faster / `6200×` less comm than `[OOS17]`.
  - *GMW application remark (§7, "Applications")*: Silver's own authors observe that in GMW circuits ($2|C|$ OTs plus $2|C|$ bits sent for $|C|$ AND gates), once Silver shrinks OT cost, **"the cost of the OTs is like[ly] dominated by the other costs in the GMW protocol, i.e. simply sending the bits."**

### C. Mixed-protocol 2PC — ABY (`[35]`, NDSS 2015) and ABY2.0 (`[75]`, USENIX Security 2021) vs. MOTION (`[20]`, ACM TOPS 2022)

| Dimension | ABY `[35]` (NDSS 2015) | ABY2.0 `[75]` (USENIX Sec 2021) | MOTION `[20]` (ACM TOPS Feb 2022) |
|---|---|---|---|
| **Parties & security** | $N=2$, semi-honest | $N=2$, semi-honest ($\mathbb{Z}_{2^\ell}$, $\ell=64$) | **$N \ge 2$, $t = N-1$**, semi-honest |
| **Sharings** | A (Beaver $\mathbb{Z}_{2^\ell}$ via C-OT, `15×–1,400×` faster than Paillier) / B (GMW) / Y (2PC Yao GC) | A (gate-output masked $\Delta_v = v + \delta_v$) / B (output-masked) / Y (2PC Yao GC) | A ($N$-party GMW + Square Pairs) / B ($N$-party GMW) / **Y ($N$-party BMR)** |
| **Online `MUL` ($N=2$)** | `4ℓ` bits, `1` round | **`2ℓ` bits, `1` round** (same for 3- and 4-input `MULTN`) | `4ℓ` bits, `1` round (`2ℓ` for squaring) |
| **Online dot product ($n$)** | `4nℓ` bits | **`2ℓ` bits (independent of $n$)** | `4nℓ` bits |
| **Conversions ($N=2$)** | `Y2B` free; `B2Y`/`A2Y`/`A2B`/`B2A`/`Y2A` cost `2` online msgs (online OTs) | **No online OTs; `1` online round** for `B2Y`/`A2Y`/`Y2A`/`B2A` + special `PQ`/`PV`/`PQV`; `Y2B` costs `ℓ` bits / `1` round | Shared Bits / Extended Shared Bits; `Y2B` free, `Y2A` `0` online comm, **`A2Y`/`A2B` heavy BMR/ESB setup** |
| **Comparison / `LT`** | Boolean/Yao circuit after conversion | **3 online rounds** (`BitExt` via AND2/3/4 depth-3 PPA) | `A2B` + Boolean circuit |
| **2PC performance** | Biometric A+Y (`n=512, d=4`): `0.19 s` LAN / `3.42 s` WAN, `5.0 MB` (`>20×` less than Y-only, Table VI) | Biometric A+Y: `1.6×` fewer rounds & `2.2×` less online comm than ABY (Table 8); PPML NN inference `716×` LAN / `710.7×` WAN throughput vs. SecureML (Table 3) | **Slower than ABY on two-party CryptoNets**: `7×` LAN / `2×` WAN (§8.2.3), but mixed on biometric matching (Table 7); BMR `25×` slower than Yao GC on SHA-256 WAN (§8.2.2) |

## 2. How Privadome uses and connects to them

- **Where cited**: `[29]` on pp. 36, 40; `[35, 75]` on p. 36; `[3]` on pp. 41, 44.
- **Citation audit of Abidi et al. (`[3]`) (own analysis)**:
  - **p. 41 (Related Work)**: Mostly accurate — correctly identifies the dual-privacy setting and suggests borrowing DP ideas to protect drone fleets from competing operators. Nuance: pure DP maps failed utility in `[3]`, so the working system combined GPR + 2PC threshold $\alpha$ + in-circuit DP on $\sigma_p^2$ only.
  - **p. 44 (Appendix A1) — imprecise**: Privadome argues that a non-oblivious `if` in Algorithm 3 leaks nearby drone count to the regulator, which could use live drone-density maps to localize the querying citizen, citing *"(e.g., see Abidi et al. [3] for such an attack)"*. The threat model of Abidi et al. has both adversaries: a rival client, and a server that wants to learn where the client queries. The density attack they show runs only in the first direction: a **client** uses GPR variance $\sigma_p^2$ maps or overlapping 2PC queries to infer **fleet locations and density**. They do not show a server using density maps to locate a client.
- **Citation audit of Silver (`[29]`) (own analysis)**:
  - Privadome claims Silver *"promise[s] up to 1300× reduction in the amount of live network traffic needed in the OT step [29] via pre-computation"* (p. 40; also p. 36).
  - **Overstated / imprecise**: (1) OT precomputation itself dates to Beaver (1995) and is already in MOTION's setup phase; Silver's novelty is **silent $O(\log m)$-communication correlated OT / VOLE** via structured LDPC codes expanded locally offline from short seeds (§1.3, §7). (2) The `1300×` factor is measured over **$10^7$ correlated OTs** vs. IKNP (excluding 128 base OTs); it does **not** reduce total `Pd-Mpc` live traffic by `1300×` — as Silver §7 itself notes for GMW, once OT traffic shrinks, **the remaining GMW protocol messages (correlation payloads and online reconstructions, `4ℓ` bits per multiplication) dominate communication**. (3) Privadome omits Silver's explicit caveat (§1.2, §5, §6.2) that it abandons provable reductions to standard assumptions and relies on heuristic minimum-distance estimates extrapolated from $n \le 4000$ to $n = 2^{20}$ (with formal distance proofs left open).
- **MOTION instead of ABY (`[35]`) or ABY2.0 (`[75]`) (own analysis)**:
  - Privadome cites `[35, 75]` on p. 36 as future work for efficient mixed Boolean/arithmetic switching, after showing that MOTION's `A2B` switch inflated mobile traffic `15.9×` (`6.59 MB → 104.7 MB` at $n=1000$, p. 36) and forcing Algorithm 2 to drop Boolean comparisons and leak masked `NearbyLat`/`NearbyLong` plus drone IDs.
  - Yet `Pd-Mpc` is purely **2-party**, MOTION is an $N$-party framework that MOTION's own paper shows is slower than 2-party ABY for $N=2$ (§8.2), and **two Privadome co-authors (Patra and Suresh) had already published ABY2.0** (with `2ℓ`-bit dot products and 3-round `LT` comparisons) before Privadome. (Caveat: ABY2.0 still incurs setup communication that would need Wi-Fi precomputation on a phone, and has no off-the-shelf Android build.)

## 3. Limitations, gaps and Q&A takeaways

- **Why didn't Privadome use ABY2.0 right away?** Likely engineering pragmatism (MOTION/MOTION2NX already had fixed-point helpers and clean C++20 serialization), plus ABY2.0's setup communication still has to be paid over Wi-Fi or mobile data. Still, switching from $N$-party MOTION to 2-party ABY2.0 is the most direct path to restoring Boolean proximity checks without the `15.9×` `A2B` penalty.
- **Can Privadome simply bolt on Silver (`[29]`) for `1300×` smaller mobile queries?** No — Silver only shrinks the *setup R-OT* component, not the online GMW messages, and its LDPC assumption is heuristic.
- **How could Privadome protect fleet operators from rivals (p. 41)?** Borrowing from `[3]` (`Prac2PC`) would require obfuscation regions, minimum aggregation thresholds, and in-circuit DP — which conflicts with Privadome's goal of returning *exact individual drone IDs* for per-drone `Pd-Ros` auditing (hence Privadome §5 instead suggests ephemeral 1024-bit proxy IDs via a trusted proxy server).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why is Privadome's p. 44 citation of Abidi et al. (`[3]`) imprecise? | `[3]` §V-C, §VII-A (client infers fleet density from $\sigma_p^2$) vs. Privadome p. 44 (server localizing citizen) |
| Why won't Silver (`[29]`) shrink `Pd-Mpc` live traffic by `1300×`? | `[29]` §1.5, §7 (`1300×` is for $10^7$ correlated OTs vs. IKNP; Silver §7 itself notes remaining GMW bit exchanges then dominate) |
| Which two ABY2.0 (`[75]`) primitives directly target `Pd-Mpc`'s bottlenecks? | `[75]` §5.1 (`2ℓ`-bit dot product independent of $n$) and §5.4 (3-round `LT` comparison) |

## 5. References

`abidi2022urbansensing`, `couteau2021silver`, `demmler2015aby`, `patra2021aby2`, `braun2022motion`, `pillai2024privadome`.
