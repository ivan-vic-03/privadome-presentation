# Detecting rogue drones and securing deliveries

Privadome references: `[21]`, `[22]`, `[26]`, `[49]`, `[70]`, `[79]`, `[84]` (all p. 41).
Slides: [7 problem](../../slides/pages/07-problem.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works say

**Detecting unauthorised drones**

| Ref | Work | Sensor | Result | Blind spot |
|---|---|---|---|---|
| `[21]` | Busset et al. 2015 | 120 microphones and a camera | 150 to 290 m, depending on the drone | Also records speech at 80 to 100 m |
| `[22]` | Case et al. 2008 | 24 microphones | Shows the direction of model aircraft | No range or accuracy measured |
| `[26]` | Church et al. 2018 | LiDAR | **[TO VERIFY]**: not obtained | **[TO VERIFY]** |
| `[70]` | Nguyen et al., *Matthan*, 2017 | Radio: vibrations of the drone in its Wi-Fi signal | 93.9% accuracy at 50 m, 84.9% at 600 m | Drones that send no radio signal |
| `[84]` | Rozantsev et al. 2015 | Camera on another aircraft | Average precision 0.75 on drones | Built to avoid collisions, not to protect people |

**Securing deliveries**

| Ref | Work | Problem | Idea | Tested |
|---|---|---|---|---|
| `[79]` | Ramesh et al., *SoundUAV*, 2019 | A false drone collects the parcel | Recognise each drone by the sound of its motors | In a sound booth, without propellers |
| `[49]` | Garg and Roy 2020 | Objects thrown at the drone | Hear them coming with an ultrasonic echo | On a bench, never in flight |

## 2. How Privadome uses them

- Detection covers what Privadome leaves out: drones outside the control of the regulator (p. 41).
- The delivery works protect the parcel and the drone; Privadome protects the people below.

None of these sensors could replace Privadome (own analysis). They show that a drone is there, not who operates it or what happens to its video.

**Are the citations right?** Yes. For `[49]` the paper cites the poster; the results above come from the full paper of the same workshop.

## 3. Limitations

- `[21]` shows that the cure can be worse than the disease: a network of such microphones could listen to conversations.
- The figures come from different drones, places and distances, so they cannot be compared with each other.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why can a radio detector miss a delivery drone? | `[70]` §1 |
| Why does detecting a drone not protect a bystander's privacy? | Section 2 |

## 5. References

`busset2015acoustic`, `case2008acoustic`, `church2018lidar`, `garg2020selfdefense`, `nguyen2017matthan`, `ramesh2019sounduav`, `rozantsev2015flying`, `pillai2024privadome`.
