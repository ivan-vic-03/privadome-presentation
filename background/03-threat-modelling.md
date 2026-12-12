# Threat modelling: DFD, trust boundaries, STRIDE, LINDDUN

Slides: [3 DFD](../slides/pages/03-dfd.md), [4 threats on the DFD](../slides/pages/04-threats.md), [5 LINDDUN](../slides/pages/05-linddun.md), [6 STRIDE](../slides/pages/06-stride.md).
Analysis: [`analysis/dfd.md`](../analysis/dfd.md), [`analysis/linddun.md`](../analysis/linddun.md), [`analysis/stride.md`](../analysis/stride.md).

## 1. What it is

Threat modelling asks four questions (*Threat Modeling and Secure Design*, slide 3):
1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Did we do a good job?

**Data flow diagram (DFD)** (*Threat Modeling and Secure Design*, slide 5):

| Element | Meaning | Shape (*Drones*, slide 8) |
|---|---|---|
| External entity | people or systems outside our control | rectangle |
| Process | code that transforms data | rounded box |
| Data store | data at rest | can (cylinder) |
| Data flow | data in motion, with protocol and direction | arrow |
| Trust boundary | where ownership, privilege or trust changes | dashed line |

Rules of thumb: name the data on every flow, and look hardest at flows that cross a trust boundary.

**STRIDE** maps each threat to the property it violates (*Threat Modeling and Secure Design*, slides 9–10):

| Threat | Violated property |
|---|---|
| Spoofing | authentication |
| Tampering | integrity |
| Repudiation | non-repudiation |
| Information disclosure | confidentiality |
| Denial of service | availability |
| Elevation of privilege | authorisation |

Apply it *per element*: processes are exposed to all six; data flows to T, I, D; data stores to T, I, D, and R if they hold logs; external entities to S and R.

**LINDDUN** covers privacy threats in seven categories (*Threat Modeling and Secure Design*, slide 16): Linking, Identifying, Non-repudiation, Detecting, Data disclosure, Unawareness and unintervenability, Non-compliance.
Privacy needs its own model because "what can be learned about people" can leak "even when no property is broken" (*Threat Modeling and Secure Design*, slide 15).
Smart environments add bystanders, "sensed without having agreed", and inference from metadata (*Threat Modeling and Secure Design*, slide 17).

## 2. How Privadome uses it

The paper does not use STRIDE or LINDDUN. Its threat model is stated in prose and is "citizen-centric" (§2, p. 32).
The analysis in this repository applies both methods to an own DFD of the scenario, as the course requires.

## 3. Limitations and open points

- A DFD of the *design* can differ from the *system*: *Threat Modeling and Secure Design*, slide 26 warns that "the model is not the system". The artifact review is an example ([`analysis/artifact-review.md`](../analysis/artifact-review.md)).
- Privadome's privacy strategies, in the terms of *Threat Modeling and Secure Design*, slide 18:
  - *Hide*: MPC for the citizen's location;
  - *Enforce*: attestation and manifests;
  - *Demonstrate*: audit logs;
  - *Inform/Control*: shortlist and reporting.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Which party does Privadome trust, and how much? | §2, p. 32 |
| Which LINDDUN category does PD-MPC target, and which does PD-ROS target? | [`analysis/linddun.md`](../analysis/linddun.md); pp. 31, 38 |
| Which STRIDE threats on the drone are explicitly out of scope? | p. 39; Appendix A3, pp. 47–48 |

## 5. References

Course: *Threat Modeling and Secure Design* (slides 3, 5, 9–10, 15–18, 26), *Drones* (slides 8–9). `pillai2024privadome`.
