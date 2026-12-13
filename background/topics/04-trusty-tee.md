# Trusty TEE (`[52]`)

Standalone guide to **Trusty TEE** (Android Open Source Project; cited by Privadome as `[52]` on pp. 38–39, running on NVIDIA Jetson Xavier NX via L4T `[58]`).
Related repo notes: [`../08-trustzone-and-attestation.md`](../08-trustzone-and-attestation.md), [`05-arm-tzpc.md`](05-arm-tzpc.md), [`../bibliography/05-trustzone-kernel-hardening.md`](../bibliography/05-trustzone-kernel-hardening.md).
Slides: [6 STRIDE](../../slides/pages/06-stride.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [12 results](../../slides/pages/12-results.md), [15 code and text](../../slides/pages/15-code-and-text.md).

## 1. Overview and motivation

A **Trusted Execution Environment (TEE)** is an isolated execution domain running alongside a conventional operating system (the *Rich Execution Environment*, or REE, such as Linux or Android) on the same System-on-Chip (SoC).
Even if the main OS kernel is compromised by root-level malware or a dishonest operator, secrets and security-critical services inside the TEE remain protected in confidentiality and integrity by hardware-enforced boundaries.

**ARM TrustZone** (`arm2009trustzone`, `[10]`) provides the hardware mechanism for splitting each ARM processor core into two virtual states: the **Normal world** (Non-Secure) and the **Secure world**, switched via a privileged monitor layer entered through the **Secure Monitor Call (`SMC`)** instruction (on ARMv8-A, the monitor executes at Exception Level 3, **EL3**).
Hardware alone, however, is not a software environment: running multiple isolated security services in the Secure world requires a small **Trusted Operating System (TOS)**.

**Trusty** (`android-trusty`, `[52]`) is Google's open-source TEE operating system developed as part of the Android Open Source Project (AOSP) and adopted by NVIDIA's **Jetson Linux (L4T)** board support package (`nvidia-l4t`, `[58]`) for Tegra/Jetson SoCs such as the Jetson TX2 and Jetson Xavier NX.
Its purpose is to give embedded and mobile platforms a minimal, memory-isolated Secure-world kernel capable of hosting **Trusted Applications (TAs)**—such as cryptographic key stores, attestation agents, DRM handlers, or, in Privadome, a video sanitizer and audit logger—while exposing a clean message-passing interface to Normal-world Linux processes.

## 2. How it works

### Kernel foundation: Little Kernel (LK) and privilege separation

Trusty's OS kernel is derived from **Little Kernel (LK)**, a lightweight embedded microkernel providing basic threading, scheduling, timers, and synchronization primitives (`android-trusty`).
On 64-bit ARMv8-A SoCs like NVIDIA's Jetson Xavier NX (`t194`), the Secure-world boot and runtime stack consists of three layers (verified in `nvidia-l4t` and `PrivaDome-master/PD-ROS/Trusty/atf_and_trusty_README.txt`):

```mermaid
flowchart TB
  subgraph NW["Normal World (Non-Secure)"]
    App["Normal-world Client App\n(e.g., ROS 2 Sanitizer-FE / libtrusty)"]
    LKernel["Linux Kernel (EL1)\ntrusty + trusty-ipc drivers (/dev/trusty-ipc-dev0)"]
  end
  subgraph MON["EL3 Secure Monitor"]
    ATF["ARM Trusted Firmware (bl31.bin)\nSPD=trusty: routes SMC world switches"]
  end
  subgraph SW["Secure World (Trusty TEE)"]
    LK["Trusty OS Kernel (S-EL1, lk.bin)\nDerived from Little Kernel"]
    TA1["Trusted App 1 (S-EL0)\nIsolated virtual address space"]
    TA2["Trusted App 2 (S-EL0)\ne.g., hwkey-agent / Sanitizer TA"]
  end
  App -- "read/write/ioctl" --> LKernel
  LKernel -- "SMC instruction" --> ATF
  ATF -- "world switch" --> LK
  LK -- "TIPC channels" --> TA1
  LK -- "TIPC channels" --> TA2
```

1. **ARM Trusted Firmware (`bl31.bin`, EL3).** Compiled with the Trusty Secure Payload Dispatcher (`SPD=trusty`), ATF owns the highest privilege level (EL3). Whenever Linux issues an `SMC` call, ATF saves the Normal-world CPU context, switches the hardware security state (`NS` bit), and dispatches execution to Trusty.
2. **Trusty OS Kernel (`lk.bin`, S-EL1).** Runs in Secure kernel mode, managing hardware interrupts, Secure memory tables, and Trusted Application scheduling. On NVIDIA Jetson, `bl31.bin` and `lk.bin` are packaged together into a signed **Trusted OS image** (`tos_t194.img` on Xavier NX) and flashed to the dedicated `secure-os` partition as part of the secure boot chain.
3. **Trusted Applications (S-EL0).** Unlike monolithic Secure-world firmware where every service shares kernel privilege, Trusty runs each TA as an **unprivileged userspace process inside its own hardware-enforced virtual address space** (`android-trusty`). A memory bug in one TA is intended to stay isolated from the Trusty kernel and sibling TAs, though AOSP explicitly warns that *"each new app increases the area of the trusted computing base"* (`android-trusty`).

### Cross-world communication: Trusty IPC (TIPC)

Because Trusty runs concurrently with Linux on the same CPU cores and isolates TAs into separate address spaces, Normal-world clients and Secure-world TAs communicate through **Trusty IPC (TIPC)** (`android-trusty`; `nvidia-l4t`):

- **Named ports and channels.** Each Trusted Application registers one or more service endpoints identified by reverse-DNS port strings (for example, NVIDIA's `hwkey-agent` exposes cryptographic/RNG ports). When a client connects to a port, Trusty establishes a bidirectional **channel** between the two endpoints.
- **Linux driver stack.** In the Normal world, Linux loads the `trusty` and `trusty-ipc` kernel drivers, exposing device nodes such as `/dev/trusty-ipc-dev0`. Userspace programs link against `libtrusty` (`tipc_connect`, standard `write`/`read` on the file descriptor, `tipc_close`).
- **Synchronous world crossings.** Each `write()`/`read()` pair copies the payload into shared IPC buffers, invokes an `SMC` trap through ATF into Trusty OS, wakes the target TA's event loop (`IPC_HANDLE_POLL_MSG`), executes the secure handler, and copies the response back across the world boundary.
- **Hardware Security Engine & EKB on Jetson.** On NVIDIA Jetson boards, NVIDIA ships a reference Trusty TA called `hwkey-agent` that talks to the Tegra Security Engine (`tegra_se`) using device-unique fuse keys and an Encrypted Key Blob (`eks.img`) for key derivation, disk-encryption unsealing, and hardware RNG (`nvidia-l4t`).

### Comparison with OP-TEE

Both **Trusty** (used in Privadome's main prototype) and **OP-TEE** (used in AliDrone `[61]`, PROTC `[60]`, and the `optee/` folder of Privadome's published code, which the paper does not mention) are open-source TrustZone TEE OSes.
Trusty uses a Little Kernel core with socket-like TIPC ports and is NVIDIA's default TEE in L4T for Jetson Xavier NX (L4T 32.x), whereas OP-TEE follows the GlobalPlatform TEE Client/Internal Core APIs and is common on Raspberry Pi and NXP i.MX boards (later NVIDIA JetPack releases also transitioned toward OP-TEE).

## 3. Role in Privadome

Privadome builds its drone-side enforcement and auditing stack, **PD-ROS** (§4, pp. 37–40), on an **NVIDIA Jetson Xavier NX** configured to run **Trusty TEE** in the Secure world alongside Linux and ROS 2 in the Normal world (`pillai2024privadome`, pp. 38–39).

### Intended paper architecture (§4.2, pp. 38–39)

In the paper's design, Trusty hosts two core trusted components inside the Secure world:
1. **Trusted sanitizer.** Because the Xavier NX lacks hardware TZPC peripheral isolation (Appendix A3, p. 48), the camera driver runs in Normal-world Linux and publishes raw frames to `VideoFeed`. A Normal-world ROS 2 node (`Sanitizer-FE`) reads each frame and passes it via `SMC` / TIPC into Trusty's trusted sanitizer, which applies a box blur and returns the sanitized frame to be published on `PrivVideoFeed` (pp. 38–39).
2. **Trusted audit logger.** Whenever the extended ROS 2 launcher starts an application, it forwards the application's SROS manifest into Trusty. Trusty records the manifest, attests the Normal-world OS kernel, ROS 2, and SROS (while relying on load-time application measurements from the Normal-world OS, citing IMA `[85]`), timestamps the entry, and stores it in a tamper-resistant **audit trail**. When a citizen later queries the drone, Trusty signs and returns the trail (or relevant snippet) with a TEE-protected key (pp. 38–39).

On the Jetson Xavier NX, Privadome measures that redirecting 250 frames through Trusty increases total capture time by only **`+0.26%`** (`16.643 s` to `16.687 s`), while raising CPU utilization by **`+70.34%`** (`18.68%` to `31.82%`), total 5V system power by **`+20.34%`** (`4.14 W` to `4.98 W`), CPU+GPU rail power by **`+101.8%`** (`+101.9%` recomputed; erratum N3), and `cam2image` launch time by **`+123%`** (`4.78 s` to `10.66 s`) (Fig. 6, pp. 39–40).

### What the published Trusty prototype actually implements

Own reading and partial execution of `PrivaDome-master/PD-ROS/Trusty/` and `dummy_node.cpp` (`privadome2022code`; `analysis/artifact-review.md`, R15, R23–R29) reveal important implementation realities behind those measurements:

- **Repurposed `hwkey-agent` TA over TIPC.** Rather than writing a standalone sanitizer TA from scratch, the authors modified NVIDIA's sample `hwkey-agent` RNG handler (`Trusty/hwkey-agent/rng_srv.c`). `Sanitizer-FE` (`dummy_node.cpp`, lines 193–261) connects via `tipc_connect`, slices every video frame into tiny **`20 × 96`-byte blocks** (constrained by the 2,000-byte `rng_data` buffer), and sends each block in a separate `write()`/`read()` TIPC round trip (R15).
- **No stored or signed audit trail (R23).** When `ros2 run` sends a manifest (`rng_size == 0 && test_value == 1`), `rng_srv.c` (lines 41–44) merely copies 2,000 bytes back into the reply buffer and discards them—no persistent storage, timestamping, signing, or citizen query endpoint exists in the artifact.
- **Security bugs inside the TA itself (R24–R25).** The "box blur" adds nine pixel bytes without dividing by 9 and skips every block border (R24). Worse, `rng_srv.c` trusts caller-supplied `height` and `width` without bounds checks (lines 34–35), allowing Normal-world code to trigger out-of-bounds reads and writes **inside Secure-world TA memory** (R25).
- **Broken kernel-side binary hashing (R26–R27) and fail-open behavior (R29).** The companion Linux kernel patch (`0001-binary-file-attestation-implemneted.patch`) advances the file read pointer twice per 512-byte chunk (skipping every other block; R26) and never wires up its `start_attestation` syscall (R27). If `tipc_connect` fails, `dummy_node.cpp` publishes the **raw unsanitized frame** unchanged (R29).
- **Frame rate nuance (R30).** `250` frames in `16.643 s` corresponds to `15 fps` rather than the `30 fps` stated in the paper, so the `+0.26%` wall-clock figure reflects camera pacing rather than raw per-frame TEE latency.

## 4. Limitations and nuances

- **TCB bloat inside the Secure world.** Putting image-processing code (and potentially neural-network face detectors) inside Trusty directly expands the Trusted Computing Base (`android-trusty`). Privadome's own buffer-overflow bug in `rng_srv.c` (R25) illustrates the concrete danger: a single unchecked bounds bug in a Trusty TA compromises the Secure-world sanitizer itself.
- **Known TrustZone vulnerabilities.** Privadome explicitly acknowledges (p. 37, footnote 3, citing Cerdeira et al. `[23]`) that ARM TrustZone implementations suffer from known architectural and implementation vulnerabilities (and cites voltage-fault attacks such as VoltJockey `[78]`), stating that its use of TrustZone/Trusty is *"merely illustrative"* and portable to any TEE offering similar guarantees.
- **TIPC chunking overhead.** Because TIPC IPC messages are bounded in size (2 KB in the repurposed `rng_srv.c` struct), streaming full video frames across world switches incurs heavy CPU and power overhead (`+70.34%` CPU, `+101.9%` CPU+GPU rail power) compared to DMA-backed shared memory or hardware peripheral isolation via TZPC.
- **No Normal-world kernel hardening.** Trusty isolates the Secure world, but without TZPC the Normal-world Linux kernel still handles raw camera frames and enforces SROS. Preventing zero-day kernel exploits requires separate mechanisms such as TZ-RKP (`[14]`) or SPROBES (`[50]`), which Privadome leaves out of scope (p. 39; see `background/bibliography/05-trustzone-kernel-hardening.md`).
- **Q&A takeaway.** If asked *what Trusty TEE does in Privadome*, explain that Trusty is AOSP's Little-Kernel-based TrustZone OS running on the drone's Jetson Xavier NX (under ARM Trusted Firmware EL3), communicating with Normal-world ROS 2 over TIPC to run the trusted sanitizer and (in the paper's design) store/sign the compliance audit trail—while noting transparently that the published artifact implements the TIPC redirection path but lacks the stored/signed audit trail and exposes TCB-bloat risks.

## 5. References

`android-trusty`, `arm2009trustzone`, `nvidia-l4t`, `cerdeira2020sok`, `azab2014tzrkp`, `ge2014sprobes`, `sailer2004ima`, `nunes2021toctou`, `pillai2024privadome`, `privadome2022code`.
