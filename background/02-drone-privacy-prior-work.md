# Prior work on drone privacy

Slides: [7 problem](../slides/pages/07-problem.md).
This note is the map: one line per work, and why it does not solve the problem. The last column links to the full description.

## 1. What it is

| Work | What it does | Why it is not enough for a bystander and a delivery drone | Read more |
|---|---|---|---|
| **Wi-Fly?** (Birnbach et al. 2017) | Detects a drone that approaches a window, from its Wi-Fi signal strength | Sees that a drone is close, not what it films; needs a Wi-Fi link and a sensor in the window | [guide](topics/11-wifly.md) |
| **Nassi et al.** (2019, 2021) | Flickers a light on the target and looks for the trace in the encrypted video link | Needs a live video link to a pilot, over Wi-Fi | [bibliography 1](bibliography/01-fpv-detection-and-drone-sok.md) |
| **Privaros** (Beck et al. 2020) | The place a drone enters imposes a policy on its software | Protects places that register a policy, not a person walking by | [guide](topics/09-privaros.md) |
| **AliDrone** (Liu et al. 2018) | The drone proves that it stayed out of no-fly zones | Says where the drone was not, nothing about the camera | [guide](topics/10-alidrone.md) |
| **PROTC** (Liu and Srivastava 2017) | Protects the drone's sensors and motors from malicious software | Protects the drone, not the people below it | [bibliography 2](bibliography/02-airspace-tee-and-routing.md) |
| **Ding et al.** (2022) | Plans routes that hide which customer bought from which vendor | Protects customers, not bystanders | [bibliography 2](bibliography/02-airspace-tee-and-routing.md) |
| **Counter-drone sensors** | Detect rogue drones by sound, radio, vision or LiDAR | Detect presence, not what happens to the video | [bibliography 3](bibliography/03-counter-drone-and-delivery-security.md) |

## 2. How Privadome uses it

Section 6 (p. 41) gives three shortcomings of the methods based on the first-person-view (FPV) link:
1. they do not apply to autonomous drones, which may have no such link and no pilot on the ground;
2. they give the citizen no way to act on a violation, and are "not in any way tied to any regulatory framework";
3. they need the citizen's active participation: a detector in the window, or a light on the target.

They can also accuse the wrong drone: they "flag (as suspicious) drones that may otherwise be well-intentioned", because drones "routinely capture video footage" to navigate (p. 32).
Privadome turns this around: a well-intentioned drone can *prove* that it sanitised its video.

The two approaches complement each other. For a drone with an FPV link, the methods of Nassi et al. could replace PD-MPC, followed by PD-ROS (p. 41).

## 3. Limitations and open points

- Privadome inherits the opposite blind spot: it says nothing about unregistered or rogue drones (p. 33).
- The paper describes some of these works loosely: AliDrone ([errata](../analysis/paper-errata.md) E8) and the FPV methods (E11).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why does FPV detection not work for delivery drones? | §6, p. 41 |
| What does Privaros enforce, and for whom? | §6, p. 41 |
| Which work protects delivery customers rather than bystanders? | §6, p. 41 (Ding et al.) |

## 5. References

`birnbach2017wifly`, `nassi2019flicker`, `bennetanel2021spying`, `nassi2021gameofdrones`, `beck2020privaros`, `liu2018alidrone`, `liu2017protc`, `ding2022routing`, `pillai2024privadome`.
