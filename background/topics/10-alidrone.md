# AliDrone (`[61]`)

Liu, Hojjati, Bates, Nahrstedt, *AliDrone: Enabling Trustworthy Proof-of-Alibi for Commercial Drone Compliance*, IEEE ICDCS 2018. Cited by Privadome on p. 41.
Read first: [prior work on drone privacy](../02-drone-privacy-prior-work.md).
Slides: [7 problem](../../slides/pages/07-problem.md).

## 1. Overview

Some places are closed to drones. How can an operator prove that its drone did *not* enter one? GPS logs can be forged after the flight.
In AliDrone the drone's secure world signs its GPS positions during the flight. Together they form an *alibi*, which a trusted auditor checks.

## 2. How it works

1. **Zones.** Owners register circular no-fly zones with the auditor. Before a flight, the operator asks which zones are near its route.
2. **Signed positions.** The secure world reads the GPS receiver and signs position and time. The normal world encrypts the result for the auditor and stores it.
3. **Alibi.** After the flight, the auditor takes each pair of consecutive positions. Knowing the maximum legal speed, 100 mph, it computes everywhere the drone could have been in between: an ellipse with the two positions as foci. If no ellipse touches a zone, the drone was not there.
4. **Fewer signatures.** Signing is slow, so the drone signs rarely when it is far from any zone and often when it is near one.

## 3. Role in Privadome

Both systems use trusted hardware to let an honest drone prove something. The difference is *what*:
- AliDrone proves where the drone was not;
- PD-ROS proves what the drone did with its video.

A delivery drone must fly over streets and near homes, so staying out of forbidden zones does not protect the people it films on its way.
The paper describes AliDrone inaccurately, as a system for drone lanes ([errata](../../analysis/paper-errata.md) E8).

## 4. Limitations

- It says nothing about the camera.
- False GPS signals are out of scope (§§III-B, VII).
- Signing with a 2048-bit RSA key could not keep up with 5 positions per second on a Raspberry Pi 3 (Table II).

## 5. References

`liu2018alidrone`, `pillai2024privadome`.
