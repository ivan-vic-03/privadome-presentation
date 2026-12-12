# AliDrone (`[61]`)

Standalone guide to **AliDrone** (*Enabling Trustworthy Proof-of-Alibi for Commercial Drone Compliance*; Tianyuan Liu, Avesta Hojjati, Adam Bates, and Klara Nahrstedt, IEEE ICDCS 2018, pp. 841–852; cited by Privadome as `[61]` on p. 41).
Related repo notes: [`../02-drone-privacy-prior-work.md`](../02-drone-privacy-prior-work.md), [`../bibliography/02-airspace-tee-and-routing.md`](../bibliography/02-airspace-tee-and-routing.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. Overview and motivation

As commercial drones proliferate, property owners, airports, and restricted sites want assurance that drones stay out of **No-Fly Zones (NFZs)**—circular exclusion regions around sensitive properties—without needing expensive ground radar or visual tracking networks everywhere (`liu2018alidrone`, §§I, III).
A dishonest drone operator (for example, a delivery company taking a shortcut over private yards or an amateur trying to film a restricted estate) could simply turn off logging or submit fabricated GPS flight logs after the fact.

**AliDrone** (UIUC, ICDCS 2018) turns the compliance burden around: instead of forcing property owners to catch trespassers, it equips drones with a **Trusted Execution Environment (ARM TrustZone / OP-TEE)** that cryptographically signs genuine hardware GPS readings during flight to generate a **Proof-of-Alibi (PoA)** (`liu2018alidrone`, §§I, IV).
After landing, the drone operator submits the encrypted PoA to a **trusted third-party Auditor** (such as the FAA).
Using a kinematic reachability bound based on the drone's legal maximum speed, the Auditor mathematically verifies that it was **physically impossible** for the drone to have entered any registered NFZ between consecutive signed GPS samples—while keeping the operator's flight path private from zone owners and minimizing battery/CPU cost via adaptive sampling.

## 2. How it works

### System entities and protocol workflow (§§III–IV, pp. 843–845)

AliDrone involves three parties—**Zone Owners**, **Drone Operators**, and a trusted **Auditor** running the AliDrone Server—interacting across five stages:

1. **Drone registration (Step 0).** Each drone carries a TEE-protected signing key pair $(T^-, T^+)$ and an operator signing key pair $(D^-, D^+)$. At registration, the Auditor records $(\text{id}_{\text{drone}}, D^+, T^+)$ and issues a physical **`id_drone` identifier** (analogous to a license plate) that must remain visibly mounted on the drone so a property owner can report a suspected violation (`liu2018alidrone`, §IV-B, p. 844).
2. **Zone registration (Step 1).** A Zone Owner proves property ownership and registers a circular NFZ $z = (\text{lat}, \text{lon}, r)$, receiving $\text{id}_{\text{zone}}$.
3. **Zone query and response (Steps 2–3).** Before takeoff, the Drone Operator sends a signed rectangular bounding box for its planned flight to the Auditor and receives the list $Z = \{z_1, \dots, z_m\}$ of all NFZs inside that area so the drone can route around them.
4. **In-flight Proof-of-Alibi generation and post-flight submission (Step 4).** During the flight, the drone generates signed GPS samples $(S_i, \text{Sig}(S_i, T^-))$, encrypts them with the Auditor's public key, and saves them to **normal local storage** (avoiding continuous cellular upload to save battery; §IV-B p. 844). After landing, the operator uploads the PoA to the Auditor, which checks NFZ compliance and retains PoAs for several days in case a Zone Owner files a complaint citing `id_drone`.

### Kinematic reachability ellipses and adaptive sampling (§IV-C, pp. 844–846)

A single GPS fix proves where the drone was at one instant, but not where it flew *between* two consecutive fixes $S_1 = (x_1, y_1, t_1)$ and $S_2 = (x_2, y_2, t_2)$.
AliDrone exploits the FAA's statutory maximum commercial drone speed of **$v_{\max} = 100\text{ mph}$** (`liu2018alidrone`, §IV-C1, p. 844).
Any point $(x, y)$ reachable by the drone between $t_1$ and $t_2$ must satisfy $d_1 + d_2 \le v_{\max}(t_2 - t_1)$, which geometrically defines an **ellipse $E(S_1, S_2)$ with foci at $(x_1, y_1)$ and $(x_2, y_2)$**:

$$E(S_1, S_2) = \left\{(x, y) \;\middle|\; \sqrt{(x - x_1)^2 + (y - y_1)^2} + \sqrt{(x - x_2)^2 + (y - y_2)^2} \le v_{\max}(t_2 - t_1)\right\}$$

The PoA is **sufficient** for the entire flight if and only if every consecutive ellipse is completely disjoint from every NFZ $z \in Z$:

$$E(S_i, S_{i+1}) \cap \bigcup_{z \in Z} z = \emptyset \qquad \forall\, i < n$$

Signing every GPS fix at the receiver's maximum `5 Hz` rate is too costly in ARM TrustZone (world switches plus RSA signing).
AliDrone therefore runs an **Adaptive Sampling** algorithm (Algorithm 1, p. 846) in the Normal world: far away from any NFZ, the drone skips TEE signing because the reachability ellipse can grow wide without touching any NFZ; as the drone approaches the nearest NFZ boundary (at distances $D_1, D_2$ from the circle boundary), once the next GPS step $\Delta t = 1/R$ would violate $D_1 + D_2 \ge v_{\max}(t_2 - t_1)$, the Normal world triggers `GetGPSAuth()` just in time so the ellipse stays tangent to—but disjoint from—the NFZ:

$$t_2 - t_1 \le \frac{D_1 + D_2}{v_{\max}} < (t_2 - t_1) + \frac{2}{R}$$

### Three-component TrustZone (OP-TEE) client architecture (§IV-C2, §V, pp. 845–847)

```mermaid
flowchart LR
  GPS["GPIO GPS Receiver\n(NMEA $GPRMC, up to 5 Hz)"] --> PTA["GPS Driver (OP-TEE PTA)\nSecure-world kernel space\nReads & parses raw GPS"]
  PTA --> TA["GPS Sampler (OP-TEE TA)\nSecure-world user space\nSigns (lat, lon, t) with T-"]
  Adapter["Adapter Daemon (Normal World)\nRuns Adaptive Sampling Alg. 1,\nencrypts PoAs, stores in normal local storage"] -- "GetGPSAuth()" --> TA
  TA -- "(S_i, Sig(S_i, T-))" --> Adapter
  Adapter -- "Post-flight upload" --> Auditor["Trusted Auditor\n(AliDrone Server)"]
```

- **GPS Driver (Secure-world kernel space / OP-TEE Pseudo-TA):** reads raw NMEA `$GPRMC` frames directly from the GPIO pins and parses `(lat, lon, timestamp)`.
- **GPS Sampler (Secure-world user space / OP-TEE TA):** exposes `GetGPSAuth()`, obtains the parsed GPS reading from the PTA, and signs it with the TEE-protected private key $T^-$ (`RSASSA-PKCS1-v1_5-SHA1`).
- **Adapter (Normal-world Linux daemon):** reads normal GPS updates at rate $R$, executes Algorithm 1 to decide *when* a signed proof is needed, encrypts received PoAs with the Auditor's public key, and persists them in **normal local storage** (if a dishonest operator tampers with the Adapter or deletes samples, the resulting PoA becomes *insufficient* when checked by the Auditor).

### Evaluation on Raspberry Pi 3 (§VI, pp. 847–849)

Liu et al. prototyped AliDrone on a **Raspberry Pi 3** running OP-TEE with car-replayed GPS traces (`liu2018alidrone`, §VI, Table II & Fig. 6):
- **Adaptive sampling compression:** On an airport-boundary route, adaptive sampling slashed required signed samples from **`649` (at fixed 1 Hz) down to `14`** (**`-97.8%`**, Fig. 6). On a dense residential route with `94` circular NFZs, adaptive sampling produced `1` insufficient PoA gap caused by a transient dropped GPS fix.
- **TEE cryptographic bottleneck (Table II, p. 849):** At fixed `5 Hz`, **`1024`-bit RSA** consumed **`1.567 ± 0.827%` CPU** and `3.27 MB` (`0.3%`) RAM—but **`2048`-bit RSA failed to keep up at `5 Hz`** due to TrustZone signing latency! (Note that 1024-bit RSA + SHA-1 is cryptographically obsolete today.)

## 3. Role in Privadome

Privadome discusses AliDrone in **Section 6 (*Related Work*, p. 41)** as a TEE-based compliance system for drones, contrasting it with Privadome's citizen-centric focus: because delivery drones *must* fly over streets and close to homes to drop off packages, proving non-entrance into NFZs cannot protect bystanders in public or residential areas where delivery drones are legally allowed to fly.

### Two factual inaccuracies in Privadome's summary of AliDrone (own analysis)

Privadome (p. 41) writes:
> *"AliDrone [61] is tailored to ensure that drones remain on drone lanes during their delivery runes [sic]. It uses trusted hardware to securely store proofs-of-alibi (GPS coordinates of the flight path) that can be used to prove to host airspaces that the drone was in compliance."*

Direct verification against `liu2018alidrone` (`docs/local/paper-references/61-alidrone.pdf`) reveals **two substantive misstatements** (in addition to the minor typo "runes" for "runs"):

1. **NFZs to a trusted Auditor, not "drone lanes" to host airspaces.** AliDrone proves **non-entrance into circular No-Fly Zones (NFZs)** and submits encrypted PoAs to a **trusted third-party Auditor (e.g., FAA)** (`liu2018alidrone`, §§III–IV)—it does *not* enforce "drone lanes" (that is Privaros's `UseDroneLanes` policy `[16]`) and does *not* hand flight-path proofs directly to host airspaces (doing so would reveal operator routes to property owners).
2. **Normal-world storage, not TEE secure storage.** AliDrone's TEE only **reads and signs** GPS tuples. The untrusted Normal-world `Adapter` encrypts each PoA and stores it in **normal local storage** (`liu2018alidrone`, §IV-C2, Fig. 4). Caching traces in secure memory is mentioned strictly as unimplemented future work in §VII-A1b (p. 849).

## 4. Limitations, nuances, and exam takeaways

- **Physical GPS spoofing and UART tampering.** AliDrone explicitly excludes RF GPS spoofing (§III-B, §VII) and acknowledges (p. 847) that a dishonest drone owner with physical access could unplug the external GPIO GPS module and attach a fake UART signal generator feeding forged `$GPRMC` strings straight into the Secure world.
- **No camera or sensor privacy inside permitted airspace.** AliDrone only proves *where the drone was not*. It provides zero visibility into whether a drone legally flying outside an NFZ (or delivering next door) recorded bystanders with its camera or sanitized the video.
- **Visual `id_drone` bottleneck.** Triggering an investigation still assumes a Zone Owner physically spotted the drone and read its visual `id_drone` plate—impractical at high altitudes or at night.
- **Signing-throughput lesson for Privadome.** AliDrone's empirical finding that 2048-bit RSA inside TrustZone could not sustain even `5 Hz` signing on a Raspberry Pi 3 highlights a real engineering constraint for Privadome's **PD-ROS audit logger** (still unimplemented in `privadome2022code`, R23): signing high-frequency manifests or per-frame compliance events in TrustZone requires batching, hash chains, or faster primitives (e.g., ECDSA/Ed25519) rather than naive per-event RSA.
- **Q&A takeaway.** If asked *how AliDrone compares to Privadome*, explain that AliDrone uses OP-TEE to sign GPS coordinates and prove via $100\text{ mph}$ reachability ellipses to a trusted Auditor that a drone stayed **outside circular No-Fly Zones**—whereas Privadome protects **bystanders inside areas where delivery drones must fly** by combining private FoV discovery (`PD-MPC`) with TEE-enforced video sanitization (`PD-ROS`). If appropriate, you can also note Privadome's p. 41 slip attributing "drone lanes" and TEE storage to AliDrone.

## 5. References

`liu2018alidrone`, `beck2020privaros`, `liu2017protc`, `pillai2024privadome`.
