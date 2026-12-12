# Privaros (`[16]`)

Standalone guide to **Privaros** (*A Framework for Privacy-Compliant Delivery Drones*; Rakesh Rajan Beck, Abhishek Vijeev, and Vinod Ganapathy, ACM CCS 2020, `arXiv:2002.06512v3`, 15 pp.; cited by Privadome as `[16]` on pp. 39, 41, and 48).
Related repo notes: [`../02-drone-privacy-prior-work.md`](../02-drone-privacy-prior-work.md), [`../bibliography/02-airspace-tee-and-routing.md`](../bibliography/02-airspace-tee-and-routing.md), [`08-sros.md`](08-sros.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. Overview and motivation

Commercial delivery drones operated by third-party **Delivery Service Providers (DSPs)** routinely enter private or semi-private **host airspaces**—such as university campuses, gated apartment complexes, hospitals, or corporate parks—to drop off packages.
Each host may impose distinct privacy requirements on visiting ("guest") drones: one host might forbid any raw camera footage from leaving the drone (`ProcessLocally`), another might allow exported frames only after faces and license plates are blurred (`BlurExportedImages`), and a third might require tamper-proof logging to confirm the drone stayed inside designated corridors (`UseDroneLanes`) (`beck2020privaros`, §§1–2, pp. 1–4).

Because DSPs are decentralized contractors rather than deeply trusted partners, a host airspace cannot simply take a guest drone's word that its ROS applications will obey local rules, nor can it trust static manifests authored beforehand by the drone's software developer.
**Privaros**—built by **Vinod Ganapathy's group at IISc Bangalore**, the exact same research group that later created Privadome—introduces a **Mandatory Access Control (MAC)** framework integrated across Linux, ROS 2, and ARM TrustZone so that a guest delivery drone dynamically loads a host airspace's privacy policy, enforces it at the operating-system level across all inter-process communication, and proves via hardware attestation that the enforcement stack has not been tampered with (`beck2020privaros`, §§1–4).

## 2. How it works

### Threat model and Trusted Computing Base (TCB)

Privaros assumes an untrusted DSP or rogue employee who may deploy malicious drone applications (or attempt to reflash the companion board), while trusting the aviation authority's portal (modeled on India's **Digital Sky** platform `[53]`) and the guest drone's hardware TEE (`beck2020privaros`, §2, pp. 3–4).
The TCB consists strictly of the drone's **hardware TEE** (ARM TrustZone) and its **Linux OS kernel enhanced with Privaros's MAC module**.
Crucially, **neither drone applications nor ROS 2 libraries are in the TCB**, because ROS 2 libraries link directly into untrusted application address spaces (`beck2020privaros`, p. 4).
Physical bypasses (clipping an independent GoPro camera onto the drone chassis) and covert timing/storage channels are explicitly excluded from the threat model.

### Why SROS alone was insufficient (§3.2, pp. 5–6)

Before building Privaros, Beck et al. analyzed SROS/SROS2 and identified **four concrete gaps** that allow malicious drone apps to leak sensitive video:

1. **No dynamic end-to-end host policies.** SROS manifests are written statically by application developers before deployment; they cannot express context-dependent policies injected by a host airspace upon entry.
2. **No control over OS-level channels.** SROS regulates only ROS/DDS topics. A malicious process can bypass ROS completely through Linux pipes, shared memory, message queues, files, UNIX domain sockets, or raw TCP/UDP sockets.
3. **Topic-name granularity rather than message-type granularity.** If a single ROS topic (`CameraOutput`) carries mixed message types (both raw `ImageType` frames and benign `StatusType` health pings), SROS cannot stop an app subscribed to `CameraOutput` from reading the images too.
4. **Path-based rather than binary-hash identity.** Binding profiles to an executable's filesystem path lets an attacker substitute a Trojan binary at that path unless the kernel verifies a cryptographic hash of the executable at startup.

### Three-layer enforcement architecture (§§3.3–4, pp. 6–10)

```mermaid
flowchart LR
  Host["Host Airspace\n(Policy via Digital Sky)"] -- "Communication-graph MAC policy" --> LSM["Privaros Linux LSM\n(Extended AppArmor, 1,651 SLOC)\nBinary hashes, labels, sockets/IPC/IP whitelist"]
  TEE["ARM TrustZone TEE\nSecure boot + IMA boot attestation"] -- "Attests OS + LSM to Host" --> Host
  Cam["Camera Node"] -- "CameraOutput (ImageType)" --> Redir["Transparent ROS 2 Redirection"]
  Redir --> Blur["Normal-world Declassifier\n(BlurFilter / ScrubStatus)"]
  Blur -- "Sanitized topic" --> Net["Network / Outbound App\n(IP-whitelisted)"]
  LSM -. "Mediates ALL syscalls & IPC" .-> Cam
  LSM -. "Mediates ALL syscalls & IPC" .-> Blur
  LSM -. "Mediates ALL syscalls & IPC" .-> Net
```

