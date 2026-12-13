# Nassi et al.: the flicker method and the survey (`[67]`, `[69]`)

- `[67]`: Nassi, Ben-Netanel, Shamir, Elovici, *Drones' Cryptanalysis: Smashing Cryptography with a Flicker*, IEEE S&P 2019. Cited by Privadome on pp. 30, 31, 32 and 41.
- `[69]`: Nassi, Bitton, Masuoka, Shabtai, Elovici, *SoK: Security and Privacy in the Age of Commercial Drones*, IEEE S&P 2021. Cited by Privadome on pp. 29, 30 and 41.

Page numbers: 1397–1414 are in `[67]`, 1434–1451 in `[69]`, 29–48 in Privadome.
Read first: [prior work on drone privacy](../02-drone-privacy-prior-work.md).
Slides: [7 problem](../../slides/pages/07-problem.md).

## 1. Overview

| | `[67]`, 2019 | `[69]`, 2021 |
|---|---|---|
| What it is | A method, tested on real drones | A survey ("SoK": systematisation of knowledge) |
| Question | Is this drone filming *me*? | Are drones and society protected from each other? |
| Answer | Flicker a light, and look for its rhythm in the encrypted video link | Not yet. A private person has no adequate defence against a spying drone |

**The privacy idea behind both.** A drone that takes a selfie and a drone that spies on a window can hover at the same point. What differs is where the camera looks, not where the drone is (p. 1397). Knowing that a drone is near is therefore not enough.

## 2. How it works

### The flicker method (`[67]`)

The drone sends live video to its pilot over encrypted Wi-Fi. This is the first-person-view (FPV) link.
Encryption hides the content, but not the size and the arrival time of the packets (p. 1401).
Video compression mostly sends what changed since the last picture, so a change in the scene makes the stream grow for a moment (pp. 1399, 1403).

```mermaid
flowchart LR
  L["Light on the target\nflickers 3 times per second"] --> C["Camera sees\n6 changes per second"]
  C --> E["Compression sends\n6 bursts per second"]
  E -- "encrypted Wi-Fi" --> P["Pilot"]
  E -. "packet sizes and times" .-> R["Receiver near the target\nfinds the rhythm: 6 per second"]
```

1. **Find the video link.** The sender moves, and its traffic follows a video frame rate (24, 25 or 30 per second). With 4 s of traffic from moving devices, all 200 drone samples were recognised, and 5 of the 200 others were mistaken for drones (Table VI, p. 1413).
2. **Flicker a light** on the target: an LED strip, a smart bulb, or a window film that turns opaque.
3. **Look for twice that rate.** Both "on" and "off" are changes, so 3 flickers give 6 bursts (p. 1403).
4. **Compare** the rhythm before and after the light started. If it grew beyond a threshold, the drone is filming the target (p. 1408).

No key is found and nothing is decrypted. The title says "cryptanalysis"; the survey calls it a "side-channel attack" (p. 1437).

