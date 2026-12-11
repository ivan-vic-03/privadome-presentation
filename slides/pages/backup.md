---
class: deck-backup
backup: true
---

# Backup: what the citizen receives for every drone

| Value, per drone | Masked | Gives the citizen |
|---|---|---|
| Id | no | the full drone roster |
| DotP = D·C | no | with NormSquare: cos φ |
| NormSquare = \|D\|²\|C\|² | no | distance, if speed is known |
| NearbyLat, NearbyLong | × positive factors | the sign (by design) |

Own analysis: 3 queries from chosen locations recover every drone's position and heading (1000 drones, error < 10⁻¹⁰ m).

A chosen threshold turns each query into a sign oracle for all drones: 21 queries give each drone's latitude offset to about 1 cm.

<Cite>Algorithm 2 (p. 35); the text says only nearby identities are revealed (p. 32). scripts/check_leakage.py; analysis/hypotheses.md H1–H2.</Cite>

<!--
- Algorithm 2 output, all n drones
- DotP, NormSquare in clear
- masks keep sign and zero, not OTP
- fake locations: inputs unauthenticated
- anonymous queries: unlinkable probes
- paper: only colluding citizens (p. 40)
-->

---
class: deck-backup
backup: true
---

# Backup: garbled circuits were larger and leaked a count

- Garbled circuit for n = 1000: 685 MB, against about 6.5 MB with secret sharing (p. 35)
- A fresh circuit for every query; constant rounds (Evans et al. 2018, §3.1)
- Non-oblivious `if`: the regulator learns how many drones are near (Algorithm 3, p. 44)
- 51.9 ± 6.2 s for n = 1000 with 10 drones nearby, 4G to Azure US West-Central (Fig. 7, p. 45)

<Cite>The ratio 685 / 6.5 = 105× exceeds the "10–100×" stated on pp. 35, 44 (analysis/paper-errata.md N4).</Cite>

<!--
- EMP-toolkit, citizen garbles
- oblivious if: too costly
- count of nearby drones leaks
- different WAN from Fig. 4
-->

---
class: deck-backup
backup: true
---

# Backup: fixed point trades precision for overflow

| #b fractional bits | p·q | p·q·r |
|---|---|---|
| 4 | 7078 (0.020%) | 632154 (0.021%) |
| 5 | 7075.22 (0.018%) | 631905 (0.018%) |
| 6 | 7076.61 (0.0008%) | overflow |

- p = 79.234, q = r = 89.312, 32-bit integers (Fig. 9, p. 46)
- Fix: decode, re-encode with #b = 9, then #b = 5: 7076.62 and 632031 (p. 47)
- Price: masked intermediates are revealed to both parties (Algorithm 4, lines MFP7, MFP11)

<Cite>All values reproduced by scripts/check_fixed_point.py (round-to-nearest encoding, truncating shift). Mask range limited by 32 bits: analysis/hypotheses.md H3.</Cite>

