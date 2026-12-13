# Privaros (`[16]`)

Beck, Vijeev, Ganapathy, *Privaros: A Framework for Privacy-Compliant Delivery Drones*, ACM CCS 2020. Cited by Privadome on pp. 39, 41 and 47–48.
Read first: [prior work on drone privacy](../02-drone-privacy-prior-work.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. Overview

Privaros comes from the same group as Privadome; Vinod Ganapathy is an author of both. It protects a *place*, not a person.
A campus or an apartment complex, the *host*, may have rules for visiting drones: do not send video out, blur it first, stay in the drone lanes.
The operator of the drone is not trusted. Privaros makes the drone's operating system enforce the rules of the host, and proves to the host that it does.

## 2. How it works

```mermaid
flowchart LR
  Host["Host\n(campus, complex)"] -- "policy" --> LSM["Linux kernel with Privaros\nmediates all communication"]
  TEE["TrustZone"] -- "attests the software" --> Host
  Cam["Camera"] --> Blur["Trusted blur filter\n(normal world)"] --> Net["Network application"]
  LSM -. "controls" .-> Cam
  LSM -. "controls" .-> Blur
  LSM -. "controls" .-> Net
```

1. **Policy.** The host states which application may send data to which other application or address: a *communication graph*.
2. **Enforcement in the kernel.** Privaros extends AppArmor, a Linux access control module. It controls sockets, files, pipes and shared memory, not only ROS topics.
3. **Identity by code.** An application is recognised by the signed hash of its binary.
4. **Proof.** TrustZone attests the software to the host.

**Why SROS was not enough** (§3.2): it sees only ROS communication, its manifests are written in advance by developers, they do not show which type of data an application reads, and the application is identified by its path.

## 3. Role in Privadome

| | Privaros (2020) | Privadome (2024) |
|---|---|---|
| Protects | A place that registered a policy | Any person in the city |
| How the drone is found | It enters the airspace | PD-MPC |
| Where the video is blurred | Normal world | Secure world |
| Sockets and shared memory (factor F2) | Controlled by the kernel | Not controlled in the prototype; the paper refers to Privaros (pp. 39, 47–48) |
| Proof | Attestation to the host | Signed audit trail for the citizen |

Privadome gains the bystander and a better protected filter. Its prototype lacks the kernel control that Privaros had: combining the two would close F2 on drones without a [TZPC](05-arm-tzpc.md) (the paper suggests it, pp. 47–48).

## 4. Limitations

- A person walking in the street has no airspace to register (p. 41).
- Kernel and blur filter stay in the normal world. Attestation at start-up does not protect the kernel afterwards; the authors leave this to future work.
- A camera clipped onto the drone escapes the control, as in Privadome.

## 5. References

`beck2020privaros`, `pillai2024privadome`.
