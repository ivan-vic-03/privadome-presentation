# Background

What you need to understand the paper and to answer questions on it.

## Where to find what

| Folder | What it holds | Use it |
|---|---|---|
| Short notes (below) | The minimum on each subject, and how Privadome uses it | Before a slide |
| [Topic guides](topics/README.md) | One technology or system in full | To understand how something works |
| [Bibliography notes](bibliography/README.md) | What the cited works say, and whether the paper cites them correctly | For questions on related work |

Every fact has one home; the other notes link to it.
Elsewhere: mistakes in the paper in [`analysis/paper-errata.md`](../analysis/paper-errata.md), faults of the published code in [`analysis/artifact-review.md`](../analysis/artifact-review.md), answers to likely questions in [`analysis/questions.md`](../analysis/questions.md), sources and what was checked in [`docs/sources.md`](../docs/sources.md).
Also: [glossary](glossary.md), [references.bib](references.bib).

## How PD-MPC and PD-ROS fit together

```mermaid
flowchart LR
  D["Drone with PD-ROS"] -- "Step 1: identity, live location" --> R["Regulatory authority"]
  C["Citizen app"] <-- "Step 2: query in PD-MPC; shortlist of drones" --> R
  C <-- "Step 3: anonymous audit request; signed audit trail" --> D
```

Steps as in Figure 1 (pp. 31–32). Step 3 may run directly or through the regulatory authority, without revealing the citizen's identity (p. 32).

## Short notes

| # | Note | Read it before | Then |
|---|---|---|---|
| 1 | [Delivery drones and regulation](01-delivery-drones-and-regulation.md) | scenario slide | |
| 2 | [Prior work on drone privacy](02-drone-privacy-prior-work.md) | problem slide | [Privaros](topics/09-privaros.md), [AliDrone](topics/10-alidrone.md), [Wi-Fly?](topics/11-wifly.md), [Nassi et al.](topics/13-nassi-flicker-and-survey.md) |
| 3 | [Threat modelling](03-threat-modelling.md) | DFD, LINDDUN and STRIDE slides | |
| 4 | [MPC foundations](04-mpc-foundations.md) | PD-MPC slides | [GMW](topics/12-gmw-protocol.md), [garbled circuits](topics/02-emp-toolkit.md) |
| 5 | [MPC frameworks](05-mpc-frameworks.md) | PD-MPC slides | [MOTION](topics/01-motion.md) |
| 6 | [Fixed point in MPC](06-fixed-point-in-mpc.md) | slide 15 | |
| 7 | [Field-of-view geometry](07-field-of-view-geometry.md) | worked example | [Haversine](topics/03-haversine-formula.md) |
| 8 | [PD-ROS: TrustZone, attestation, audit trail](08-trustzone-and-attestation.md) | PD-ROS slide | [Trusty](topics/04-trusty-tee.md), [TZPC](topics/05-arm-tzpc.md) |
| 9 | [ROS 2 and its security](09-ros2-and-sros.md) | PD-ROS slide | [ROS 2](topics/07-ros2.md), [DDS](topics/06-data-distribution-service.md), [SROS](topics/08-sros.md) |
| 10 | [Video sanitisation](10-video-sanitisation.md) | limitations slide | [Does blurring protect people?](bibliography/06-video-degradation-and-obfuscation.md) |
| 11 | [Anonymous communication](11-anonymous-communication.md) | limitations slide | |
| 12 | [Data protection law](12-data-protection-law.md) | scenario slide | |
| 13 | [Follow-up work](13-follow-up-work.md) | questions | |

Each note has the same five parts: what it is; how Privadome uses it, with paper pages; limitations; self-check questions; references.

## Editing

- Before adding something, look for its home; if it exists, link to it.
- Keep each note short; detail goes to the sources.
- Cite the paper by printed page.
- Add every new source to [`docs/sources.md`](../docs/sources.md) and [`references.bib`](references.bib).
- Mark anything you could not check `[TO VERIFY]`.
- `python3 scripts/check_refs.py` checks keys and links.
