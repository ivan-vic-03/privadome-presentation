# Prior work on drone privacy

Slides: [7 problem](../slides/pages/07-problem.md).

## 1. What it is

Prior work falls into three groups.

- **Detecting spying drones** from their first-person-view (FPV) video link:
  - Wi-Fly measures the signal strength of the drone–controller link with off-the-shelf hardware (Birnbach et al. 2017), with a window-mounted sensor (paper, p. 41).
  - Nassi et al. perturb the observed object, e.g. by shining light on it, and look for the change in the encrypted FPV channel (paper, p. 41). The SoK describes a flickering-LED watermark on the FPV bitrate (Nassi et al. 2021, PDF p. 13).
  - The SoK of Nassi et al. (2021) notes that the flicker method "is currently only effective for Wi-Fi FPV drones". Fully autonomous drones need methods "not based on utilizing the FPV channel" (PDF pp. 13, 15).
- **Enforcing policy on drones**:
  - Privaros applies mandatory access control on ROS to enforce host airspaces' privacy policies on delivery drones (Beck et al. 2020; same group as Privadome).
  - AliDrone signs GPS readings in the secure world, as a proof of alibi that the drone stayed out of no-fly zones (Liu et al. 2018). The proofs are encrypted for an auditor and kept in normal local storage, not in the enclave as the paper says ([errata](../analysis/paper-errata.md) E8).
- **Privacy of the delivery service itself**: Remote ID broadcasts let observers "link customers with their purchases", and privacy-aware routing reduces this (Ding et al. 2022).

## 2. How Privadome uses it

- §6 (p. 41) lists three shortcomings of FPV detection:
  - it does not apply to autonomous drones without an FPV link or a ground-based operator;
  - it gives the citizen no way to act on a violation and is "not in any way tied to any regulatory framework";
  - it needs active participation (window detectors, perturbing the observed object).
- The paper suggests a synergy: FPV detection could replace PD-MPC for FPV drones, followed by PD-ROS (p. 41).
- Privadome borrows Privaros' observation that ROS applications can bypass ROS abstractions (p. 39, factor F2).

## 3. Limitations and open points

- Detection-based methods "flag (as suspicious) drones that may otherwise be well-intentioned", because drones "routinely capture video footage" for navigation (p. 32). Privadome instead lets well-intentioned drones *prove* sanitisation.
- Privaros protects host airspaces and AliDrone owners of no-fly zones, not individual citizens (p. 41; `liu2018alidrone`).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why does FPV-based detection not work for delivery drones? | §6, p. 41; SoK PDF p. 15 |
| What does Privaros enforce, and for whom? | §6, p. 41 |
| Which work studies the privacy of delivery customers rather than bystanders? | §6, p. 41 (Ding et al.) |

## 5. References

`birnbach2017wifly`, `nassi2019flicker`, `nassi2021gameofdrones`, `bennetanel2021spying`, `nassi2021sok`, `beck2020privaros`, `liu2018alidrone`, `ding2022routing`.
