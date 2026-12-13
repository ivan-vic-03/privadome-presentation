# Data Distribution Service, DDS (`[33, 56]`)

Object Management Group, *Data Distribution Service* 1.4 (2015) and *DDS Security* 1.1 (2018). DDS is cited by Privadome on p. 38.
Read first: [ROS 2 and its security at a glance](../09-ros2-and-sros.md).
Slides: [11 PD-ROS](../../slides/pages/11-pdros.md), [6 STRIDE](../../slides/pages/06-stride.md).

## 1. Overview

A drone runs many programs that exchange data: camera, GPS, obstacle detection, flight planning.
DDS is an open standard for this exchange. Programs do not address each other: they publish and subscribe to named *topics*, with no central server.
ROS 2 uses DDS to match publishers and subscribers (p. 38). Privadome never uses DDS directly, but DDS is the layer where the rules on the camera topic are enforced.

## 2. How it works

**Topics.** A topic has a name and a data type. A *DataWriter* publishes samples on it, a *DataReader* receives them.
**Discovery.** Programs in the same domain find each other on the network. When topic, type and quality of service match, they connect directly.

**DDS Security** adds protection through plugins. Three of them matter here:

| Plugin | What it does |
|---|---|
| Authentication | Each participant proves its identity with an X.509 certificate |
| Access control | Checks a signed list of permitted topics for each participant |
| Cryptographic | Encrypts and authenticates the messages |

## 3. Role in Privadome

1. **Transport.** The frames of `VideoFeed` and `PrivVideoFeed` travel as DDS topics.
2. **Enforcement.** PD-ROS relies on manifests so that only Sanitizer-FE reads `VideoFeed` (p. 38). The component that rejects an unauthorised subscription is the access control plugin, configured by [SROS 2](08-sros.md).

## 4. Limitations

- DDS Security is a library inside each application, not part of the operating system. A program that ignores DDS is not controlled: this is factor F2 ([note 8](../08-trustzone-and-attestation.md), §3).
- It identifies a participant by its certificate, not by its code ([errata](../../analysis/paper-errata.md) E6).
- The cost of DDS Security on a drone is not isolated in either paper. Privaros measures against a baseline that already has SROS enabled (§5.2); Privadome attributes the slower launch to attestation and to storing manifests (p. 40).

## 5. References

`omg2015dds`, `omg2018ddssecurity`, `ros2-security-docs`, `beck2020privaros`, `pillai2024privadome`.