<!--
- E(x) = x · 2^#b
- product: scale 2^(2#b), shift back
- more bits: precision, earlier overflow
- #b = 6: 2.59e9 > 2^31
- re-encode in clear → masks cannot wrap
-->

---
class: deck-backup
backup: true
---

# Backup: LINDDUN on our DFD

| | Threat | Element | With Privadome |
|---|---|---|---|
| L | queries linked into a trace | query | partly: Tor assumed (p. 39) |
| I | faces identify bystanders | camera, video | partly: box blur (p. 39) |
| D | regulator counts nearby drones | query | addressed: oblivious (pp. 34–35) |
| DD | raw video stored or uploaded | footage | partly: normal world (p. 48) |
| DD | citizen location disclosed | query | addressed: PD-MPC (p. 31) |
| DD | outputs reveal drone positions | query output | not addressed (own analysis) |
| U | bystander unaware, no recourse | bystander | addressed: shortlist, audit (p. 32) |
| NC | operator breaks promises | operator | partly: audit trail (pp. 38–39) |

<Cite>Lesson 11, slide 16. Slide 5 threats plus DD2 (new leak). Full table (with N): analysis/linddun.md.</Cite>

<!--
- slide 5 threats plus DD2
- DD2 = new leak
- NC2: DPIA not discussed
-->

---
class: deck-backup
backup: true
---

# Backup: STRIDE on the drone side

| | Threat | Element | With Privadome |
|---|---|---|---|
| S | old or foreign audit trail | audit flow | partly: signed, time-stamped, no nonce (p. 38) |
| T | normal world changed after attestation | drone apps | partly: TOCTOU, F1 (p. 47) |
| R | operator denies processing | audit trail | addressed: signed manifests (p. 38) |
| I | ROS app bypasses SROS, covert bit | drone apps | not: F2, F3 (pp. 39, 48) |
| D | drone ignores audit requests | audit flow | policy: "can be reported" (p. 32) |
| E | zero-day in kernel, ROS 2, SROS | drone apps | not: assumed away (p. 39) |

<Cite>Lesson 11, slides 9–10; lesson 12, slide 9. Full table: analysis/stride.md.</Cite>

<!--
- STRIDE per element
- T, I, E shown on main slide
-->

---
class: deck-backup
backup: true
---

# Backup: the published code differs from the paper

- MOTION outputs go to all parties by default, and only the regulator's mask is added: the regulator could compute the citizen's coordinates (R4–R5)
- Products of three 16-bit encodings wrap modulo 2³², so the sign test breaks (R1–R2)
- Phase 2 reveals \|D\|² and \|C\|² separately: exact distance to every drone (R7)
- Garbled-circuit variant: sums instead of products; every value revealed to the citizen, for 100 drones (R9–R11)
- PD-ROS demo: every enclave may use every topic, `rt/*` (R14)

<Cite>Code for Privadome, Zenodo DOI 10.5281/zenodo.6442206. Read, not built or run: analysis/artifact-review.md.</Cite>

<!--
- reproducibility gaps, not design flaws
- code measures cost, never decodes outputs
- R5: Out() default kAll
-->

---
class: deck-backup
backup: true
---

# Backup: errata in the paper

- 88% and 83% answer two different survey questions (p. 29)
- GDPR covers any identifiable person, not only "registered end-users" (p. 30; Art. 4(1))
- FAA rule: final, broadcast only, nothing sent to the FAA (p. 31; 86 FR 4393, 4507)
- SROS certificates bind access policies, not application code (p. 38)
- The field-test error is a false negative, not a false positive (p. 37)
- CPU+GPU power: +101.9%, printed +101.8% (Fig. 6c, p. 39)

<Cite>Sources and checks: analysis/paper-errata.md, docs/sources.md.</Cite>

<!--
- none changes the main idea
- FAA: regulator needs network Remote ID or UTM
- EU: network ID to authorities, U-space only (Art. 8)
-->

---
class: deck-backup
backup: true
---

# Backup: measured cost

| Drones in city | 100 | 200 | 500 | 1000 | 2000 | 10000 |
|---|---|---|---|---|---|---|
| MB per query | 0.69 | 1.34 | 3.31 | 6.59 | 13.14 | 65.60 |
| LAN, mean ms | 3.73 | 10.77 | 28.36 | 78.66 | 153.56 | 1281.32 |
| 4G, mean s | 4.52 | 8.84 | 13.36 | 16.33 | 23.82 | 65.89 |
| 4G, s.d. s | 1.29 | 1.59 | 1.96 | 4.09 | 4.06 | 29.02 |

<div style="height: 8px"></div>

| PD-ROS (Xavier NX) | Baseline | With PD-ROS |
|---|---|---|
| Time (250 frames) | 16.643 s | 16.687 s (+0.26%) |
| CPU use | 18.68% | 31.82% (+70.34%) |
| System 5V rail (board) | 4138.58 mW | 4980.73 mW (+20.34%) |
| SoC rail | 1217.15 mW | 1250.11 mW (+2.71%) |
| CPU+GPU rail | 744.22 mW | 1502.87 mW (+101.8%; recomputed +101.9%) |
| `cam2image` launch | 4.78 s | 10.66 s (+123%, p. 40) |

<Cite>Figs. 3, 4 (pp. 36–37): Xavier NX as phone; 4G, Azure US East, RTT 253 ms. Fig. 6c (p. 39), launch p. 40. Energy: 0.96 mAh/MB (p. 36).</Cite>

<!--
- LAN 1 Gbps, RTT 0.22 ms
- 4G upload 1.89–12.96 Mbps
- 5V rail = total board power (+20.34%)
-->
