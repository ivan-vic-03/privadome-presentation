# ARM TrustZone Protection Controller, TZPC (`[11]`)

ARM, *PrimeCell Infrastructure AMBA 3 TrustZone Protection Controller (BP147)*, 2004. Cited by Privadome on p. 48, as "Peripheral Controller" ([errata](../../analysis/paper-errata.md) B6).
Read first: [PD-ROS, TrustZone and attestation](../08-trustzone-and-attestation.md).
Slides: [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. Overview

TrustZone separates two worlds inside the processor. That is not enough if the normal world can still talk to the camera directly.
The TZPC is a small hardware block that decides, for every peripheral, which world may use it.
With it, the camera can belong to the secure world alone.

## 2. How it works

```mermaid
flowchart LR
  CPU["Processor\nevery request carries a bit:\nsecure or not secure"] --> Bridge["Bus bridge\ncompares the bit with the setting"]
  TZPC["TZPC\none setting per peripheral,\nwritten only by the secure world"] --> Bridge
  Bridge --> Cam["Camera"]
  Bridge --> Other["Other peripherals"]
```

1. Every request on the main bus carries the NS ("non-secure") bit: 0 for the secure world, 1 for the normal world (ARM 2009, §3.2.1).
2. The bus of the simple peripherals does not carry it. The bridge between the two buses does the check in its place, with the settings of the TZPC.
3. If a peripheral is marked secure, the bridge rejects any request from the normal world, even from a compromised Linux kernel.
4. At power-on everything is secure. The trusted start-up code releases only what the normal world needs.

Memory needs its own protection: the camera writes its frames to DRAM, which another block, the TrustZone Address Space Controller, divides between the worlds (ARM 2009, §4.1).

## 3. Role in Privadome

The Xavier NX of the prototype "does not offer exclusive secure world access to peripherals", and the authors do not expect every drone to have a TZPC (p. 48). The raw frames therefore pass through Linux, and the citizen has to trust the attestation of the normal world.

Appendix A3 (p. 48) describes the stronger design:
1. the camera belongs to the secure world alone;
2. a trusted application sanitises the frames before any normal-world application sees them;
3. applications that need sharp frames, such as a navigator, also run in the secure world, after vetting.

Two of the three risks of PD-ROS, F1 and F2, then "do not apply"; the quality of the sanitizer, F3, remains. Table: [note 8](../08-trustzone-and-attestation.md), §3.

## 4. Limitations

- The design puts the camera driver, and perhaps the navigator, in the secure world. That is large and complex code in the part that must be trusted (own analysis).
- The TZPC alone does not protect the frames in memory: the memory controller and the devices that write to memory must be configured too (own analysis).
- The paper describes this design but does not build it. Its precedent is SeCloak, cited on p. 48, where the secure world controls the peripherals of a mobile device.

## 5. References

`arm2004tzpc`, `arm2009trustzone`, `lentz2018secloak`, `pillai2024privadome`.
