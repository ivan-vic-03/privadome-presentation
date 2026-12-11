# Follow-up and related work

Slides: [1 title](../slides/pages/01-title.md), [2 why](../slides/pages/02-why.md), [12 limitations](../slides/pages/12-limitations.md).

## 1. What it is

- **Cited-by search** (2026-12-05): OpenAlex lists 12 citations and Semantic Scholar 6. Six citing works are confirmed in their Crossref reference lists (titles as published):
  - Dong et al., *Escorting the Confidentiality and Integrity of UAVs: What Exactly Can Trusted Execution Environment Offer?*, ACM Computing Surveys 2025;
  - Alla et al., *TRIDENT: Tri-modal Real-time Intrusion Detection Engine for New Targets*, Computers & Security 2025;
  - Su et al., *Visually meaningful encryption for UAV image management…*, Peer-to-Peer Networking and Applications 2025;
  - Xing et al., *TriFSS: Secure Trigonometric Function Evaluation via Function Secret Sharing*, IEEE ICC 2023 (cites the arXiv version);
  - Tariq et al., *Systematic review of trends in deep learning for UAV cybersecurity*, Frontiers in AI 2026;
  - Ahmad et al., *Flight into the future…*, Artificial Intelligence Review 2025.
- **Earlier version.** arXiv:2205.04961 (2022), "Privadome: Protecting Citizen Privacy from Delivery Drones".
- **Same group, before Privadome.** Privaros (Beck, Vijeev, Ganapathy, CCS 2020).
- **Course lecturer's related work.** Cornacchia, Lazzeretti, Rigoni, Ventura, "When Drones Meet Privately: Secure Coordination with t-PSI" (PoPETs 2026(4)).
  - Like Privadome, it applies secure computation to drones.
  - It does not cite Privadome (full text searched).

## 2. How Privadome relates

- TriFSS evaluates trigonometric functions in MPC, which PD-MPC avoids. Privadome moves the division, square root and arccos out of MPC to the phone ("early termination", pp. 35–36).
- The TEE survey's title suggests it discusses TEEs such as the one PD-ROS uses; its content was not read.

## 3. Limitations and open points

- Citation databases disagree (12 against 6), and two OpenAlex entries do not cite Privadome at all (indexing errors, [`docs/sources.md`](../docs/sources.md)).
- dblp could not be queried by script; a manual search is still to do.
- The contents of the citing works were not read, only their reference lists checked. Any claim about *what* they do beyond their titles is **[TO VERIFY]**.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Which part of Privadome does TriFSS make cheaper? | pp. 35–36 (early termination); TriFSS title |
| How does the lecturer's t-PSI work differ in goal? | PoPETs 2026(4), abstract |

## 5. References

`pillai2022privadome`, `beck2020privaros`, `xing2023trifss`, `cornacchia2026tpsi`. Citing works and DOIs: [`docs/sources.md`](../docs/sources.md), *Follow-up work*.
