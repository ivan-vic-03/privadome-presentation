# Host-airspace policy, drone TEEs and delivery-routing privacy

Privadome references: `[16]`, `[41]`, `[60]`, `[61]` (cited on pp. 29, 30, 39, 41, 48).
Existing overviews: [`../02-drone-privacy-prior-work.md`](../02-drone-privacy-prior-work.md), [`../08-trustzone-and-attestation.md`](../08-trustzone-and-attestation.md), [`../09-ros2-and-sros.md`](../09-ros2-and-sros.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works teach

| Ref | System & Paper | Who is protected & from whom | Mechanism | Headline cost / result |
|---|---|---|---|---|
| `[16]` | **Privaros** — Beck, Vijeev, Ganapathy, ACM CCS 2020 | **Host airspaces** (campuses, apartment complexes) from untrusted Delivery Service Providers (DSPs) operating ROS2 drones | Linux security module based on AppArmor that enforces the host's communication policy; blur in the normal world | Blocked all 4 attacks where SROS failed (§5.1). Full guide: [Privaros](../topics/09-privaros.md) |
| `[61]` | **AliDrone** — Liu, Hojjati, Bates, Nahrstedt, IEEE ICDCS 2018 | **No-Fly-Zone (NFZ) property owners** from dishonest drone operators forging GPS traces | The TEE signs GPS samples; a trusted auditor checks that the drone could not have entered a zone | `649 → 14` signed samples on the airport route; 2048-bit RSA too slow at 5 Hz. Full guide: [AliDrone](../topics/10-alidrone.md) |
| `[60]` | **PROTC** — Liu & Srivastava, ACM DroNet 2017, pp. 1–6 | **Drone owner / GCS** protecting actuators and sensors from malicious normal-world Linux apps/rootkits | Moves peripheral MMIO and policy enforcement into OP-TEE kernel space (`Decision Maker` + `Command Executer`); critical app logic runs on a **trusted GCS** and sends public-key encrypted, signed commands through an untrusted drone proxy after human GCS approval | RPi 3 (simulated peripherals, excluding Wi-Fi): direct access `0.34 ms` vs. `AUTH-FULL` `143.15 ms` (`~420×` slowdown; `61.17%` asymmetric crypto, `21.49%` TEE session, `17.34%` world switch/exec; Tables 1–2, p. 5) |
| `[41]` | **Routing with Privacy** — Ding, Berke, Degue, Balakrishnan, Gopalakrishnan, Li, ICRAT 2022, pp. 1–8 | **Delivery customers & vendors** from passive observers correlating public Remote ID broadcasts with purchases | Formalizes customer-vendor linkage risk $\Delta(i, r) = p_{a_i}(v_i \mid r)$ (Alg. 1) for multi-vendor fleets; analyzes order aggregation, capacity $c$ ($\Delta_{\max} \ge \max(1/n, 1/c)$), and decoy vendor stops $n_d$; introduces 3 routing heuristics (`k-l split`, `k-reversal`, `c-stuffing`) trading $\bar{\Delta}$ against wait time $\bar{W}$ | Boston Metro (`n=6`, `20 m/s`, `1 min/stop`, Fig. 7, p. 8): in clustered or hub-and-spoke maps, raising capacity $c$ improves **both** privacy and wait time; in linear maps, `k-reversal` and `c-stuffing` incur heavy backtracking wait times |

### Key technical details worth remembering

- **PROTC (`[60]`)**:
  - Hierarchical permission policy (§5.6.1, pp. 4–5): actuators are *one-for-all* (authorizing one actuator grants all actuators and protected sensors to prevent IMU-starved crashes), whereas sensors are *one-for-one*.
  - Prototypes on RPi 3 with simulated peripherals; does not discuss that RPi 3 silicon lacks hardware TZPC/TZASC peripheral isolation.
- **Ding et al. (`[41]`)**:
  - Applies only to **multi-vendor** fleets with distinct 1-to-1 orders ($c=1$ gives $\Delta_{\max} = \bar{\Delta} = 1$, zero privacy); does not cover single-vendor fleets like Amazon Prime Air, payload heterogeneity, battery limits, or multi-day longitudinal trajectory tracking (§II-B, §VI).

## 2. How Privadome uses and connects to them

- **Where cited**: `[16]` on pp. 39, 41, 48; `[41]` on pp. 29, 30, 41; `[60]` and `[61]` on p. 41.
- **Privaros (`[16]`) and Privadome** come from the same IISc lab (Vinod Ganapathy). Privadome adds the citizen's query and moves the sanitizer into the secure world. Its prototype drops Privaros's OS-level access control, the defence it then cites against factor F2 (own analysis; comparison table in the [Privaros guide](../topics/09-privaros.md), §3).
- **AliDrone (`[61]`) is misdescribed on p. 41** in two points: it proves to a trusted auditor that the drone stayed out of no-fly zones, not on "drone lanes"; and it keeps the proofs in normal storage, not in the TEE ([AliDrone guide](../topics/10-alidrone.md), §3; [errata](../../analysis/paper-errata.md) E8).
- **PROTC (`[60]`) contrast**: Privadome's brief p. 41 summary is accurate. The key conceptual contrast is **inverted trust**: PROTC trusts the operator/GCS to protect *drone peripherals* from untrusted apps (at `143 ms`/call), whereas Privadome distrusts the DSP to protect *citizens* (streaming TEE video blur at `+0.26%` time overhead).
- **Ding et al. (`[41]`) tension with Privadome**: Privadome p. 41 accurately calls `[41]` complementary (*customer/vendor purchase privacy* vs. Privadome's *bystander visual privacy*). Own analysis: `[41]` also exposes an **architectural tension** — Privadome relies on Remote ID location feeds (and mentions public compliance/location maps on p. 39), whereas `[41]` proves public Remote ID trajectories leak customer purchases, reinforcing why Privadome §5 (p. 40) needs ephemeral proxy drone IDs to stop crowdsourced tracking maps.

## 3. Limitations, gaps and Q&A takeaways

- **Why NFZ proofs (`AliDrone`) and host policies (`Privaros`) do not solve Privadome's problem**:
  - Delivery drones *must* fly close to homes and over public streets to deliver packages, so NFZ avoidance (`[61]`) cannot protect bystanders on streets or next door to a delivery drop.
  - Host policies (`[16]`) require each property to register policies with a portal (like Digital Sky) and cannot protect a pedestrian walking through the city.
- **TEE crypto bottleneck lesson from `[60]` & `[61]`**: Per-event asymmetric signing in TrustZone is expensive (`143 ms` in PROTC; 2048-bit RSA failed at `5 Hz` in AliDrone), which is why `Pd-Ros` needs batching, hash chains or faster signatures (ECDSA, Ed25519) for its audit trail (own analysis; still unimplemented in Privadome's published artifact).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What did Privadome gain over Privaros (`[16]`), and what OS defense did it leave behind? | `[16]` §3.3; Privadome pp. 38–39, 41, 48 |
| What two things does Privadome p. 41 misstate about AliDrone (`[61]`)? | `[61]` §III–V, §VII-A1b (NFZs to an Auditor, not drone lanes; normal-world storage, not TEE storage) |
| How does PROTC (`[60]`) differ in trust model from `Pd-Ros`? | `[60]` §5.1 (trusts operator/GCS against untrusted apps) vs. Privadome §2 (distrusts DSP) |
| What tension does Ding et al. (`[41]`) reveal for Privadome's Remote ID assumption? | `[41]` §I-A; Privadome §5, p. 40 |

## 5. References

`beck2020privaros`, `liu2018alidrone`, `liu2017protc`, `ding2022routing`, `pillai2024privadome`.
