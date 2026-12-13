# Host-airspace policy, drone TEEs and delivery-routing privacy

Privadome references: `[16]`, `[41]`, `[60]`, `[61]` (cited on pp. 29, 30, 39, 41, 48).
Existing overviews: [`../02-drone-privacy-prior-work.md`](../02-drone-privacy-prior-work.md), [`../08-trustzone-and-attestation.md`](../08-trustzone-and-attestation.md), [`../09-ros2-and-sros.md`](../09-ros2-and-sros.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works teach

| Ref | System & Paper | Who is protected & from whom | Mechanism | Headline cost / result |
|---|---|---|---|---|
| `[16]` | **Privaros** — Beck, Vijeev, Ganapathy, ACM CCS 2020 (`arXiv:2002.06512v3`) | **Host airspaces** (campuses, apartment complexes) from untrusted Delivery Service Providers (DSPs) operating ROS2 drones | Linux LSM extending AppArmor v2.13 (`1,651` SLOC Linux 4.9) enforcing communication-graph MAC policies (binary hashes, IPC/socket/file labels, outbound IP whitelists) + transparent ROS2 topic redirection through normal-world declassifiers (`BlurFilter`, `ScrubStatus`) + TrustZone boot/IMA attestation + Digital Sky integration | Jetson TX2: DDS latency `+5.9%` to `+34.5%`, CPU `+4.8%` to `+9.1%`, power `-0.2%` to `+12.4%` (Fig. 10, p. 12); `BlurFilter/OpenCV` latency `8.124 → 21.511 ms` (`+164.8%`), power `+8.1%` (Fig. 12). Blocked all 4 attacks where SROS failed (§5.1) |
| `[61]` | **AliDrone** — Liu, Hojjati, Bates, Nahrstedt, IEEE ICDCS 2018, pp. 841–852 | **No-Fly-Zone (NFZ) property owners** from dishonest drone operators forging GPS traces | ARM TrustZone (OP-TEE) PTA reads GPIO GPS (`$GPRMC`) and TA signs `(lat, lon, t)` with `RSASSA-PKCS1-v1_5-SHA1`; normal-world `Adapter` runs adaptive sampling using FAA $v_{\max} = 100\text{ mph}$ reachability ellipses $E(S_1, S_2)$ disjoint from circular NFZs, encrypts PoAs for a **trusted Auditor**, and stores them in **normal local storage** | RPi 3 (car-replayed GPS): Airport `649 → 14` samples (`-97.8%`, Fig. 6); Residential (`94` NFZs) `1` insufficient PoA (dropped GPS fix); 1024-bit RSA CPU `1.567 ± 0.827%`, `3.27 MB` RAM (`0.3%`); **2048-bit RSA failed to keep up at 5 Hz** (Table II, p. 9) |
| `[60]` | **PROTC** — Liu & Srivastava, ACM DroNet 2017, pp. 1–6 | **Drone owner / GCS** protecting actuators and sensors from malicious normal-world Linux apps/rootkits | Moves peripheral MMIO and policy enforcement into OP-TEE kernel space (`Decision Maker` + `Command Executer`); critical app logic runs on a **trusted GCS** and sends public-key encrypted, signed commands through an untrusted drone proxy after human GCS approval | RPi 3 (simulated peripherals, excluding Wi-Fi): direct access `0.34 ms` vs. `AUTH-FULL` `143.15 ms` (`~420×` slowdown; `61.17%` asymmetric crypto, `21.49%` TEE session, `17.34%` world switch/exec; Tables 1–2, p. 5) |
| `[41]` | **Routing with Privacy** — Ding, Berke, Degue, Balakrishnan, Gopalakrishnan, Li, ICRAT 2022, pp. 1–8 | **Delivery customers & vendors** from passive observers correlating public Remote ID broadcasts with purchases | Formalizes customer-vendor linkage risk $\Delta(i, r) = p_{a_i}(v_i \mid r)$ (Alg. 1) for multi-vendor fleets; analyzes order aggregation, capacity $c$ ($\Delta_{\max} \ge \max(1/n, 1/c)$), and decoy vendor stops $n_d$; introduces 3 routing heuristics (`k-l split`, `k-reversal`, `c-stuffing`) trading $\bar{\Delta}$ against wait time $\bar{W}$ | Boston Metro (`n=6`, `20 m/s`, `1 min/stop`, Fig. 7, p. 8): in clustered or hub-and-spoke maps, raising capacity $c$ improves **both** privacy and wait time; in linear maps, `k-reversal` and `c-stuffing` incur heavy backtracking wait times |

### Key technical details worth remembering

- **Privaros (`[16]`) is from the exact same IISc lab (Vinod Ganapathy) as Privadome**:
  - Exposes **four concrete SROS gaps** (§3.2, pp. 5–6): static developer manifests cannot enforce dynamic host policies; SROS cannot stop OS-level bypasses (raw/UNIX sockets, shared memory, pipes, files); SROS filters topic *names* rather than message *types*; SROS binds runtime identity to binary *file path* rather than binary *hash*.
  - Notice `BlurFilter` in Privaros runs in the **normal world** (not inside TrustZone), and Privaros's TrustZone TCB performs only secure boot + boot/IMA attestation, leaving runtime kernel hardening to future work (§3.4).
- **AliDrone (`[61]`)**:
  - Relies on zone owners visually spotting a physical `id_drone` license plate on the drone to report an incident to the Auditor (§III).
  - Explicitly excludes GPS RF spoofing (§III-B, §VII) and notes that a dishonest owner with physical access could swap the external GPIO GPS module for a fake UART signal generator (p. 7).
  - Sketched extensions (§VII-B, pp. 9–10) mention per-sample one-time keys for an honest-but-curious Auditor and 3D ellipsoids, neither evaluated.
- **PROTC (`[60]`)**:
  - Hierarchical permission policy (§5.6.1, pp. 4–5): actuators are *one-for-all* (authorizing one actuator grants all actuators and protected sensors to prevent IMU-starved crashes), whereas sensors are *one-for-one*.
  - Prototypes on RPi 3 with simulated peripherals; does not discuss that RPi 3 silicon lacks hardware TZPC/TZASC peripheral isolation.
- **Ding et al. (`[41]`)**:
  - Applies only to **multi-vendor** fleets with distinct 1-to-1 orders ($c=1$ gives $\Delta_{\max} = \bar{\Delta} = 1$, zero privacy); does not cover single-vendor fleets like Amazon Prime Air, payload heterogeneity, battery limits, or multi-day longitudinal trajectory tracking (§II-B, §VI).

## 2. How Privadome uses and connects to them

- **Where cited**: `[16]` on pp. 39, 41, 48; `[41]` on pp. 29, 30, 41; `[60]` and `[61]` on p. 41.
- **Architectural progression from Privaros (`[16]`) to Privadome**:
  - Privadome advances beyond Privaros in two ways: it protects **individual mobile citizens** anywhere in a city (adding `Pd-Mpc`) rather than static pre-registered host airspaces, and it moves the **trusted sanitizer into ARM TrustZone (Trusty TEE)** (`Pd-Ros`).
  - **Critical trade-off (own analysis)**: In its normal-world prototype (without TZPC), `Pd-Ros` actually **drops Privaros's OS-level LSM/AppArmor MAC enforcement**, relying solely on SROS manifests — and then cites Privaros `[16]` (p. 39, Appendix A3 p. 48) both for the SROS-bypass attack (factor F2: raw sockets / shared memory) and as the defense that would be needed to close it.
- **Two factual inaccuracies in Privadome's description of AliDrone (`[61]`, p. 41) (own analysis)**:
  - Privadome writes: *"AliDrone [61] is tailored to ensure that drones remain on drone lanes during their delivery runes [sic]. It uses trusted hardware to securely store proofs-of-alibi (GPS coordinates of the flight path) that can be used to prove to host airspaces that the drone was in compliance."*
  - **Correction 1**: AliDrone enforces **No-Fly-Zone (NFZ) non-entrance** (circular exclusion zones) and submits proofs to a **trusted third-party Auditor (e.g., FAA)** — *not* "drone lanes" (that is Privaros's `UseDroneLanes` policy) and *not* directly to host airspaces (`[61]` §III–IV).
  - **Correction 2**: AliDrone's TEE only **reads and signs** GPS tuples; the **untrusted normal-world `Adapter`** encrypts and stores the PoAs in **normal local storage** (caching traces in secure memory is only future work in `[61]` §VII-A1b, p. 9).
- **PROTC (`[60]`) contrast**: Privadome's brief p. 41 summary is accurate. The key conceptual contrast is **inverted trust**: PROTC trusts the operator/GCS to protect *drone peripherals* from untrusted apps (at `143 ms`/call), whereas Privadome distrusts the DSP to protect *citizens* (streaming TEE video blur at `+0.26%` time overhead).
- **Ding et al. (`[41]`) tension with Privadome**: Privadome p. 41 accurately calls `[41]` complementary (*customer/vendor purchase privacy* vs. Privadome's *bystander visual privacy*). Own analysis: `[41]` also exposes an **architectural tension** — Privadome relies on Remote ID location feeds (and mentions public compliance/location maps on p. 39), whereas `[41]` proves public Remote ID trajectories leak customer purchases, reinforcing why Privadome §5 (p. 40) needs ephemeral proxy drone IDs to stop crowdsourced tracking maps.

## 3. Limitations, gaps and Q&A takeaways

- **Why NFZ proofs (`AliDrone`) and host policies (`Privaros`) do not solve Privadome's problem**:
  - Delivery drones *must* fly close to homes and over public streets to deliver packages, so NFZ avoidance (`[61]`) cannot protect bystanders on streets or next door to a delivery drop.
  - Host policies (`[16]`) require each property to register policies with a portal (like Digital Sky) and cannot protect a pedestrian walking through the city.
- **Why combining `Pd-Ros` with `Privaros` matters on non-TZPC boards**: Without TZPC peripheral isolation, `Pd-Ros` needs OS-level MAC (like Privaros's LSM) to close factor F2 (apps bypassing SROS via raw sockets or shared memory).
- **TEE crypto bottleneck lesson from `[60]` & `[61]`**: Per-event asymmetric signing in TrustZone is expensive (`143 ms` in PROTC; 2048-bit RSA failed at `5 Hz` in AliDrone), which is why `Pd-Ros` needs batching or symmetric/efficient signing for its audit trail (still unimplemented in Privadome's published artifact).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What did Privadome gain over Privaros (`[16]`), and what OS defense did it leave behind? | `[16]` §3.3; Privadome pp. 38–39, 41, 48 |
| What two things does Privadome p. 41 misstate about AliDrone (`[61]`)? | `[61]` §III–V, §VII-A1b (NFZs to an Auditor, not drone lanes; normal-world storage, not TEE storage) |
| How does PROTC (`[60]`) differ in trust model from `Pd-Ros`? | `[60]` §5.1 (trusts operator/GCS against untrusted apps) vs. Privadome §2 (distrusts DSP) |
| What tension does Ding et al. (`[41]`) reveal for Privadome's Remote ID assumption? | `[41]` §I-A; Privadome §5, p. 40 |

## 5. References

`beck2020privaros`, `liu2018alidrone`, `liu2017protc`, `ding2022routing`, `pillai2024privadome`.
