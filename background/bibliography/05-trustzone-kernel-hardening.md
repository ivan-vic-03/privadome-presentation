# Protecting the normal-world kernel from the secure world

Privadome references: `[14]`, `[50]` (pp. 38–39).
Read first: [PD-ROS, TrustZone and attestation](../08-trustzone-and-attestation.md).
Slides: [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works say

PD-ROS measures the kernel when an application starts. What happens *after* the measurement goes unnoticed (factor F1, TOCTOU).
These two works close part of that gap: the secure world watches the kernel while it runs.

| | TZ-RKP `[14]` (Azab et al., CCS 2014) | SPROBES `[50]` (Ge et al., MoST 2014) |
|---|---|---|
| Idea | Critical operations of the kernel, such as changes to the page tables, must be approved by the secure world | The same, by replacing 12 instructions of the Linux kernel with calls to the secure world |
| Stops | Changing or injecting kernel code | Changing or injecting kernel code |
| Does not stop | Attacks that reuse kernel code or change only its *data* | The same |
| Tested on | Galaxy Note 3; 0.19% to 7.65% slower on nine benchmarks | An emulator |

## 2. How Privadome uses them

- Page 39 says that such methods "also apply to our setting". They would reduce the risk F1 on a chip without [TZPC](../topics/05-arm-tzpc.md).
- The same page says they "attempted to harden" the kernel "against zero-day exploits". They succeed only in part: in TZ-RKP's own test two exploits still changed kernel data ([errata](../../analysis/paper-errata.md) E12).

## 3. Limitations

- Both protect the kernel only. A flaw in ROS 2, in SROS or in Sanitizer-FE remains open (own analysis).
- The monitoring code runs in the secure world and enlarges the trusted code.
- With TZPC the question mostly disappears: the kernel never sees the raw video (p. 48).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What does attestation at launch miss? | Appendix A3, p. 47 |
| Why do they stop zero-day exploits only in part? | `[14]` §6 |

## 5. References

`azab2014tzrkp`, `ge2014sprobes`, `pillai2024privadome`.
