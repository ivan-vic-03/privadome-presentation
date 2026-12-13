# Trusty TEE (`[52]`)

Trusty, the trusted operating system of the Android Open Source Project. Cited by Privadome on pp. 38–39.
Read first: [PD-ROS, TrustZone and attestation](../08-trustzone-and-attestation.md).
Slides: [11 PD-ROS](../../slides/pages/11-pdros.md), [15 code and text](../../slides/pages/15-code-and-text.md).

## 1. Overview

TrustZone is only hardware: it splits the processor into a normal and a secure world.
To run several isolated services in the secure world, a small operating system is needed there too. Trusty is one.
NVIDIA ships it with the Linux distribution of its Jetson boards, such as the Xavier NX used by Privadome.

## 2. How it works

```mermaid
flowchart TB
  subgraph NW["Normal world"]
    App["Application, e.g. Sanitizer-FE"] --> Linux["Linux kernel + Trusty driver"]
  end
  Mon["Secure monitor\nhighest privilege, switches worlds"]
  subgraph SW["Secure world"]
    LK["Trusty kernel"] --> TA1["Trusted application 1"]
    LK --> TA2["Trusted application 2"]
  end
  Linux -- "SMC instruction" --> Mon --> LK
```

- **Isolation.** Every trusted application is a separate process with its own memory. A bug in one should not reach the others or the kernel.
- **Communication.** The two worlds exchange messages through *Trusty IPC* (TIPC). The trusted application has a named port; the Linux program connects to it, writes a request and reads the answer. Every exchange crosses the worlds, so many small messages are slow.

**OP-TEE** is the other common open-source choice. AliDrone and PROTC use it.

## 3. Role in Privadome

In the design of §4.2 (pp. 38–39), two trusted components run on Trusty: the sanitizer, which blurs each frame, and the audit logger, which attests the normal world and keeps the signed trail. The whole flow is in [note 8](../08-trustzone-and-attestation.md), §2; the measured cost in [questions](../../analysis/questions.md) Q3.

In the published code the sanitizer sends each frame in blocks of 20 × 96 bytes, one round trip per block. The filter is not a correct blur, the block size is not checked, and the audit trail is missing ([artifact review](../../analysis/artifact-review.md) R15, R23–R25).

## 4. Limitations

- Android's documentation warns that each new application enlarges the trusted computing base. R25 is an example: one missing check lets the normal world make the secure world read and write out of bounds.
- Trusty protects the secure world only. The raw frames still pass through the Linux kernel, unless the chip has a [TZPC](05-arm-tzpc.md).

## 5. References

`android-trusty`, `nvidia-l4t`, `liu2018alidrone`, `liu2017protc`, `pillai2024privadome`, `privadome2022code`.
