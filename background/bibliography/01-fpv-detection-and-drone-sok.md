# Detecting spying drones from their video link

Privadome references: `[17]`, `[18]`, `[67]`, `[68]`, `[69]` (pp. 29–32, 41).
Read first: [prior work on drone privacy](../02-drone-privacy-prior-work.md).
Slides: [7 problem](../../slides/pages/07-problem.md).

## 1. What the cited works say

| Ref | Work | Idea | Result |
|---|---|---|---|
| `[18]` | Wi-Fly?, NDSS 2017 | Watch the signal strength near a window | Full description: [guide](../topics/11-wifly.md) |
| `[67]` | Nassi et al., *Drones' Cryptanalysis*, IEEE S&P 2019 | Flicker a light on the target and look for its rhythm in the encrypted video traffic | Full description: [guide](../topics/13-nassi-flicker-and-survey.md) |
| `[17]` | Ben Netanel et al., *Detecting Spying Drones*, IEEE Security & Privacy 2021 | Magazine version of `[67]`; adds a minimum filming time, to ignore drones that only pass by | Detects in 2 s |
| `[68]` | Nassi et al., *Game of Drones*, CSCML 2021 | **[TO VERIFY]**: not obtained | **[TO VERIFY]** |
| `[69]` | Nassi et al., *SoK: Security and Privacy in the Age of Commercial Drones*, IEEE S&P 2021 | Survey of attacks by and on drones | Full description: [guide](../topics/13-nassi-flicker-and-survey.md) |

## 2. How Privadome uses them

- They are the "existing approaches" of the problem statement. The three shortcomings are in [note 2](../02-drone-privacy-prior-work.md), §2.
- The survey `[69]` gives the motivation; two of its research directions come close to Privadome ([guide](../topics/13-nassi-flicker-and-survey.md), §3).

**Are the citations right?** Mostly. The paper says that these methods detect filming and work on "any FPV-based drones". Wi-Fly? detects only presence, and the flicker method works only over Wi-Fi ([errata](../../analysis/paper-errata.md) E11).

## 3. Limitations

- The methods do not see drones that are autonomous or use another radio link.
- They say that a drone is filming, not what happens to the video.
- They remain the better tool for the drones Privadome leaves out: unregistered ones with a pilot and a Wi-Fi video link.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| How can encrypted video reveal what a drone films? | [Guide](../topics/13-nassi-flicker-and-survey.md), §2 |
| Which research directions of `[69]` come close to Privadome? | [Guide](../topics/13-nassi-flicker-and-survey.md), §3 |

## 5. References

`bennetanel2021spying`, `birnbach2017wifly`, `nassi2019flicker`, `nassi2021gameofdrones`, `nassi2021sok`, `pillai2024privadome`.
