# PD-ROS: TrustZone, attestation and the audit trail

Slides: [11 PD-ROS](../slides/pages/11-pdros.md), [6 STRIDE](../slides/pages/06-stride.md), [13 limitations](../slides/pages/13-limitations.md).

## 1. What it is

**ARM TrustZone** (ARM 2009). Each core runs two virtual processors, the *normal world* and the *secure world*. The normal world cannot read the memory of the secure world (paper, p. 38). The switch goes through *monitor mode*, entered with the Secure Monitor Call (SMC) instruction or selected exceptions (§3.3.1, PDF p. 38).
In PD-ROS the secure world runs [Trusty](topics/04-trusty-tee.md), a small trusted operating system.

**Remote attestation** (*Internet of Things Security*, slide 4). A challenger verifies that a device is in an expected state. A compromised state must show in the answer. PD-ROS uses the hybrid kind, with a small trusted component such as TrustZone (*Internet of Things Security*, slide 32).

**Measurement at load time.** The operating system measures each application it launches and adds the measurements to the attestation report (Sailer et al. 2004).

**TOCTOU**, time of check to time of use (*Internet of Things Security*, slide 18). Code can change after the check, so "attestation cannot guarantee untampered code execution". Nunes et al. (2021) study the problem for remote attestation.

## 2. How Privadome uses it

Two goals (p. 37): G1, "Use only sanitized data"; G2, "Offer compliance proof" to a citizen.

**G1: the video goes through the secure world** (pp. 38–39).
1. The camera application publishes raw frames on the topic `VideoFeed`.
2. Only one application subscribes to it: the Sanitizer Front-End (Sanitizer-FE).
3. Sanitizer-FE passes each frame, through a secure monitor call, to the trusted sanitizer in the secure world.
4. It publishes the sanitised frames on `PrivVideoFeed`, the topic every other application uses.

**G2: the drone proves it** (pp. 38–39).
1. At each launch, the launcher stores the application's *manifest*, the list of its topics, in the secure world.
2. The trusted audit logger attests the normal-world kernel, ROS 2 and SROS, and stores the report in the audit trail. Entries are time-stamped.
3. On a query, the secure world signs the trail, or a part of it, and sends it.
4. The citizen checks three things: the integrity of kernel, ROS 2 and SROS; the integrity of Sanitizer-FE and the launcher; and that nobody but Sanitizer-FE subscribes to `VideoFeed`.

The prototype runs on an NVIDIA Xavier NX board (p. 39). The published code lacks the stored and signed audit trail ([artifact review](../analysis/artifact-review.md) R23).

## 3. Limitations and open points

The authors name three factors on which the security rests (Appendix A3, pp. 47–48). A chip with a TrustZone Protection Controller ([TZPC](topics/05-arm-tzpc.md)) could give the camera to the secure world alone, and two of the three would disappear (p. 48).

| Factor | The risk | Countermeasures named by the paper | With TZPC |
|---|---|---|---|
| **F1** Attestation reports | TOCTOU: the normal world is changed after the check | TOCTOU-aware attestation, or attestation of the execution path (p. 47) | does not apply |
| **F2** Manifests | An application bypasses ROS, with sockets or shared memory | Access control in the operating system, as in [Privaros](topics/09-privaros.md) or SROS with AppArmor; or static analysis of the binaries (pp. 47–48) | does not apply |
| **F3** The sanitizer | It misses a face, or a hidden signal such as one bit in the stream header | None: hidden signals are out of scope (p. 48) | still applies |

Further points:
- Zero-day exploits on SROS, ROS 2, the kernel or PD-ROS itself are out of scope (p. 39). What kernel hardening can and cannot add: [bibliography note 5](bibliography/05-trustzone-kernel-hardening.md).
- TrustZone "has several known vulnerabilities" (p. 37, footnote, citing Cerdeira et al. 2020). The paper calls its use "merely illustrative": any trusted environment with similar features would do.
- Everything placed in the secure world enlarges the code that must be trusted.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What exactly is attested, and when? | pp. 38–39; Appendix A3, p. 47 |
| What does the citizen check in the audit trail? | p. 39 |
| What are factors F1–F3, and which ones does TZPC remove? | Appendix A3, pp. 47–48 |

## 5. References

`arm2009trustzone`, `nunes2021toctou`, `sailer2004ima`, `cerdeira2020sok`, `pillai2024privadome`. Course: *Internet of Things Security*, slides 4, 18, 32.
