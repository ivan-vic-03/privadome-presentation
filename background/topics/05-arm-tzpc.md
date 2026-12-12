# ARM TrustZone Protection Controller — TZPC (`[11]`)

Standalone guide to the **ARM PrimeCell Infrastructure AMBA 3 TrustZone Protection Controller (BP147)** (ARM DTO 0015A, Revision r0p0, November 2004; cited by Privadome as `[11]` in Appendix A3, p. 48, alongside ARM's TrustZone whitepaper `[10]` and SeCloak `[59]`).
*(Naming note: Privadome p. 48 prints "TrustZone **Peripheral** Controller (TZPC) [11]", whereas ARM's BP147 specification `[11]` and TrustZone whitepaper `[10]` officially name it the **TrustZone Protection Controller (TZPC)** because it governs protection signals for both APB peripherals and internal static memory regions.)*
Related repo notes: [`../08-trustzone-and-attestation.md`](../08-trustzone-and-attestation.md), [`04-trusty-tee.md`](04-trusty-tee.md), [`../bibliography/02-airspace-tee-and-routing.md`](../bibliography/02-airspace-tee-and-routing.md).
Slides: [6 STRIDE](../../slides/pages/06-stride.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. Overview and motivation

ARM TrustZone partitions a processor core into a Secure world and a Normal world, but CPU isolation alone is useless if Normal-world malware can still read sensitive data directly from hardware peripherals (a camera interface, GPS UART, keypad, or microphone) or shared memory buses.
To extend TrustZone across the entire System-on-Chip (SoC), ARM's high-performance **AMBA 3 AXI** system bus carries an extra hardware wire—the **Non-Secure (`NS`) bit** (specifically `AxPROT[1]`, where `0` denotes Secure and `1` denotes Non-Secure)—on every read and write transaction (`arm2009trustzone`, §4.1, PDF pp. 54–59).

Most on-chip I/O peripherals, however, do not sit directly on the wide, high-speed AXI bus.
They connect to the simpler, lower-power **AMBA 3 APB (Advanced Peripheral Bus)**, which **does not carry the TrustZone `NS` security bit** so that legacy peripheral IP blocks can be reused without redesign (`arm2009trustzone`, PDF p. 54).
Something must therefore tell the **AXI-to-APB Bridge (`BP135`)**—and on-chip memory adapters—which peripherals are currently assigned exclusively to the Secure world and which are accessible from the Normal world, ideally allowing Secure-world software to switch a peripheral's security ownership dynamically at runtime.

That programmable control block is the **TrustZone Protection Controller (TZPC, PrimeCell BP147)** (`arm2004tzpc`, `[11]`; `arm2009trustzone`, §4.1.7, PDF pp. 58–59).

## 2. How it works

### Bus topology and mediation via the AXI-to-APB Bridge

In a TrustZone SoC built with ARM PrimeCell IP (`arm2009trustzone`, Fig. 4-1, PDF pp. 54–55, 58–59), the TZPC itself sits on the APB bus as an **always-Secure** slave (its bridge input line is permanently tied to `0`, so Normal-world code can never read or reprogram TZPC registers):

```mermaid
flowchart LR
  CPU["ARM TrustZone Core\n(AXI transactions carry NS bit)"] --> AXI["AMBA 3 AXI Bus Matrix (PL301)"]
  AXI --> Bridge["AXI-to-APB Bridge (BP135)\nChecks NS bit vs TZPCDECPROT"]
  AXI --> TZMA["TrustZone Memory Adapter (BP141)\nPartitions on-chip SRAM <= 2 MB"]
  Bridge -- "Always Secure ('0')" --> TZPC["TZPC (BP147)\nTZPCDECPROT{2:0}, TZPCR0SIZE"]
  TZPC -- "TZPCDECPROT lines" --> Bridge
  TZPC -- "R0SIZE" --> TZMA
  Bridge -- "Dynamic (0=Secure / 1=NS)" --> Cam["Camera / Keypad / Sensor\n(Exclusive Secure access when 0)"]
  Bridge -- "Always NS ('1')" --> Timers["Timers / RTC\n(Normal World)"]
```

When any master (CPU or DMA engine) issues an AXI transaction targeting an APB peripheral's address range:
1. The **AXI-to-APB Bridge (`BP135`)** decodes the address to select one of up to 16 local APB peripherals (`arm2009trustzone`, PDF p. 54).
2. The bridge checks the incoming AXI transaction's `NS` bit against that peripheral's dedicated **`TZPCDECPROT`** input wire.
3. If `TZPCDECPROT == 0` (Secure) and the incoming transaction is Non-Secure (`NS == 1`), **the bridge rejects the transaction in hardware**—Normal-world Linux (even with compromised root/kernel privileges) physically cannot read the peripheral's registers or buffers.
4. Conversely, Secure-world software can access Secure peripherals and—when needed—reprogram the TZPC at runtime to hand a peripheral back to the Normal world (for example, reclaiming a keypad or touchscreen only during PIN entry, as shown in ARM's Fig. 4-1 and SeCloak `[59]`).

### Programmer's model: registers and fail-secure reset state

The BP147 TZPC exposes two families of control registers (`arm2004tzpc`, `[11]`; `arm2009trustzone`, §4.1.7, PDF pp. 58–59):

- **`TZPCDECPROT{2:0}` (Decode Protection Registers).** Three 8-bit general-purpose groups driving up to **24 programmable protection output lines** (`TZPCDECPROT0`, `TZPCDECPROT1`, `TZPCDECPROT2`, 8 bits each). Each group provides a read-only **Status** register (`TZPCDECPROTxStat`) plus write-only **Set** (`TZPCDECPROTxSet`) and **Clear** (`TZPCDECPROTxClr`) registers for atomic updates without read-modify-write races. Bit value **`0` = Secure**, **`1` = Non-Secure**.
- **`TZPCR0SIZE` (Secure RAM Region Size Register).** Drives the `R0SIZE` control lines of the **TrustZone Memory Adapter (TZMA, BP141)** to split a single on-chip static memory (SRAM or ROM up to `2 MB`) into a lower Secure region and an upper Non-Secure region in **`4 KB` increments** (`arm2009trustzone`, §4.1.5, PDF p. 58).
- **Fail-secure power-on default.** At hardware reset, every `TZPCDECPROT` bit defaults to **`0` (all peripherals Secure)** and `TZPCR0SIZE` defaults to **`0x200` (the entire 2 MB SRAM Secure)** (`arm2009trustzone`, PDF p. 59). Trusted boot firmware explicitly relaxes access to `1` only for peripherals meant for the Normal world.

### Companion TrustZone memory and interrupt hardware

Because a real camera pipeline also involves DRAM frame buffers, DMA transfers, and interrupts, TZPC works alongside two sibling ARM TrustZone blocks (`arm2009trustzone`, §§4.1.4–4.1.6, PDF pp. 57–58):

- **TZASC (`PL380`, TrustZone Address Space Controller):** partitions off-chip **DRAM** (where camera frames live) into multiple Secure and Non-Secure regions (the TZMA only handles a single on-chip static RAM split).
- **GIC (`PL390`, Generic Interrupt Controller):** separates Secure and Non-Secure hardware interrupts so the Normal world cannot disable or hijack camera interrupts assigned to the Secure world.
- **SoC vendor equivalents:** Modern SoCs do not always instantiate ARM's literal BP147 IP block; vendors implement functionally equivalent controllers (for example, NXP i.MX's Central Security Unit, CSU, used by **SeCloak `[59]`** (`lentz2018secloak`) to provide kernel-tamper-proof on/off peripheral cloaking on mobile devices).

## 3. Role in Privadome

Privadome discusses TZPC in **Appendix A3 (p. 48)** to contrast its **actual non-TZPC prototype** with an **ideal hardware-isolated PD-ROS architecture**.

### Why Privadome could not use TZPC in its prototype

Privadome's drone companion board is an **NVIDIA Jetson Xavier NX** development kit, which *"does not offer exclusive secure world access to peripherals"* (p. 48).
The authors also note that they do not expect all commercial drone SoCs to include TZPC hardware.
Consequently, the main PD-ROS design in §4.2 (pp. 38–39) assumes the camera is driven from **Normal-world Linux**, forcing raw frames through untrusted memory and relying on SROS manifests, a Normal-world `Sanitizer-FE` redirector, and runtime attestation of the Linux kernel, ROS 2, and SROS to convince citizens that raw video was never tapped.

### What a TZPC-equipped PD-ROS architecture achieves (p. 48)

If a drone SoC *does* provide TZPC (and matching Secure-world memory/DMA isolation), Privadome shows how goal **G1 ("Use only sanitized data")** becomes dramatically cleaner and stronger (p. 48):

1. **Exclusive Secure-world camera ownership.** The camera peripheral is assigned exclusively to the Secure world via TZPC (`TZPCDECPROT` bit set to `0`), making raw frames physically unreachable by any Normal-world Linux driver, rootkit, or ROS 2 node.
2. **In-TEE sanitization before Normal-world exposure.** A Trusted Application inside the Secure world captures raw frames directly from the camera, runs the sanitization policy (blurring or face/plate redaction), and exports **only sanitized frames** across the world boundary to Normal-world ROS 2 applications.
3. **Vetted Secure-world navigation (if needed).** Any flight-critical component that genuinely needs unblurred frames (such as an optical-flow or obstacle-avoidance navigator) would also execute inside the Secure world after a priori vetting plus boot/runtime attestation (p. 48).

### Impact on PD-ROS's three security factors (F1–F3, pp. 47–48)

| Security factor (Appendix A3) | Without TZPC (main §4.2 design & Xavier NX prototype) | With TZPC (Appendix A3, p. 48) |
|---|---|---|
| **F1: TOCTOU on Normal-world attestation** (kernel, ROS 2, SROS tampered after check) | **Applies** — Normal-world code touches raw frames and mediates SROS | **Eliminated** — Normal world never sees raw frames, so compromising Linux/ROS 2/SROS cannot leak raw video |
| **F2: SROS bypass** (raw sockets, shared memory, files) | **Applies** — needs OS-level MAC such as Privaros `[16]` / AppArmor `[9]` | **Eliminated** — Normal-world apps have no raw feed to siphon via OS bypasses |
| **F3: Sanitizer effectiveness & covert channels** | **Applies** — sanitizer is in the TCB and must catch all sensitive objects / header covert bits | **Still applies** — even with TZPC, a buggy sanitizer or a covert-channel bit in sanitized output breaks privacy |

## 4. Limitations, nuances, and exam takeaways

- **Naming nuance in Privadome p. 48 (own analysis).** Privadome refers to `[11]` as the *"TrustZone **Peripheral** Controller (TZPC)"*, whereas ARM's BP147 specification `[11]` and whitepaper `[10]` consistently call it the *"TrustZone **Protection** Controller (TZPC)"*. Understanding the official name clarifies why it controls both APB peripherals (`TZPCDECPROT`) and SRAM partitioning (`TZPCR0SIZE`).
- **TCB expansion risk when moving cameras and navigators into the Secure world (own analysis).** Assigning the camera exclusively to the Secure world forces full camera/CSI/ISP drivers—and, as p. 48 suggests, even sharp-video navigation modules—inside the TEE. Complex multimedia drivers and vision stacks are large, bug-prone C/C++ codebases that significantly bloat the Secure-world TCB (directly contradicting Trusty's minimal-TCB principle and exposing the Secure world to memory-corruption exploits; `cerdeira2020sok`).
- **TZPC alone is not enough for modern USB/CSI/DMA cameras.** BP147 TZPC protects AMBA 3 APB register interfaces; on modern ARM SoCs with high-bandwidth MIPI-CSI camera DMA engines or USB cameras, true isolation also requires DRAM partitioning (TZASC) and SMMU/DMA stream-ID isolation so Normal-world DMA cannot read Secure frame buffers.
- **Contrast with PROTC (`[60]`) and SeCloak (`[59]`).** SeCloak (`lentz2018secloak`) uses TZPC-like hardware registers (NXP CSU) to let a user turn peripherals cleanly *off* against a compromised OS; PROTC (`liu2017protc`) protects actuators/sensors for a *trusted operator* against untrusted apps (on RPi 3, which also lacked hardware TZPC); Privadome's TZPC vision protects *bystanders* against an *untrusted DSP* by enforcing mandatory sanitization on the camera's data path.
- **Q&A takeaway.** If asked *how TZPC changes Privadome's security story*, answer directly: TZPC lets the Secure world claim exclusive hardware ownership of the camera via AMBA bus-level protection signals, eliminating two of PD-ROS's three residual risks (**F1 TOCTOU** and **F2 SROS bypass**) because Normal-world software never sees raw frames—leaving only **F3** (correctness and covert-channel resistance of the trusted sanitizer) plus the engineering challenge of TCB size and hardware availability.

## 5. References

`arm2004tzpc`, `arm2009trustzone`, `lentz2018secloak`, `liu2017protc`, `cerdeira2020sok`, `android-trusty`, `pillai2024privadome`.
