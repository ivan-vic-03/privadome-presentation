# Wi-Fly? (`[18]`)

Birnbach, Baker, Martinovic, *Wi-Fly?: Detecting Privacy Invasion Attacks by Consumer Drones*, NDSS 2017. Cited by Privadome on pp. 30, 31 and 41.
Read first: [prior work on drone privacy](../02-drone-privacy-prior-work.md).
Slides: [7 problem](../../slides/pages/07-problem.md).

## 1. Overview

A neighbour flies a consumer drone to your window and watches the live video. Wi-Fly? warns you with a cheap receiver, a Raspberry Pi, placed in the window.
It never decrypts anything: it only looks at the *strength* of the Wi-Fi signals it receives.

## 2. How it works

A flying drone has a clear line of sight to the window, and its signal behaves differently from that of a laptop behind a wall.

| Test | What it measures | What it shows |
|---|---|---|
| Short window, 0.1 s | The signal is almost constant | The sender is in free space, not indoors |
| Long window, 5–30 s | The signal changes | The sender is moving |

A sender that passes both tests is an approaching drone. The signal then rises (approach), stays high (surveillance) and falls (escape). An alarm goes off when the drone is within about 5 m.

In the trials at a secluded farmhouse, a DJI Phantom 3 was detected 48 to 60 m away (Table VI).

## 3. Role in Privadome

Wi-Fly? represents the methods that detect a spying drone from its radio link. The paper's reasons why they do not fit delivery drones are in [note 2](../02-drone-privacy-prior-work.md), §2.
One correction: the paper groups it with the methods that detect *filming* (p. 30). Wi-Fly? detects only that a drone is *near* ([errata](../../analysis/paper-errata.md) E11).

## 4. Limitations

- It needs Wi-Fi: a drone that is autonomous, or uses another radio link, is invisible.
- A drone with a zoom lens can film from outside the alarm distance (own analysis).
- It protects a window, not a person in the street.
- The test site was secluded, and the authors avoided other traffic on the channel. A city, with many networks, was not tested.

## 5. References

`birnbach2017wifly`, `pillai2024privadome`.
