# Follow-up and related work

Slides: [1 title](../slides/pages/01-title.md), [2 why](../slides/pages/02-why.md), [13 limitations](../slides/pages/13-limitations.md).
Cited bibliography deep dives: [`bibliography/`](bibliography/README.md).

## 1. What it is

### A. Confirmed citing works (live-checked 2026-12-12)

OpenAlex (`W4393952232`, 12 citations / 11 listed), Semantic Scholar (6 PoPETs + 1 arXiv), Crossref reference lists, and full-text PDF checks confirm **9 genuine citing works** (two additional OpenAlex entries — `10.21272/mmi.2024.1-09` and `10.26740/jsm.v9n1.p283-301` — are indexing errors).
Seven of the nine were read in full; two remain unobtained (`[TO VERIFY]`).

| Work | Venue / Year | What the paper does | How it actually cites Privadome (verified in text) |
|---|---|---|---|
| **TriFSS** — Xing, Li, Hao, Chen, Zeng | IEEE ICC 2023, pp. 1585–1590 | 2PC fixed-point evaluation of $\sin(\pi x), \cos(\pi x), \tan(\pi x)$ via Function Secret Sharing + LUTs with a non-colluding trusted dealer (`1.29–1.77 KB` at $\ell=32$; `1–3 ULP` error) | **Brief intro citation** (`[2]`, p. 1585, citing `arXiv:2205.04961`): *"location-based applications like distance measurement [1] and positioning [2]"*. Zero technical discussion or comparison with Privadome |
| **Su et al.** | P2P Netw. Appl. 19:15, 2026 (online Nov 2025) | Lossless, reversible mosaic ("visually meaningful") encryption for UAV image archives using ChaCha20 + SHA-256 + Arnold Cat Map sum-preserving pixel substitution | **Secondary-source slip in intro** (`[6]`, pp. 1–2): cites Privadome solely for *"a survey in the United States found that over 80% of participants expressed concerns about UAVs recording their footage..."* — actually The Zebra's 2020 survey (`covington2020zebra`), not Privadome's own study |
| **TRIDENT** — Alla, Yahia, Loscri | Computers & Security 159, 2025 (`arXiv:2504.06417v2` read) | Real-time tri-modal (audio + video + 2.4 GHz RF) UAV intrusion detection on Jetson Orin Nano (`96.89%` real / `83.26%` high-noise accuracy, `6.09 ms`, `75.27 mJ`) | **Brief intro motivation** (`[41]`, p. 1): *"This rapid advancement has also intensified serious privacy vulnerabilities [41, 54]."* Complementary rogue-drone detection |
| **Tariq, Ahanger, Ahmed** | Frontiers in AI 9:1752124, 2026 | PRISMA systematic review (57 papers, 2015–2025) of deep learning for UAV/swarm cybersecurity and governance | **Governance citation with overstatement** (p. 14 & Table 15 p. 15): claims Privadome proposes privacy domes *"to control UAV cameras"* and align with *"international privacy norms"* — whereas Privadome explicitly rejects disabling cameras (p. 32), audits on-board sanitization post-hoc, and targets region-specific laws |
| **Ahmad et al.** | Artificial Intelligence Review 59:59, 2026 (online Dec 2025) | Broad narrative review (~250 papers) of AI trends, networking, security and privacy in UAVs | **Severe mischaracterization** (§6.1, p. 36): cites `Pillai et al. (2024)` for **differential privacy** (*"introducing controlled noise into datasets before analysis ... personal identities cannot be inferred from AI-generated outputs"*). Privadome uses MPC + TrustZone, never DP (DP appears only once in Privadome §6 p. 41 when summarizing Abidi et al. `[3]`) |
| **Zadorozhnyi et al.** | Marketing and Management of Innovations 15(3), 2024, pp. 110–126 | Digitized IoT cost accounting (`kg-km`, `passenger-km`) for autonomous delivery drones and road vehicles | **Single-sentence literature review with scope drift** (§2, p. 113, ref 31): attributes *"personal and information security of customers ... via unmanned aerial vehicles and autonomous vehicles"* (Privadome targets *bystander citizens* and *delivery drones* only) |
| **Madan et al.** | ITEGAM-JETIA 12(59), 2026, pp. 1000–1016 | High-level descriptive overview of AI flight-path planning and autonomy in drones | **Off-target citation** (§VIII.2, p. 1012, `[34]`): cites Privadome for *"artificial intelligence capabilities ... challenge ... conventional aviation frameworks"*, though Privadome is not an AI-autonomy paper |
| **Dong et al.** | ACM Computing Surveys, 2025 (`10.1145/3763788`) | *Escorting the Confidentiality and Integrity of UAVs: What Exactly Can Trusted Execution Environment Offer?* | **[TO VERIFY]** — confirmed in Crossref reference list; PDF not obtained locally (ACM DL returned HTTP 403) |
| **IGI Global chapter** | 2026 (`10.4018/979-8-3373-5756-0.ch007`) | *Integrating Drones into Manufacturing: Real Time Inspection, Environmental Monitoring, and Quality Assurance* | **[TO VERIFY]** — confirmed in Crossref (cites both arXiv 2022 and PoPETs 2024); PDF not downloadable (publisher paywall) |