1. **Communication-graph policy compilation (§3.3.1, §4).** Host airspaces specify permitted end-to-end data flows as a whitelist **communication graph** whose nodes are applications (identified by signed binary hashes) and whose edges specify allowed ROS topics, message types, and outbound network IP whitelists. High-level policies (`ProcessLocally`, `BlurExportedImages`, `UseDroneLanes`) compile into concrete subject/object MAC labels enforced when the drone enters that airspace.
2. **OS-level Linux Security Module (§3.3.2, §5).** Privaros extends **AppArmor v2.13** in Linux 4.9 with **`1,651` SLOC** (plus `431` SLOC in userspace policy parsing; §5). At process launch, the kernel validates the executable's signed binary hash and attaches MAC labels to the process and every kernel IPC object (files, pipes, shared memory, UNIX sockets, network sockets). Only designated trusted **declassifiers** (`BlurFilter`, `ScrubStatus`) are allowed to relabel sensitive sensor data into sanitized output that a network-facing process may read and transmit to whitelisted endpoints.
3. **Transparent ROS 2 redirection (§3.3.3).** Because ROS 2 libraries are untrusted, Privaros modifies ROS 2 minimally to split multi-type topics and transparently redirect communication edges through declassifiers (e.g., routing `CameraOutput::ImageType` through `BlurFilter` and `CameraOutput::StatusType` through `ScrubStatus`, Fig. 8 p. 10), while relying on the **kernel LSM**—not ROS—to ensure an unmodified or malicious node cannot bypass the redirection!
4. **Hardware TEE role (§3.4).** Unlike Privadome, Privaros does **not** run `BlurFilter` inside TrustZone; its declassifiers execute as normal-world Linux processes isolated by the LSM. TrustZone is used solely for storing the drone's device key, performing secure boot, and answering **boot/IMA attestation** challenges from the host airspace or Digital Sky authority (leaving runtime kernel protection to future work).

### Experimental evaluation (§5, pp. 10–13)

- **Enforcement robustness (§5.1).** Beck et al. built a malicious `BadCameraStatus` app attempting four exfiltration vectors (unauthorized topic access, message-type abuse, OS-level raw socket / shared-memory bypass, and binary replacement). SROS failed on all bypasses beyond basic certificate checks; **Privaros blocked all four attacks**.
- **Performance on NVIDIA Jetson TX2 (§5.2, Figs. 10 & 12, pp. 12–13).**
  - *DDS communication overhead:* latency increased by **`+5.9%` to `+34.5%`**, CPU utilization by **`+4.8%` to `+9.1%`**, and board power by **`-0.2%` to `+12.4%`**.
  - *Image declassification (`BlurFilter` with OpenCV):* per-frame latency rose from `8.124 ms` to `21.511 ms` (**`+164.8%`**), with **`+8.1%`** total power overhead.

## 3. Role in Privadome

Because Privadome and Privaros share the same IISc research group, **Privadome is the direct architectural successor to Privaros**, cited on **pp. 39, 41, and 48** (`pillai2024privadome`):

| Dimension | Privaros `[16]` (ACM CCS 2020) | Privadome (PoPETs 2024) |
|---|---|---|
| **Who is protected?** | Static **host airspaces** (campuses, complexes) registered via Digital Sky | **Individual mobile citizens** anywhere in a city |
| **Discovery mechanism** | Geofenced airspace entry triggers host policy download | **PD-MPC** 2PC against regulatory authority's live drone database |
| **Where does the sanitizer run?** | **Normal-world** Linux process (`BlurFilter`), guarded by AppArmor LSM | **Secure-world** Trusty TEE (`PD-ROS`), fed by Normal-world `Sanitizer-FE` |
| **OS-level bypass defense (F2)** | **Implemented** (`1,651` SLOC AppArmor LSM confining sockets/SHM/files + binary hashes) | **Dropped in prototype** — relies only on SROS2 manifests; cites `[16]` & `[9]` as needed to close F2 (pp. 39, 48) |
| **Proof of compliance** | Boot/IMA attestation to the host airspace | Signed, timestamped **audit trail** in Trusty TEE (design p. 38; unimplemented in artifact R23) |

**Own analysis (critical trade-off between the two papers).** Privadome advances well beyond Privaros by solving mobile bystander discovery (`PD-MPC`) and moving the video sanitizer into TrustZone so that even a compromised Normal-world userspace cannot alter the blurring logic.
Paradoxically, however, in its non-TZPC prototype (Xavier NX), PD-ROS **left behind Privaros's strongest Normal-world defense**—the OS-level AppArmor LSM and binary-hash enforcement—relying instead on SROS2 manifests alone.
Privadome itself acknowledges this on p. 39 and Appendix A3 p. 48, explicitly citing Privaros `[16]` both to illustrate factor **F2** (ROS apps bypassing SROS via raw system calls) and as the prior OS-level mechanism required to close that gap whenever hardware TZPC is absent.

## 4. Limitations, nuances, and exam takeaways

- **Cannot protect pedestrians or passers-by.** Privaros requires a host property to own a defined airspace polygon and register policies with a regulatory portal. An individual walking along a public street has no host airspace to register and cannot learn whether a passing delivery drone filmed them (`pillai2024privadome`, p. 41).
- **Normal-world kernel and declassifier remain in the TCB.** Because `BlurFilter` runs in Normal-world Linux and Privaros only performs boot-time attestation, a runtime Linux kernel zero-day can disable the LSM and bypass blurring entirely (`beck2020privaros`, §3.4).
- **Static process-level MAC misses covert channels.** Like PD-ROS's factor F3, Privaros does not inspect *inside* a trusted declassifier and cannot prevent colluding processes from signaling private facts through covert timing or storage channels (`beck2020privaros`, §2, p. 4).
- **Q&A takeaway.** If asked *how Privadome differs from Privaros (from the same authors' lab)*, give the crisp two-sentence comparison: Privaros protects **registered host airspaces** using an OS-level AppArmor LSM and Normal-world `BlurFilter`, whereas Privadome protects **individual mobile citizens** anywhere via `PD-MPC` and moves the sanitizer into **Trusty TEE**—while noting that on non-TZPC boards, a real deployment of `PD-ROS` should **combine** both systems by restoring Privaros's LSM to close factor F2.

## 5. References

`beck2020privaros`, `white2016sros`, `white2018ppac`, `ros2-security-docs`, `sailer2004ima`, `pillai2024privadome`.
