# Rules for drones, trusted hardware and private routes

Privadome references: `[16]`, `[41]`, `[60]`, `[61]` (pp. 29, 30, 39, 41, 47–48).
Read first: [prior work on drone privacy](../02-drone-privacy-prior-work.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [11 PD-ROS](../../slides/pages/11-pdros.md).

## 1. What the cited works say

| Ref | Work | Protects whom, from whom | Trusted hardware is used to |
|---|---|---|---|
| `[16]` | Privaros, CCS 2020 ([guide](../topics/09-privaros.md)) | a place, from the drone's operator | attest the software to the host |
| `[61]` | AliDrone, ICDCS 2018 ([guide](../topics/10-alidrone.md)) | the owner of a no-fly zone, from the operator | sign GPS positions |
| `[60]` | PROTC, DroNet 2017 | the drone, from malicious software on board | control motors and sensors |
| `[41]` | Ding et al., *Routing with Privacy*, ICRAT 2022 | the customers of deliveries, from people who watch drone positions | not used |
| – | **Privadome** | a person on the ground, from regulator and operator | sanitise the video and sign the audit trail |

**PROTC.** Commands to motors and sensors go through the secure world, which accepts only those the ground station approved. It trusts the operator and distrusts the software. Privadome does the opposite: it distrusts the operator.

**Ding et al.** If drones broadcast their position, an observer can link a vendor to a customer. For example, a drone leaves a pharmacy and lands at a certain house. The authors measure this risk and propose routes that hide the link, for example several orders per flight or extra stops. The price is longer waiting time.

## 2. How Privadome uses them

- Section 6 (p. 41) uses the first three to show what is missing: none tells a person in the street whether a drone filmed them.
- It calls Ding et al. complementary: it protects customers, not bystanders.

**A tension worth knowing** (own analysis). Privadome *needs* live drone positions; Ding et al. show that published positions reveal purchases. This is one more reason to keep the positions at the regulator, and for the proxy identifiers of p. 40. How far these help: [questions](../../analysis/questions.md) Q12.

**Are the citations right?** AliDrone is described inaccurately ([errata](../../analysis/paper-errata.md) E8). The others are correct.

## 3. Limitations

- **Signatures in TrustZone are slow.** In PROTC a fully authenticated command takes 143 ms instead of 0.34 ms; AliDrone could not sign 5 positions per second with a 2048-bit RSA key. An audit trail should therefore sign many entries at once, or use faster signatures such as ECDSA or Ed25519 (own analysis).
- Ding et al. need flights that visit several vendors, for several orders or as decoy stops. With one order per flight and no decoy stop nothing is hidden (§I, Example 4).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Who is trusted in PROTC, and who in Privadome? | `[60]` §5.1; Privadome §2, p. 32 |
| Why are public drone positions a privacy risk for customers? | `[41]` §I |

## 5. References

`beck2020privaros`, `liu2018alidrone`, `liu2017protc`, `ding2022routing`, `pillai2024privadome`.