### B. Earlier preprint vs. published PoPETs paper (`pillai2022privadome` vs. `pillai2024privadome`)

Comparing `arXiv:2205.04961v1` (10 May 2022, 35p single-column, 91 refs, 6 sections, 2 appendices) with PoPETs 2024(2) (pp. 29–48, 20p two-column, 108 refs, 7 sections, 3 appendices) shows:
- **Unchanged core evaluation**: Algorithms 1, 2, 3, the Zenodo code DOI (`10.5281/zenodo.6442206`), and **all MOTION, EMP GC, and Jetson Xavier NX benchmark numbers are identical** across both versions.
- **Author & title changes**: Title shortened from *"Privadome: Protecting Citizen Privacy from Delivery Drones"* to *"Privadome: Delivery Drones and Citizen Privacy"*; 2nd and 3rd authors swapped (`Gupta, Suresh` → `Suresh, Gupta`) with industry affiliations added.
- **Major additions in PoPETs 2024**:
  1. §1 (p. 30): three-proposition justification for delivery drones, Google Wing / Amazon FAQ quotes (with Footnote 1 noting Amazon later removed the privacy wording), and GDPR/CCPA/India DPDP Bill discussion emphasizing unregistered bystanders.
  2. §2 (pp. 32–33): explicitly rules out regulator–operator collusion and places audio recording out of scope.
  3. §3.4 (pp. 36–37): smartphone battery measurements via Android Battery Historian (`~0.96 mAh/MB`, `~76 mAh/h`, `1.2%/h`).
  4. §4 (pp. 37, 39): TrustZone vulnerability/side-channel caveat (Footnote 3, citing `[23, 78]`) and blurring citations (`[40, 105]`); **TZPC hardware isolation moved out of main §4 into Appendix A3 (p. 48)**.
  5. **New §5 (*Limitations and Improvements*, p. 40)**: scaling past `1000` drones via silent OT (`[29]` Silver) and offline batched querying; citizen-collusion tracking attack mitigated via a trusted proxy issuing ephemeral 1024-bit proxy IDs.
  6. **New Appendix A2 (pp. 45–47)**: fixed-point overflow trade-off (Fig. 9) and two-phase masked re-encoding protocol (Algorithm 4).
  7. §6 (p. 41): added Ding et al. (`[41]`).

### C. Same lab & course lecturer's related work

