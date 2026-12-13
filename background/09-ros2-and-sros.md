# ROS 2 and its security at a glance

Slides: [11 PD-ROS](../slides/pages/11-pdros.md).

## 1. What it is

Four names, one on top of the other:

| Layer | What it is | Guide |
|---|---|---|
| **ROS 2** | Robotics middleware. Applications ("nodes") publish and subscribe to named *topics*. | [ROS 2](topics/07-ros2.md) |
| **DDS** | The standard that ROS 2 uses to carry the messages between nodes | [DDS](topics/06-data-distribution-service.md) |
| **DDS Security** | Plugins of DDS: authentication, access control, encryption | [DDS](topics/06-data-distribution-service.md), §2 |
| **SROS 2** | The ROS 2 tools that configure DDS Security. Each node gets a certificate and a signed list of permitted topics. | [SROS](topics/08-sros.md) |

The paper says "SROS" throughout §4, but its prototype runs on ROS 2 and therefore uses SROS 2.

## 2. How Privadome uses it

The *manifest* of the paper is the list of topics an application publishes and subscribes to (p. 38); in SROS 2 it is the file `permissions.xml`, whose signed copy is `permissions.p7s`.
PD-ROS uses it twice: to force the camera feed through the sanitizer, and as evidence in the audit trail ([note 8](08-trustzone-and-attestation.md), §2).

## 3. Limitations and open points

- SROS controls topics, not the operating system: an application can bypass it with sockets or shared memory (factor F2, [note 8](08-trustzone-and-attestation.md), §3).
- SROS does not bind the code of an application, contrary to p. 38 ([errata](../analysis/paper-errata.md) E6).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What does a manifest contain, and who enforces it? | p. 38; ROS 2 *Access controls* tutorial |
| What does SROS bind to an X.509 certificate? | White et al. 2016, §III |

## 5. References

`white2016sros`, `ros2-security-docs`, `pillai2024privadome`.
