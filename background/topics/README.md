# Standalone topic guides

Complete, narrative guides explaining twelve core technologies, protocols, algorithms, standards, and prior systems referenced in *Privadome: Delivery Drones and Citizen Privacy* (Pillai et al., PoPETs 2024(2), pp. 29–48).
Unlike the concise bullet summaries in [`../README.md`](../README.md) or the multi-paper syntheses in [`../bibliography/README.md`](../bibliography/README.md), each file here treats a single topic from first principles, explains how Privadome uses or contrasts with it (including published-artifact findings where applicable), and records its limitations and nuances.

## Index

| # | Topic | Privadome ref(s) | Paper pages | Primary focus |
|---|---|---|---|---|
| 1 | [MOTION](01-motion.md) | `[20]` | pp. 35–36, 44–47 | Full-threshold mixed-protocol MPC framework (`A`/`B`/`Y` sharings, serialization, MOTION2NX fixed point, why PD-MPC stays in Arithmetic GMW) |
| 2 | [EMP-toolkit](02-emp-toolkit.md) | `[95]` | pp. 35, 44–45 | Yao garbled-circuit 2PC backend (`emp-sh2pc`, Half-Gates, streaming, lack of oblivious `if`, Algorithm 3 baseline & traffic side channel) |
| 3 | [Haversine's formula](03-haversine-formula.md) | `[87]` *(not `[51]`)* | p. 35 | Great-circle spherical distance avoiding short-distance cancellation, comparison with Vincenty `[94]` & equirectangular `Vectorize`, why PD-MPC drops it |
| 4 | [Trusty TEE](04-trusty-tee.md) | `[52]` (with `[58]`) | pp. 38–39 | AOSP Little-Kernel TrustZone OS on NVIDIA Jetson Xavier NX (EL3 ATF, TIPC, `hwkey-agent`, PD-ROS sanitizer/logger design vs. artifact) |
| 5 | [ARM TrustZone Protection Controller (TZPC)](05-arm-tzpc.md) | `[11]` (with `[10, 59]`) | p. 48 | PrimeCell BP147 (`TZPCDECPROT`, `TZPCR0SIZE`), AMBA AXI/APB `NS` enforcement, how hardware camera isolation eliminates factors F1 and F2 |
| 6 | [Data Distribution Service (DDS)](06-data-distribution-service.md) | `[33, 56]` | p. 38 | OMG DDS 1.4 DCPS model, RTPS decentralized discovery, RxO QoS policies, and DDS Security 1.1 SPI plugins underlying ROS 2 |
| 7 | [ROS 2](07-ros2.md) | `[83]` | pp. 30, 38–40 | Layered robotics middleware (`rclcpp`/`rcl`/`rmw`/DDS), computation graph, composable shared-library nodes (`libimagetools.so`), PD-ROS pipeline |
| 8 | [SROS and SROS2](08-sros.md) | `[9, 97, 98, 99]` | pp. 38–39, 47–48 | Evolution from SROS1 (TLS/AppArmor) and ComArmor/Keymint to SROS2 DDS-Security enclaves, erratum E6 (no code binding), and factor F2 |
| 9 | [Privaros](09-privaros.md) | `[16]` | pp. 39, 41, 48 | IISc predecessor enforcing host-airspace privacy policies via a `1,651`-SLOC AppArmor LSM, binary hashes, and Normal-world `BlurFilter` |
| 10 | [AliDrone](10-alidrone.md) | `[61]` | p. 41 | OP-TEE Proof-of-Alibi for circular No-Fly Zones via $100\text{ mph}$ reachability ellipses, adaptive sampling, Auditor model, and p. 41 misstatements |
| 11 | [Wi-Fly?](11-wifly.md) | `[18]` | pp. 30–31, 41 | Window-mounted Raspberry Pi Wi-Fi RSS dual-window detector (Approach/Surveillance/Escape, `< 5 m` proximity) and p. 30/41 citation imprecisions |
| 12 | [GMW protocol](12-gmw-protocol.md) | `[51]` | p. 34 | Foundational secret-sharing MPC protocol (STOC 1987 completeness theorem, passive-to-malicious GMW compiler, modern Boolean/Arithmetic GMW with Beaver triples) |

## Citation notes verified against the paper

- **Haversine's formula is `[87]`, not `[51]`.** In Pillai et al.'s bibliography, `[87]` is R. W. Sinnott, *Virtues of the Haversine* (*Sky and Telescope* 68(2), 1984, cited on p. 35; covered in [03-haversine-formula.md](03-haversine-formula.md)), whereas `[51]` is Goldreich, Micali, and Wigderson's GMW protocol (STOC 1987, cited on p. 34; covered in [12-gmw-protocol.md](12-gmw-protocol.md)).
- **TZPC naming (`[11]`).** Privadome p. 48 writes *"TrustZone Peripheral Controller (TZPC) [11]"*, whereas ARM's BP147 specification `[11]` and whitepaper `[10]` officially name it the **TrustZone Protection Controller (TZPC)**.
- **Source register.** Every bibliography key in `## 5. References` is registered in [`../../docs/sources.md`](../../docs/sources.md) and [`../references.bib`](../references.bib) and verified by [`../../scripts/check_refs.py`](../../scripts/check_refs.py).