- **Same IISc lab before Privadome — Privaros** (`beck2020privaros`, ACM CCS 2020): enforces host-airspace policies on ROS2 drones via an AppArmor LSM; analyzed in full in [`bibliography/02-airspace-tee-and-routing.md`](bibliography/02-airspace-tee-and-routing.md).
- **Course lecturer's related work — $t$-PSI drone coordination** (`cornacchia2026tpsi`, PoPETs 2026(4), pp. 290–304; does not cite Privadome, verified across full text and all 53 references):
  - **Problem**: Multi-stakeholder drone swarms collaboratively learn which grid zones (out of $\ell$ discrete zones) were corroborated by at least $t$ drones, hiding individual trajectories, identities, and sub-threshold visits without persistent IDs.
  - **Protocol**: Offline trusted Key-Holder ($\mathsf{KH}$) pre-distributes per-round permuted degree-$(t-1)$ Shamir shares; drones send one-shot anonymous YOSO KEM+AEAD+MAC packets (`113.1 KB`/round at $N=64, L=1000, R=10$; tenths of a second & `~165–195 mJ` on RPi 4/400); a ground Reconstructor ($\mathsf{R}$) searches $t$-subsets via Lagrange interpolation (`1.12 s`/zone at $N=64, t=5$, exploding to `14,959.3 s` at $N=128, t=7$). Semi-honest internal adversaries + active MITM channel security (Theorems 6.1–6.2).

## 2. How Privadome relates

- **Community uptake so far (own analysis)**: None of the 7 read citing works extends, implements, or benchmarks against `Pd-Mpc` or `Pd-Ros`. Three technical papers (`TriFSS`, `Su et al.`, `TRIDENT`) cite Privadome once in their introduction as motivation, and four surveys/reviews introduce inaccuracies (up to misattributing differential privacy in `Ahmad et al.`).
- **TriFSS technical relationship (corrected from earlier conjecture; own analysis)**: While `TriFSS` targets secure trigonometric evaluation, it computes only $\sin, \cos, \tan$ (not $\arccos$, which Privadome moves to the phone on pp. 35–36) and requires a **non-colluding trusted dealer $T$** (unlike `Pd-Mpc`'s dealer-free 2PC).
- **Contrast with `cornacchia2026tpsi` (own analysis)**:
  - *Protected subject*: Privadome protects **bystander citizens** from delivery drones; Cornacchia et al. protect **cooperating drones** from each other and the ground station.
  - *Identity & Remote ID*: Privadome *requires* persistent drone IDs and live Remote ID reporting; Cornacchia et al. enforce one-shot anonymity and explicitly flag Remote ID broadcasts as a threat to their model (§9, p. 302).
  - *Primitives*: Interactive 2PC (MOTION, `6.59 MB`/query at $n=1000$) + ARM TrustZone TEE vs. non-interactive Shamir $t$-PSI + YOSO KEM/AEAD/MAC (`113.1 KB`/round, offline Key-Holder, no TEE).

## 3. Limitations and open points

- Two confirmed citing works remain unread (`[TO VERIFY]`): **Dong et al. (ACM CSUR 2025, `10.1145/3763788`)** — the most likely citing paper to discuss `Pd-Ros` technically given its UAV-TEE survey topic — and the **IGI Global 2026 chapter (`10.4018/979-8-3373-5756-0.ch007`)**, which could not be downloaded.
- dblp could not be queried by script (anti-bot gate); manual verification remains optional.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Have any follow-up papers built directly on `Pd-Mpc` or `Pd-Ros`? | Section 1A above (0 of 7 read citing works; `Dong et al. 2025` still `[TO VERIFY]`) |
| Why doesn't `TriFSS` directly replace `Pd-Mpc`'s early termination? | `xing2023trifss` §I–IV (evaluates $\sin/\cos/\tan$, not $\arccos$, and adds a trusted dealer) |
| What major sections were added between the 2022 arXiv preprint and PoPETs 2024? | Section 1B above (§5 Limitations/Proxy-IDs, Appendix A2 Alg. 4, mobile battery measurements, regulatory framing) |
| How does the lecturer's $t$-PSI paper (`cornacchia2026tpsi`) differ in goal and Remote ID stance? | `cornacchia2026tpsi` §1, §5, §9 (protects drone trajectories via one-shot anonymity; Remote ID is a threat, not an enabler) |

## 5. References

`pillai2024privadome`, `pillai2022privadome`, `beck2020privaros`, `cornacchia2026tpsi`, `xing2023trifss`, `su2026vme`, `alla2025trident`, `tariq2026uavdl`, `ahmad2026drones`, `zadorozhnyi2024accounting`, `madan2026pathplanning`, `dong2025tee`, `igi2026manufacturing`, `covington2020zebra`.