| Test | Result | Page |
|---|---|---|
| Visible light, camera at 2× zoom | Trace still visible at 50 m | 1404 |
| Hidden light: two colours the eye cannot tell apart | Works up to 15 m | 1407 |
| A house (neighbour's drone 30 m away) and a moving car | Detected in 2 to 3 s, with a false positive rate that falls below 0.1 | 1408–1410 |
| Position of the drone, from four LED strips | Average error on each axis: 3.5 m after 2 s, 1.2 m after 30 s | 1406 |

### The survey (`[69]`)

It studies attacks *on* drones and attacks *with* drones. Laws and rules are left out on purpose (p. 1435).
For a private person the main threat is spying: filming, and also following a phone by its Wi-Fi address (pp. 1441–1442, 1447).
The defence has three steps (pp. 1442–1443). The last column is the verdict for a private person (p. 1447):

| Step | Question | Examples | Good enough for a private person? |
|---|---|---|---|
| Detection | Is there a drone? | Radar, radio, cameras, microphones | No |
| Assessment | Is it hostile? | Remote identification, the flicker method | No |
| Interdiction | How do I stop it? | Nets, bullets, jammers | Nets and bullets, if the law allows them |

"Good enough" means on the market, cheap, easy to use, safe in a town, accurate and hard to evade.
**The flicker method in this scale** (Table II, p. 1443): accurate and cheap, but at readiness level 5 of 9, and easy to evade because it is "currently only effective for Wi-Fi FPV drones" (p. 1446).

**Conclusions.**

- "[I]ndividuals are not yet adequately protected against drones used for spying (video streaming and tracking)" (p. 1447).
- There is a trade-off: the security and privacy of drones cannot be improved to the maximum without lowering those of society, and vice versa (p. 1448). The flicker method shows it well (own analysis): the survey lists it as an *attack* on the drone (Table I, p. 1439) and as a *defence* for people (Table II, p. 1443).

## 3. Role in Privadome

A citizen can ask three different questions (own analysis):

| Question | Answered by |
|---|---|
| Is a drone near me? | [Wi-Fly?](11-wifly.md) `[18]` |
| Is it filming me? | The flicker method `[67]`; PD-MPC |
| What happens to the video? | PD-ROS |

**`[67]` is the earlier method that Privadome compares itself with.** In short: it does not work on autonomous drones, it stops at the alarm, and the citizen must take an active part (p. 41; details in [note 2](../02-drone-privacy-prior-work.md), §2). It would also flag honest drones, which film in order to navigate (p. 32).

| | Flicker method | PD-MPC |
|---|---|---|
| Works on | Drones with a Wi-Fi video link, registered or not | Registered drones, with or without a pilot |
| Needs | A light on the target and a Wi-Fi receiver | A phone, and a regulator that knows where the drones are |
| Shows | That the target *is* in the video | That the citizen's position falls in the computed field of view |

The last row is own analysis: one method observes, the other computes from what the drones report.
The two can be combined: find the drone with the flicker, then ask it for the audit trail of PD-ROS (p. 41).

**`[69]` is cited for the motivation** (pp. 29, 30). Two of its research directions come close to Privadome (own analysis, p. 1448): an "Internet-based remote drone identification platform that provides information about nearby drones", and methods for autonomous drones "not based on utilizing the FPV channel". Privadome adds two things: the citizen's position stays secret, and the solution rests on regulation, which the survey left out.

**Are the citations right?** Two remarks:

- `[67]` does not "apply to any FPV-based drones" (p. 41), only to those with Wi-Fi ([errata](../../analysis/paper-errata.md) E11).
- `[69]` is listed among the studies that "have shown that citizens perceive drones as a threat to their privacy" (p. 29). It did not ask citizens: for this point it cites Wang et al. 2016 (p. 1442), which is Privadome's own reference `[96]`.

## 4. Limitations

**`[67]`**

- It cannot read other radio links without knowing how they encode the signal (p. 1410), and it sees nothing if the drone sends no video.
- A spy can evade it with a constant data rate, or with a second camera that records on board. The authors answer that no commercial drone of the time offered the first, and that the second fails on a moving target (p. 1410).
- The "100 meters" of the introduction (p. 1398) is a projection for a 4× zoom. The measured distance is 50 m, with a lit square of 2.5 m per side (p. 1404).
- The alarm threshold was set so that every recorded attack is detected (p. 1410), so the perfect detection rate is not an independent result (own analysis). In the car test some false positive curves stay, or climb back, between 0.1 and 0.2 (Fig. 20c).
- A light suits a window or a car, less a person who walks (own analysis).

**`[69]`**

- It covers commercial drones below 150 m, and technology only (p. 1435).
- The grades are the judgement of the authors, who also grade their own method (own analysis). Text and table differ on it: half marks for cost and environment on p. 1446, full marks in Table II.

Related papers by the same group, `[17]` and `[68]` (the second not obtained): [bibliography note 1](../bibliography/01-fpv-detection-and-drone-sok.md).

## 5. References

`nassi2019flicker`, `nassi2021sok`, `pillai2024privadome`.
