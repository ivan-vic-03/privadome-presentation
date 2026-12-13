# Background

Short notes on what you need to understand the paper and answer questions on it.
Notes 1 to 13 follow the same template:
1. what it is;
2. how Privadome uses it, with paper pages;
3. limitations;
4. self-check questions;
5. references.

## Reading order

| # | Note | Read it before |
|---|---|---|
| 1 | [Delivery drones and regulation](01-delivery-drones-and-regulation.md) | scenario slide |
| 2 | [Prior work on drone privacy](02-drone-privacy-prior-work.md) | problem slide |
| 3 | [Threat modelling](03-threat-modelling.md) | DFD, LINDDUN and STRIDE slides |
| 4 | [MPC foundations](04-mpc-foundations.md) | PD-MPC slides |
| 5 | [MPC frameworks](05-mpc-frameworks.md) | PD-MPC slides |
| 6 | [Fixed point in MPC](06-fixed-point-in-mpc.md) | slide 15 |
| 7 | [Field-of-view geometry](07-field-of-view-geometry.md) | worked example |
| 8 | [TrustZone and attestation](08-trustzone-and-attestation.md) | PD-ROS slide |
| 9 | [ROS 2 and SROS](09-ros2-and-sros.md) | PD-ROS slide |
| 10 | [Video sanitisation](10-video-sanitisation.md) | limitations slide |
| 11 | [Anonymous communication](11-anonymous-communication.md) | limitations slide |
| 12 | [Data protection law](12-data-protection-law.md) | scenario slide |
| 13 | [Follow-up work](13-follow-up-work.md) | questions |

Also: [glossary](glossary.md), [references.bib](references.bib), [bibliography deep dives](bibliography/README.md) (thematic notes on underlined citations and Section 6 *Related Work*), and [standalone topic guides](topics/README.md) (narrative first-principles guides on 12 core technologies, protocols, formulas, and prior systems).
Every source, with what was checked and when, is in [`docs/sources.md`](../docs/sources.md).

## How PD-MPC and PD-ROS fit together

```mermaid
flowchart LR
  D["Drone with PD-ROS"] -- "Step 1: identity, live location" --> R["Regulatory authority"]
  C["Citizen app"] <-- "Step 2: query in PD-MPC; shortlist of drones" --> R
  C <-- "Step 3: anonymous audit request; signed audit trail" --> D
```

Steps as in Figure 1 (pp. 31–32). Step 3 may run directly or through the regulatory authority, without revealing the citizen's identity (p. 32).

## Editing

- Keep each note short; detail goes to the sources.
- Cite the paper by printed page.
- Add every new source to [`docs/sources.md`](../docs/sources.md) and [`references.bib`](references.bib).
- Mark anything you could not check `[TO VERIFY]`.
- `python3 scripts/check_refs.py` checks keys and links.
