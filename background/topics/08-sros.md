# SROS and SROS2 (`[9, 97, 98, 99]`)

Standalone guide to **SROS** (*Secure ROS*, for ROS 1) and **SROS2** (*ROS 2 Security*, built on OMG DDS Security 1.1; cited by Privadome via `[97, 98, 99]` on p. 38 and `[9]` on p. 39, alongside ROS 2 Security documentation).
*(Source note: `[98]` White et al. 2016 arXiv, `[99]` White et al. 2018 arXiv v1, and the ROS 2 security documentation were read in full; `[97]` White et al., Springer ROS Vol. 3, 2019, DOI `10.1007/978-3-319-91590-6_11`, was not obtained locally and remains `[TO VERIFY]`.)*
Related repo notes: [`06-data-distribution-service.md`](06-data-distribution-service.md), [`07-ros2.md`](07-ros2.md), [`../09-ros2-and-sros.md`](../09-ros2-and-sros.md), [`09-privaros.md`](09-privaros.md).
Slides: [6 STRIDE](../../slides/pages/06-stride.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [15 code and text](../../slides/pages/15-code-and-text.md).

## 1. Overview and motivation

Early robotics stacks assumed robots lived on physically isolated laboratory networks.
As a result, ROS 1 sent all topic payloads, service calls, and parameter updates in plaintext and allowed any process on the network to publish false sensor readings, subscribe to raw camera streams, or kill other nodes (`white2016sros`, §§II–III; `white2018ppac`, §II).
Once robots and delivery drones moved onto wireless networks and multi-stakeholder environments—such as third-party Delivery Service Providers (DSPs) operating shared airspace—securing the ROS computation graph became essential.

**SROS** (for ROS 1) and its successor **SROS2** (for ROS 2) were developed primarily by Ruffin White, Henrik I. Christensen, Gianluca Caiazza, Agostino Cortesi, and Morgan Quigley to add three security pillars to ROS: **transport encryption/authentication**, **graph-level access control** (who may publish or subscribe to which topics), and **procedural tooling** to provision cryptographic credentials and policies without hand-editing error-prone certificates and XML files (`white2016sros`; `white2018ppac`; `ros2-security-docs`).

## 2. How it works

Because ROS 1 and ROS 2 use completely different communication backends, SROS evolved through two distinct architectures—a distinction that matters when reading Privadome, which says "SROS" throughout §4 while implementing PD-ROS on ROS 2 (`SROS2`).

### First generation: SROS1 (`[98]`, `white2016sros`)

Designed for ROS 1's custom XML-RPC/TCPROS/UDPROS stack (`white2016sros`, 2 pp.):
1. **Over the wire (TLS).** All socket communication between ROS 1 nodes and the ROS Master is wrapped in TLS using X.509 certificates signed by a Certificate Authority (CA).
2. **In the graph (X.509 policy extensions).** Each node receives an X.509 certificate whose custom extensions embed graph access-control policies specifying allowed topics, services, and parameters.
3. **Through the kernel (AppArmor).** SROS1 paired graph policies with Linux **AppArmor** Mandatory Access Control profiles (supporting `audit`, `complain`, and `enforce` modes; `[9]`) to confine what OS resources a node process could touch.

### Procedural provisioning: ComArmor and Keymint (`[99]`, `white2018ppac`)

Manually authoring X.509 certificates, keys, and DDS-Security XML files for dozens of robot nodes does not scale and invites misconfiguration.
In White et al. (`white2018ppac`, IROS 2018 / `arXiv:1810.08125v1`), the authors introduce two key concepts bridging ROS 1 and ROS 2:
- **ComArmor:** an AppArmor-inspired policy language for describing permitted ROS communication graphs. Crucially, White et al. explicitly state that ComArmor attaches policies to subjects **"by their Uniform Resource Identifier (URI), e.g. a node namespace"**, **"as opposed to attaching to a process by its executable's path"** (`white2018ppac`).
- **Keymint:** a procedural provisioning tool integrated with the ROS build workspace that compiles ComArmor policies into per-node X.509 certificates, private keys, and **S/MIME-signed DDS Governance and Permissions files** (`.p7s`).

### Second generation: SROS2 and DDS-Security enclaves (`ros2-security-docs`)

In ROS 2, SROS2 delegates cryptographic enforcement to the underlying **OMG DDS Security 1.1** plugins (`omg2018ddssecurity`) and organizes every node's credentials into a **security enclave** directory inside a keystore (`ROS_SECURITY_KEYSTORE`):

| Enclave file (verified in `PrivaDome-master/PD-ROS/sros2_demo/`) | Purpose | Signed by |
|---|---|---|
| `identity_ca.cert.pem` | Public certificate of the Identity CA trusted to verify peer nodes | Self-signed / root |
| `cert.pem` | Node's X.509 identity certificate (e.g., `CN=/image_tools/dummy`) | Identity CA |
| `key.pem` | Node's private key for mutual authentication | Kept per enclave |
| `permissions_ca.cert.pem` | Public certificate of the Permissions CA trusted to verify policies | Self-signed / root |
| `governance.p7s` (`governance.xml`) | Domain-wide rules: require authentication, encrypt discovery/liveliness/metadata/data, sign RTPS | Permissions CA (S/MIME) |
| `permissions.p7s` (`permissions.xml`) | Per-enclave `<allow_rule>` and `<deny_rule>` lists of permitted DDS topics (`rt/*`, `rq/*`, `rr/*`), ending in `<default>DENY</default>` | Permissions CA (S/MIME) |

**Critical operational default (`ros2-security-docs`).** Security in ROS 2 is **off by default**.
Activating it requires setting `ROS_SECURITY_KEYSTORE`, `ROS_SECURITY_ENABLE=true`, and—crucially—**`ROS_SECURITY_STRATEGY=Enforce`**.
If `ROS_SECURITY_STRATEGY` is left at `Permissive` (the default), a node that fails to find valid enclave artifacts silently falls back to running **without security**!

## 3. Role in Privadome

In **PD-ROS** (§4.1–§4.2, `pillai2024privadome`, pp. 37–39), SROS2 is the access-control backbone behind Goal **G1 ("Use only sanitized data")** and Goal **G2 ("Offer compliance proof")**:

1. **Application manifests as privacy contracts (p. 38).** Privadome defines an application's *manifest* as the list of ROS 2 topics it is permitted to publish and subscribe to—specifically, in SROS2, the signed `permissions.xml` file of its security enclave.
2. **Forcing traffic through `Sanitizer-FE` (pp. 38–39).** Only `Sanitizer-FE`'s manifest permits subscribing to the raw camera topic `VideoFeed` (and publishing to `PrivVideoFeed`). Every other drone application's manifest permits subscribing only to `PrivVideoFeed`. Thus, assuming SROS2 mediates all communication and is enforced, no downstream application can read unsanitized camera frames.
3. **Logging manifests in the Trusty audit trail (p. 38).** When the extended `ros2 run` launches a node, it forwards the node's `permissions.xml` manifest into Trusty TEE (`0001-changes-in-ros2run-to-send-manifest-to-secure-world.patch`, R13), while Trusty attests the Normal-world OS, ROS 2, and SROS stack so a querying citizen can verify that no unauthorized app ever received permission to read `VideoFeed`.

### Discrepancy between Privadome's text and actual SROS/SROS2 (`E6` and `R13–R14`)

Own verification against `white2016sros`, `white2018ppac`, `ros2-security-docs`, and `privadome2022code` highlights two major points:

- **Paper erratum E6 (code binding claim, p. 38).** Privadome writes that SROS binds *"the application's code and this manifest … via an X.509 certificate"* and can *"detect the launch of any applications whose code or manifest have been modified."* Neither SROS1 (`white2016sros`), ComArmor/Keymint (`white2018ppac`), nor SROS2 (`ros2-security-docs`) binds an X.509 certificate to an application's **binary executable code**! SROS2 certificates bind `<subject_name>` to a **node/enclave namespace URI** (such as `CN=/image_tools/dummy`), and the patched `ros2 run` only sends `permissions.xml` without any binary hash (R13). Consequently, **code integrity in PD-ROS cannot come from SROS**—it must rely entirely on OS load-time integrity measurement (e.g., IMA `[85]`) and TEE attestation (p. 39, step 2; `analysis/paper-errata.md` E6).
- **Over-permissive demo keystore in the artifact (R14).** In `PrivaDome-master/PD-ROS/sros2_demo/demo_keystore/enclaves/image_tools/{cam2image,dummy,showimage}/permissions.xml`, all three enclaves contain wildcard rules allowing publish and subscribe on **`rt/*`** (every ROS 2 topic in domain 0) rather than locking `VideoFeed` exclusively to `dummy` (`Sanitizer-FE`). While `governance.xml` correctly enforces encryption and authentication (`allow_unauthenticated_participants=false`), the demo `permissions.xml` files do not actually enforce Privadome's topic isolation property.

## 4. Limitations, nuances, and exam takeaways

Four structural limitations of SROS/SROS2—documented directly by Privadome's own research group in **Privaros (`[16]`, §3.2, pp. 5–6)**—govern how much security SROS2 can offer on a drone:

1. **No protection against OS-level bypasses (Privadome factor F2, p. 39 & p. 48).** SROS2 operates solely inside the DDS middleware layer. Unlike SROS1's AppArmor integration (`[9]`), standard SROS2 does not confine Linux system calls: a malicious app can bypass DDS topics completely using raw/UNIX sockets, files, pipes, or shared memory. Closing F2 on non-TZPC boards requires pairing SROS2 with an OS-level MAC mechanism such as AppArmor `[9]` or Privaros's LSM `[16]`.
2. **No binding of runtime identity to executable hash (erratum E6).** Any process able to read an enclave's `key.pem` and `cert.pem` on disk (or launched with `--enclave /image_tools/dummy`) inherits that enclave's permissions unless the OS isolates key files per verified binary hash.
3. **Topic-name granularity, not message-type granularity (`beck2020privaros`, §3.2).** SROS2 authorizes topics by name pattern (`rt/CameraOutput`), not by fine-grained content or sub-type filtering, and static manifests compiled by developers cannot adapt dynamically to host-airspace rules.
4. **Silent fail-open risk if `Enforce` is omitted.** Forgetting `ROS_SECURITY_STRATEGY=Enforce` (or failing open in a custom launcher as in R29) silently disables DDS Security while nodes keep running normally.
5. **Q&A takeaway.** If asked *what SROS does in Privadome and where the paper overstates it*, explain that SROS2 uses DDS-Security 1.1 enclaves (X.509 certificates + CA-signed `governance.xml` and `permissions.xml`) to restrict which ROS 2 nodes may publish or subscribe to `VideoFeed` vs. `PrivVideoFeed`—but **emphasize erratum E6**: SROS binds policies to node namespaces, *not* to application binary code, so binary integrity must come from OS/TEE attestation, and OS-level bypasses (factor F2) still require AppArmor/Privaros or hardware TZPC.

## 5. References

`white2016sros`, `white2018ppac`, `ros2-security-docs`, `omg2018ddssecurity`, `beck2020privaros`, `sailer2004ima`, `pillai2024privadome`, `privadome2022code`.
