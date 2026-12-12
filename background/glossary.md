# Glossary

Paper pages are the printed pages of PoPETs 2024(2). The last column points to the note that explains the term.

| Term | Meaning | Note |
|---|---|---|
| Arithmetic sharing | A value split into shares that add up to it modulo 2^ℓ | [04](04-mpc-foundations.md) |
| Attestation | Evidence, checked by a verifier, that a device runs the expected software | [08](08-trustzone-and-attestation.md) |
| Audit trail | Time-stamped log in the drone's secure world: manifests and attestation reports, signed on a citizen's query (p. 38) | [08](08-trustzone-and-attestation.md) |
| Beaver (multiplication) triple | Precomputed shares of a, b, c = a·b, used to multiply shared values | [04](04-mpc-foundations.md) |
| Boolean sharing | XOR sharing of bits, used for comparisons | [04](04-mpc-foundations.md) |
| Circuit garbler | The party that builds the garbled circuit: it encrypts the gate tables and sends them to the *evaluator*, who runs them. In Privadome's garbled-circuit variant (Algorithm 3) the citizen is the garbler and the regulatory authority the evaluator (p. 44); the main protocol has no garbler | [04](04-mpc-foundations.md) |
| DFD | Data flow diagram: external entities, processes, data stores, flows, trust boundaries | [03](03-threat-modelling.md) |
| Dot product | D·C = X_D X_C + Y_D Y_C = \|D\| \|C\| cos φ: links the drone's heading D and the citizen's position C to the angle φ. Algorithm 2 computes it in MPC for every drone (line M7, p. 35); Algorithm 3 only for drones in the vicinity (p. 44) | [07](07-field-of-view-geometry.md) |
| DotP, NormSquare | Dot product D·C and squared norms revealed by Algorithm 2 to compute the angle φ outside MPC (p. 35) | [06](06-fixed-point-in-mpc.md) |
| DSP | Third-party delivery service fleet operator that runs drones for e-commerce companies (p. 32) | [01](01-delivery-drones-and-regulation.md) |
| Early termination | Revealing intermediate values so that division, square root and arccos run in the clear (pp. 35–36) | [04](04-mpc-foundations.md) |
| Enclave (SROS2) | Directory of six security files that gives ROS 2 nodes an identity and permissions | [09](09-ros2-and-sros.md) |
| Equirectangular projection | x = R(λ − λ0) cos φ1, y = Rφ: maps nearby coordinates to a plane | [07](07-field-of-view-geometry.md) |
| Fixed point, #b | Real x stored as the integer x·2^#b; #b fractional bits | [06](06-fixed-point-in-mpc.md) |
| FPV | First-person view: the live video link from a drone to its operator | [02](02-drone-privacy-prior-work.md) |
| Garbled circuit (GC) | Yao's constant-round 2PC: encrypted gate tables, keys by OT | [04](04-mpc-foundations.md) |
| GMW | Secret-sharing MPC that evaluates gates on shares; rounds grow with depth | [04](04-mpc-foundations.md) |
| Honest-but-curious | Semi-honest: follows the protocol, tries to learn from what it sees | [04](04-mpc-foundations.md) |
| LatVicinity, LongVicinity | Citizen's thresholds on latitude and longitude differences, replacing the vicinity radius in MPC (p. 35) | [07](07-field-of-view-geometry.md) |
| LINDDUN | Privacy threat categories: Linking, Identifying, Non-repudiation, Detecting, Data disclosure, Unawareness and unintervenability, Non-compliance | [03](03-threat-modelling.md) |
| Manifest | List of the topics an application publishes and subscribes to; in SROS2, the signed `permissions.xml` | [09](09-ros2-and-sros.md) |
| MOTION | Mixed-protocol MPC framework (N parties, passive security) used by PD-MPC | [05](05-mpc-frameworks.md) |
| Normal / secure world | The two TrustZone execution worlds; the secure world is isolated from the normal one | [08](08-trustzone-and-attestation.md) |
| Oblivious `if` statement | A conditional that does the same work whether it is true or false, with dummy statements, so that timing and traffic do not reveal the condition. Too costly with garbled circuits: about 685 MB for n = 1000 (p. 44) | [04](04-mpc-foundations.md) |
| Oblivious transfer (OT) | The receiver gets one of two messages; the sender does not learn which | [04](04-mpc-foundations.md) |
| PD-MPC | Privadome's 2PC between citizen and regulatory authority that shortlists drones that may have filmed the citizen | [04](04-mpc-foundations.md) |
| PD-ROS | Privadome's TrustZone-based tools that redirect the camera feed to a trusted sanitizer and keep an audit trail | [08](08-trustzone-and-attestation.md) |
| Real/ideal paradigm | Security definition: the real protocol leaks no more than a trusted party computing the function | [04](04-mpc-foundations.md) |
| Remote ID | Drone identification by broadcast or network, required by the FAA rule (broadcast only) | [01](01-delivery-drones-and-regulation.md) |
| Sanitizer-FE | ROS 2 application that alone subscribes to `VideoFeed` and publishes to `PrivVideoFeed` (p. 38) | [08](08-trustzone-and-attestation.md) |
| SMC | Secure Monitor Call: the instruction that switches between TrustZone worlds | [08](08-trustzone-and-attestation.md) |
| SROS / SROS2 | Security for ROS 1 (TLS, X.509 policies, AppArmor) and ROS 2 (DDS-Security enclaves) | [09](09-ros2-and-sros.md) |
| STRIDE | Security threat classes: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege | [03](03-threat-modelling.md) |
| TEE | Trusted execution environment, e.g. Trusty on TrustZone | [08](08-trustzone-and-attestation.md) |
| TOCTOU | Time of check to time of use: state changes between attestation and use | [08](08-trustzone-and-attestation.md) |
| Tor | Low-latency onion-routing anonymity network | [11](11-anonymous-communication.md) |
| Trust boundary | Where ownership, privilege or trust changes in a DFD | [03](03-threat-modelling.md) |
| TZPC | TrustZone Protection Controller: assigns peripherals to the secure or normal world | [08](08-trustzone-and-attestation.md) |
| Vicinity radius | Radius around the citizen within which drones are checked (p. 31) | [07](07-field-of-view-geometry.md) |
| θ, φ | Half angle of view of the camera, and angle between the drone's heading and the citizen (p. 33) | [07](07-field-of-view-geometry.md) |
