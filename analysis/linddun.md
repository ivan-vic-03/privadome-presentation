# LINDDUN on the scenario

Privacy threats per element of [`dfd.md`](dfd.md), using the seven categories of the course (*Threat Modeling and Secure Design*, slide 16).
Status: **addressed** (the paper's design mitigates it), **partly** (mitigated with a stated limit), **not addressed**.
Slide 4 ([`slides/pages/04-threats.md`](../slides/pages/04-threats.md)) marks the seven starred scenario threats (`★`) on the DFD; slide 5 ([`slides/pages/05-linddun.md`](../slides/pages/05-linddun.md)) lists them together with `DD2`, the new leak introduced by Privadome (slides 13 and 14).

| ID | Category | Element | Threat | Status | Evidence |
|---|---|---|---|---|---|
| L1 ★ | Linking | F5 | The regulator links successive queries of one citizen into a location trace. | partly | Queries are MPC-protected and meant to be anonymous, "e.g., Tor" (p. 39). Tor is neither cited nor evaluated; masked values revealed to both parties bound the protection ([`hypotheses.md`](hypotheses.md) H3). |
| L2 | Linking | D1 | Footage from many drones over time links a bystander's movements. | partly | Downstream apps get sanitised frames; apps that need the raw feed are "exceptional cases after vetting" (p. 38). In the TZPC variant they run in the secure world, "e.g., a navigator" (p. 48). |
| I1 ★ | Identifying | F1 → D1 | Faces in footage identify bystanders. | partly | Box blur in the secure world (p. 39). Blurring gives no formal guarantee (Yang et al. 2022); neural networks defeat it (McPherson et al. 2016). |
| I2 | Identifying | F5 | Network metadata of a query identifies the citizen. | partly | Anonymity "e.g., Tor" (p. 39), asserted, not evaluated. |
| N1 | Non-repudiation | D1 | Time-stamped footage proves that a person was at a place. | partly | Same mitigation as I1. |
| D1 ★ | Detecting | F5 | The regulator learns that a citizen is near some drones from traffic or timing. | addressed (secret sharing) | Computation is oblivious over all n drones (pp. 34–35). The GC variant leaks the number of nearby drones (Algorithm 3, p. 44). |
| DD1 ★ | Data disclosure | F2, D1 | Excessive collection: raw video of bystanders is stored or uploaded. | partly | PD-ROS sanitises for well-intentioned drones (p. 38). Without TZPC, raw frames pass through the normal world (p. 48). Attached cameras are out of scope (p. 33). |
| DD2 | Data disclosure | F5, D2 | Query outputs disclose drone positions and headings, hence the locations of delivery customers. | not addressed | Algorithm 2 reveals DotP and NormSquare for every drone (p. 35; [`hypotheses.md`](hypotheses.md) H1). Ding et al. (2022): broadcast drone trajectories let observers "link customers with their purchases". The paper accepts that the citizen learns the identity of every drone in the vicinity (p. 36) and discusses colluding citizens building a map (p. 40), but not the values sent for drones outside the vicinity. New leak with Privadome (slides 5, 13 and 14). |
| DD3 ★ | Data disclosure | F5 | The citizen's location is disclosed to the regulator. | addressed | Core goal of PD-MPC (p. 31). In the published code the regulator can compute it ([`artifact-review.md`](artifact-review.md) R5). |
| U1 ★ | Unawareness and unintervenability | E1, F1 | Bystanders do not know they are filmed and cannot object. | addressed | Shortlist plus audit trail; drones that cannot prove compliance "can be reported" (p. 32). Only citizens who run the app and query benefit. |
| NC1 ★ | Non-compliance | P6, D1 | The operator breaks its sanitisation or retention promises. | partly | Attestation and signed audit trail for well-intentioned drones (pp. 38–39). Deliberate evasion (rogue drones, attached cameras) is out of scope (p. 33). |
| NC2 | Non-compliance | whole fleet | Systematic monitoring of public areas needs a DPIA under GDPR Art. 35(3)(c). | not addressed | Not discussed. The audit trail can support accountability (Art. 5(2)). |

## Reading the table

- Privadome targets **U** (awareness and a way to object) and **DD1/I1** (sanitisation), and keeps the citizen's location from the regulator (**DD3**).
- Its main new leak is **DD2**: protecting the querying citizen discloses data about drones, and through them about delivery customers.
- **L** and **I** at the network level depend on an anonymity layer that is assumed, not built.
