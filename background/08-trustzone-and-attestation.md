# ARM TrustZone, remote attestation and audit trails

Slides: [11 PD-ROS](../slides/pages/11-pdros.md), [6 STRIDE](../slides/pages/06-stride.md).

## 1. What it is

**ARM TrustZone** (ARM 2009).
- Each core runs two virtual processors, the *Normal world* and the *Secure world*. They switch through *monitor mode*, entered by the Secure Monitor Call (SMC) instruction or selected exceptions (§3.3.1, PDF p. 38).
- An NS bit on the bus marks non-secure accesses. A TrustZone Protection Controller (TZPC) can switch peripherals between secure and non-secure at run time (PDF pp. 54, 59).

**Trusty** (Android Open Source Project).
- A TEE operating system for Android on TrustZone, with a kernel derived from Little Kernel.
- "Each new app increases the area of the trusted computing base".

**Remote attestation** (*Internet of Things Security*, slide 4). A challenger verifies that a prover is in an expected state; a compromised state must show in the token.
- Roots of trust: secure boot and TPM measurements (*Internet of Things Security*, slides 26–29).
- Hybrid attestation with a small trusted component, e.g. TrustZone (*Internet of Things Security*, slide 32).

**TOCTOU** (*Internet of Things Security*, slide 18). Code can change between check and use, so "attestation cannot guarantee untampered code execution". Nunes et al. (2021) study this problem for remote attestation.

**Integrity measurement at load time.** The OS measures each application it launches and includes the measurements in the attestation report (Sailer et al. 2004, a TCG-based integrity measurement architecture).

## 2. How Privadome uses it

PD-ROS (§4, pp. 37–40):
1. The extended ROS 2 launcher stores each launched application's manifest in the secure world (p. 38).
2. Whenever an application is launched, the trusted audit logger attests the normal-world kernel, ROS 2 and SROS and stores the report in the audit trail (p. 38). As "is standard", the normal-world OS adds measurements of the applications it launches (p. 39, citing Sailer et al. 2004).
3. Sanitizer-FE subscribes to the camera topic `VideoFeed` and redirects frames through a secure monitor call to the **trusted sanitizer** in the secure world (box blur).
4. Sanitised frames are published on `PrivVideoFeed`, the only topic other applications subscribe to (pp. 38–39).
5. Audit-trail entries are time-stamped; on a citizen's query the secure world signs and sends the trail or a snippet (p. 38).

Goals (p. 37): G1 "Use only sanitized data" (camera data is never used unsanitized); G2 "Offer compliance proof" (convince a citizen that G1 holds).
Prototype: NVIDIA Xavier NX with Trusty (p. 39); artifact `PD-ROS/`, which lacks the stored and signed audit trail ([`analysis/artifact-review.md`](../analysis/artifact-review.md) R23).

## 3. Limitations and open points

The authors list three factors (Appendix A3, pp. 47–48):
- F1: TOCTOU on attested components;
- F2: applications bypassing SROS through raw system calls;
- F3: a trusted sanitizer that must catch covert signals, e.g. a single bit in the stream header.

Further points:
- Without TZPC, the camera is driven from the normal world, so raw frames pass through untrusted memory. The TZPC design confines them to the secure world (p. 48).
- Every addition to the secure world (sanitizer, logger) enlarges the trusted computing base (Trusty page). The paper notes that ARM TrustZone "has several known vulnerabilities" (p. 37, footnote, citing Cerdeira et al. 2020), calls its use of TrustZone "merely illustrative", and says PD-ROS can be built on any TEE with similar features.
- Zero-day exploits on SROS, ROS 2, the normal-world kernel or PD-ROS components are out of scope; SROS is assumed to mediate all application communication (p. 39).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What exactly is attested, and when? | pp. 38–39 |
| Why is TZPC relevant? | Appendix A3, p. 48 |
| What are factors F1–F3? | Appendix A3, pp. 47–48 |

## 5. References

`arm2009trustzone`, `android-trusty`, `nunes2021toctou`, `sailer2004ima`, `cerdeira2020sok`, `pillai2024privadome`. Course: *Internet of Things Security*, slides 4, 18, 26–29, 32.
