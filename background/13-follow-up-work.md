# Follow-up and related work

Slides: [1 title](../slides/pages/01-title.md), [2 why](../slides/pages/02-why.md), [13 limitations](../slides/pages/13-limitations.md).

## 1. What it is

### A. Who cites Privadome

Search of 2026-12-12 in OpenAlex, Semantic Scholar and Crossref, checked in the full texts: **nine works cite Privadome**.
Two more entries in OpenAlex (`10.21272/mmi.2024.1-09`, `10.26740/jsm.v9n1.p283-301`) are indexing errors.
Seven of the nine were read in full. **None extends, implements or measures PD-MPC or PD-ROS.**

| Work | What it is about | How it cites Privadome |
|---|---|---|
| **TriFSS** (Xing et al., IEEE ICC 2023) | Secure evaluation of sin, cos and tan by two parties with a trusted dealer | One line of motivation (p. 1585) |
| **Su et al.** (P2P Netw. Appl. 2026) | Reversible image encryption for drone photos | Credits Privadome with the US survey on drone footage, which is by The Zebra |
| **TRIDENT** (Alla et al., Computers & Security 2025) | Detects intruding drones from sound, video and radio | One line of motivation (p. 1) |
| **Tariq et al.** (Frontiers in AI 2026) | Review of deep learning for drone security | Says it proposes "to control UAV cameras"; it does not disable cameras |
| **Ahmad et al.** (Artificial Intelligence Review 2026) | Review of AI for drones | Credits it with differential privacy, which it does not use |
| **Zadorozhnyi et al.** (Marketing and Management of Innovations 2024) | Cost accounting for autonomous delivery | One sentence of literature review (p. 113) |
| **Madan et al.** (ITEGAM-JETIA 2026) | Overview of AI flight-path planning | Cites it for AI capabilities that challenge aviation rules, which is not its topic (p. 1012) |
| **Dong et al.** (ACM Computing Surveys 2025, `10.1145/3763788`) | What trusted execution can offer to drones | **[TO VERIFY]**: not obtained. The most likely to discuss PD-ROS |
| **IGI Global chapter** (2026, `10.4018/979-8-3373-5756-0.ch007`) | Drones in manufacturing | **[TO VERIFY]**: not obtained |

**Could TriFSS bring the angle test back into MPC?** Not directly (own analysis). It computes sin, cos and tan, not the arccos that Privadome moves to the phone, and it needs a trusted dealer that PD-MPC does not have.

### B. From the preprint (arXiv, May 2022) to PoPETs 2024

The algorithms 1–3, the code and all the measurements of PD-MPC and PD-ROS are the same. The published version adds:
- §1: why delivery drones, and the discussion of GDPR, CCPA and the Indian law (p. 30);
- §2: no collusion between regulator and operators; audio out of scope (pp. 32–33);
- §3.4: battery measurements (pp. 36–37);
- §5: scaling beyond 1000 drones, and proxy identifiers against colluding citizens (p. 40);
- Appendix A2: overflow and Algorithm 4 (pp. 45–47).

The TZPC design moved from §4 to Appendix A3 (p. 48).

### C. Related work from the same laboratory and from the lecturer

- **Privaros** (2020), from the same group at IISc: [guide](topics/09-privaros.md).
- **t-PSI for drones** (Cornacchia, Lazzeretti, Rigoni, Ventura, PoPETs 2026(4), 290–304). Cooperating drones learn which zones at least t of them have visited, without revealing who went where.
  - An offline Key-Holder gives each drone Shamir shares. Each drone sends one anonymous message per round. A ground station recombines any t shares and recovers only the zones seen by at least t drones.
  - It does not cite Privadome.

## 2. How Privadome relates

The comparison with t-PSI, point by point, is in [questions](../analysis/questions.md) Q17. In one line: Privadome protects people from drones, t-PSI protects drones from each other.

## 3. Limitations and open points

- The two works marked [TO VERIFY] may change this conclusion: so far, nobody has built on Privadome.
- dblp could not be queried by script.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Has anyone built on PD-MPC or PD-ROS? | Section 1A |
| What did the published version add to the preprint? | Section 1B |

## 5. References

`pillai2024privadome`, `pillai2022privadome`, `beck2020privaros`, `cornacchia2026tpsi`, `xing2023trifss`, `su2026vme`, `alla2025trident`, `tariq2026uavdl`, `ahmad2026drones`, `zadorozhnyi2024accounting`, `madan2026pathplanning`, `dong2025tee`, `igi2026manufacturing`, `covington2020zebra`.
