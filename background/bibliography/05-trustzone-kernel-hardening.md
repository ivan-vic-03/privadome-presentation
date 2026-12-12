# TrustZone-based normal-world kernel hardening

Privadome references: `[14]`, `[50]` (cited on pp. 38–39).
Existing overview: [`../08-trustzone-and-attestation.md`](../08-trustzone-and-attestation.md).
Slides: [6 STRIDE](../../slides/pages/06-stride.md), [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works teach

Both papers use ARM TrustZone's secure world to mediate normal-world MMU and control-register transitions in **real time**, avoiding periodic-scanner TOCTTOU blind spots and hypervisor TCB bloat.

| Dimension | TZ-RKP `[14]` — Azab et al., ACM CCS 2014, pp. 90–102 | SPROBES `[50]` — Ge, Vijayakumar, Jaeger, IEEE MoST 2014 (`arXiv:1410.7747`, 10p) |
|---|---|---|
| **Protection goal** | Real-time kernel code integrity + page-table integrity + return-to-user prevention + **kernel data double-mapping prevention** (commercially deployed in Samsung KNOX TIMA on Galaxy Note 3 & S5) | **Kernel code integrity only** (prevents unauthorized kernel code execution/injection without modifying OS source) |
| **Mechanism** | Runs in TrustZone **monitor mode (PL2)**; replaces all `MCR`/`LDC` writes to `SCTLR`/`TTBR`/`DACR`/`NMRR`/`PRRR` with `SMC` hooks; write-protects all page tables and tracks every 4 KB physical frame in a secure-world `physmap`; hooks Linux `slub` allocator to stop kernel-data double-mapping; groups contiguous L2 PTE updates and defers fork protection (§4–5) | Secure-world trustlet transparently overwrites **12 instructions** in Linux 2.6.38 with `SMC` breakpoints (`6` `SCTLR` writes, `4` `TTBR` writes, `1` `TTBCR` write, `1` first instruction of `abort_handler` at `0xffff0000`) to enforce 5 invariants: PXN on user pages, `SCTLR.WXN`, validated `TTBR`, mediated PTE updates, MMU always on (§IV–VII) |
| **Evaluation platform & overhead** | Real hardware (Samsung Galaxy Note 3, Snapdragon MSM8974, Linux 3.4): `~2,000` cycles/world-switch; 9 benchmarks **`+0.19%` to `+7.65%`** (Table 2, p. 99); boot `+11.9%` (`21.72 → 24.30 s`); 12 app loads `+0.15 s` to `+0.52 s` (**Camera worst**: `2.07 → 2.59 s`, `+25.1%`, Table 3, p. 100) | **Emulator only** (ARM Fast Models 8.1, Cortex-A15, Linux 2.6.38, no cycle/cache modeling): `5,611` secure instructions/SPROBE hit; `TTBR` `<2%`, post-boot page faults `~6.5%`, total runtime **`<10%` of executed instructions** (~`25%` during boot, Table I, p. 9) |
| **What it DOES block** | Code injection, kernel binary modification, return-to-user (`vroot`), kernel-data user double-mapping (`Motochopper`) (Table 1, pp. 98–99) | Live kernel code injection / kernel text tampering and MMU-disable/W$\oplus$X bypasses |
| **What it DOES NOT block** | **Explicitly excludes data-only kernel exploits & kernel ROP**: TZ-RKP's own §6 (p. 99) demonstrates `/dev/mem` and `CVE-2013-6432` (`ping_recvmsg`) **still succeed in overwriting kernel data** via `copy_from_user`! Also excludes arbitrary LKMs | **Explicitly excludes kernel ROP, data-only exploits, and kernel-data double-mapping** (§V, pp. 4–5); **no LKM support**; old 32-bit Linux 2.6.38; no multi-core race analysis for temporary instruction restoration |

## 2. How Privadome uses and connects to them

- **Where cited**:
  - p. 38 (`[14]`): *"normal world attestation (e.g., as in Knox [14])"*.
  - p. 39 (`[14, 50]`): *"Prior work has attempted to harden the normal world kernel against zero-day exploits [14, 50] ... Those methods also apply to our setting."*
- **Comparison with PD-ROS's attestation-only model**:
  - Without TZPC, `Pd-Ros` relies on **point-in-time integrity measurements** at boot and application launch stored in a Trusty TA audit log (pp. 38–39). It provides **zero runtime enforcement** against post-measurement normal-world kernel compromise (factor F1: TOCTOU, Appendix A3, p. 47).
  - By contrast, TZ-RKP (`[14]`) and SPROBES (`[50]`) provide **continuous, event-driven runtime mediation** of MMU/page-table transitions from TrustZone.
- **Citation audit (own analysis)**:
  - **Imprecise p. 38 framing of `[14]`**: TZ-RKP is a **real-time runtime kernel-protection** hypervisor replacement inside Samsung KNOX/TIMA, not primarily a remote-attestation protocol.
  - **Overstated p. 39 "against zero-day exploits" claim**: Neither `[14]` nor `[50]` hardens a kernel against zero-day exploits in general. Both explicitly leave **data-only kernel zero-days** (such as `CVE-2013-6432`, tested directly in `[14]` §6) and **kernel ROP** out of scope — either of which could subvert SROS/AppArmor policy data structures or redirect camera buffers in `Pd-Ros` without modifying kernel code!
  - **Deployability gap for `[50]`**: SPROBES is an emulator-only 32-bit Linux 2.6.38 prototype with no LKM support, far from drop-in for `Pd-Ros`'s 64-bit 6-core Jetson Xavier NX (Linux 4.9 L4T). Moreover, `[14]` Table 3 shows that the **Camera app** incurred TZ-RKP's largest load-time penalty (`+25.1%`) due to camera display-driver I/O memory allocation — directly relevant to a camera-heavy drone stack.
  - **User-space blind spot**: Neither kernel-hardening paper protects **user-space zero-days** in ROS 2, DDS, SROS, or `Sanitizer-FE` itself.
  - **Minor bibliographic discrepancy**: Privadome `[50]` truncates the paper's title to *"...on the TrustZone"* (omitting the final word *"Architecture"*).

## 3. Limitations, gaps and Q&A takeaways

- **Why TZPC hardware isolation (Appendix A3, p. 48) is much cleaner than kernel hardening**: On a TZPC-equipped SoC, assigning the camera directly to the secure world removes the normal-world kernel and `Sanitizer-FE` from the video path altogether (eliminating factors F1 and F2). Without TZPC, bolting on TZ-RKP (`[14]`) closes *code-modification* TOCTTOU attacks at modest CPU cost (`<8%`), but still leaves data-only kernel exploits, kernel ROP, and user-space ROS 2 exploits open.
- **TCB trade-off**: TZ-RKP runs in monitor mode (PL2/EL3), expanding the highest-privilege TrustZone TCB and requiring vendor-signed kernels — reinforcing Privadome's own Footnote 3 caveat (p. 37, citing Cerdeira et al. `[23]`).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| How do TZ-RKP (`[14]`) and SPROBES (`[50]`) differ from `Pd-Ros`'s attestation? | `[14]` §4, `[50]` §IV (continuous SMC page-table mediation vs. launch-time measurement) |
| Why is Privadome's p. 39 claim that `[14, 50]` harden against "zero-day exploits" overstated? | `[14]` §2, §6 (`CVE-2013-6432` still overwrites kernel data; ROP out of scope); `[50]` §V (code integrity only) |
| Which Android app hit TZ-RKP's worst load-time overhead, and why does it matter for `Pd-Ros`? | `[14]` Table 3, p. 100 (Camera `+25.1%` from display/camera I/O memory allocations) |

## 5. References

`azab2014tzrkp`, `ge2014sprobes`, `arm2009trustzone`, `cerdeira2020sok`, `nunes2021toctou`, `pillai2024privadome`.
