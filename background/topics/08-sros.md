# SROS and SROS 2 (`[97–99]`)

White et al., *SROS: Securing ROS over the wire, in the graph, and through the kernel*, 2016 (`[98]`); *Procedurally Provisioned Access Control for Robotic Systems*, 2018 (`[99]`). Cited by Privadome on p. 38.
Read first: [ROS 2 and its security at a glance](../09-ros2-and-sros.md).
Slides: [11 PD-ROS](../../slides/pages/11-pdros.md), [6 STRIDE](../../slides/pages/06-stride.md), [15 code and text](../../slides/pages/15-code-and-text.md).

## 1. Overview

In plain ROS, any program can publish false data on a topic or read the camera. SROS adds identity, encryption and rules about who may use which topic.

There are two generations, and the paper does not distinguish them: it says "SROS", but runs on ROS 2.

| | SROS (ROS 1) | SROS 2 (ROS 2) |
|---|---|---|
| Encryption | TLS between nodes | DDS Security |
| Where the rules are | In the node's X.509 certificate | In a file, `permissions.xml`, and its signed copy `permissions.p7s` |
| Control by the operating system | AppArmor profiles | None |

## 2. How it works

SROS 2 gives each node an **enclave**: a folder with its certificate and private key, the certificates of the two authorities that sign identities and permissions, and two signed files:
- *governance*: rules for the whole domain, for example that all messages are encrypted and authenticated;
- *permissions*: the topics this node may publish and subscribe to. Everything else is denied.

When a node starts, DDS Security checks these files and refuses topics that are not listed.

**Security is off by default.** Once it is switched on, a node without valid files still starts, without security, unless the strategy is set to `Enforce` (ROS 2 documentation, *About security*).

## 3. Role in Privadome

The *manifest* of the paper (p. 38) is the permissions file. PD-ROS uses it in two ways:
1. **Rule.** Only Sanitizer-FE may subscribe to `VideoFeed`; every other application gets `PrivVideoFeed`.
2. **Evidence.** The launcher stores each manifest in the secure world, and the citizen checks in the audit trail that nobody else could read `VideoFeed` (p. 39).

**A mistake in the paper** ([errata](../../analysis/paper-errata.md) E6). Page 38 says that the certificate binds "the application's code and this manifest", and that SROS detects modified code. The sources do not say this: the rules are attached to the name of a *node*, "as opposed to … its executable's path" (White et al. 2018). Privaros reads it as the *path* of the program (Beck et al. 2020, §3.2). In neither case is the code itself checked: a modified program in the same place, with the same key files, keeps the same permissions. The integrity of the code must therefore come from attestation, which the paper also requires (p. 39, step 2).

In the published demo, all three nodes may use every topic, so the rule is not enforced ([artifact review](../../analysis/artifact-review.md) R14).

## 4. Limitations

- It controls topics only. A program can send the video through a socket or shared memory instead (factor F2, [note 8](../08-trustzone-and-attestation.md), §3). [Privaros](09-privaros.md) was built to close this gap.
- A rule covers a whole topic. If one topic carries both images and status messages, the manifest does not show which of them an application reads (Beck et al. 2020, §3.2).
- The manifest lists what an application *may* do, not what it does. The paper suggests recording the real connections, but did not implement it (p. 39).

## 5. References

`white2016sros`, `white2018ppac`, `ros2-security-docs`, `omg2018ddssecurity`, `beck2020privaros`, `pillai2024privadome`, `privadome2022code`.
