# FPV spying-drone detection and commercial drone SoK

Privadome references: `[17]`, `[18]`, `[67]`, `[68]`, `[69]` (cited on pp. 29–32, 41).
Existing overview: [`../02-drone-privacy-prior-work.md`](../02-drone-privacy-prior-work.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works teach

| Ref | Paper | Target / Assumption | Mechanism | Headline result |
|---|---|---|---|---|
| `[18]` | Birnbach, Baker, Martinovic, *Wi-Fly?*, NDSS 2017 | Consumer Wi-Fi drone approaching a home window ($d_s = 1\text{–}2\text{ m}$) | Window-mounted Raspberry Pi + Wi-Fi adapter monitors RSS std-dev across short ($0.1\text{ s}$) and long ($5\text{–}30\text{ s}$) windows to separate free-space flight from indoor multipath and classify Approach / Surveillance / Escape | Detected all 9 LOS Phantom 3 runs at `48.65–60.22 m` (`>48 m` worst case) and triggered proximity alert within `5 m` (secluded UK farmhouse, zero Wi-Fi cross-traffic; Table VI, p. 13) |
| `[67]` | Nassi, Ben-Netanel, Shamir, Elovici, *Drones' Cryptanalysis – Smashing Cryptography with a Flicker*, IEEE S&P 2019 | WPA2-encrypted **Wi-Fi** FPV drone filming a Point of Interest (POI) | Passively extracts L2 packet sizes into ms bitrate; classifies FPV channel via RSSI + FPS FFT (`24/25/30 Hz`); flickers LED/smart film/projector at $f_s \in [1,6]\text{ Hz}$, creating a VBR bitrate watermark at $2f_s$; adds single-receiver 3D localization via 4-edge LED board | FPV classifier: `100%` TPR, `1.5%` FPR in `5 s` (Table VI, p. 17). House (`30 m`) & car trials: `TPR = 1.0`, `FPR < 0.1` in `2–3 s` (§XI, pp. 12–14). Measured range `50 m` (`15 m` covert smart bulb; `100 m` is an optical extrapolation). 3D localization prose RMSE `3.5 m` (2 s) to `1.2 m` (30 s) |
| `[17]` | Ben Netanel, Nassi, Shamir, Elovici, *Detecting Spying Drones*, IEEE S&P Mag. 19(1), pp. 65–73, Jan/Feb 2021 | Same WPA2 Wi-Fi FPV spying threat as `[67]` | Magazine condensation of `[67]` (same demos and drones); drops the FPV classifier and 3D localization, and adds a **minimum snooping time (`MST`)** parameter in Algorithm 2 (p. 69) to ignore brief accidental passes | Detects spying in `2 s`; combined house+car ROC achieves `AUC = 0.96` with `TPR = 1.0` at `FPR = 0.05` (pp. 65, 70–71) |
| `[68]` | Nassi, Ben-Netanel, Shamir, Elovici, *Game of Drones – Detecting Spying Drones Using Time Domain Analysis*, CSCML 2021 (LNCS 12716) | Encrypted FPV drone video channel | **[TO VERIFY]** — Springer proceedings PDF (`10.1007/978-3-030-78086-9_10`) was not downloadable. Note: `arXiv:1801.03074` (*Game of Drones – Detecting Streamed POI from Encrypted FPV Channel*, 2018) is an earlier preprint of `[67]`, not `[68]` | **[TO VERIFY]** |
| `[69]` | Nassi, Bitton, Masuoka, Shabtai, Elovici, *SoK: Security and Privacy in the Age of Commercial Drones*, IEEE S&P 2021, pp. 1434–1451 | Commercial micro/mini/small drones `<150 m` altitude | Systematizes both "securing drones from society" (§II) and "securing society from drones" (§III) across a 3-step pipeline (Detection/Tracking, Assessment, Interdiction) plus a survey of `33` commercial counter-drone vendors (Table III) | Concludes **individuals are not adequately protected** against spying (§III-D3, p. 1447); rates flicker detection `[67]` ineffective overall because it works only on Wi-Fi FPV (p. 1446); flags autonomous drones and Internet-based Remote ID as open gaps (§III-D4, p. 1448) |

### Key technical details worth remembering

- **Wi-Fly? (`[18]`, pp. 4–14)**:
  - Calibrates a 30 s noise baseline $\sigma$ from home AP beacons and requires both $s(w_s) < \sqrt{2}\,\sigma$ (free-space stability over `0.1 s`) and $s(w_l) > \sqrt{2}\,\sigma$ (sustained motion over `5–30 s`).
  - Experimental quirk (§VII, p. 10): on the DJI Phantom 3 the authors accidentally captured only the `40 pkt/s` control link instead of video, so movement/phase/proximity were tested on Phantom 3 while the short-window free-space test used Parrot Bebop (`~400 pkt/s`).
  - Channel hopping across 11 Wi-Fi channels cut capture rates to `50–250 pkt/s`, so channel hopping was disabled and tests ran at an isolated farmhouse with zero Wi-Fi cross-traffic (§VI-A, §IX).
- **Drones' Cryptanalysis (`[67]`, pp. 1397–1414) and Detecting Spying Drones (`[17]`, pp. 65–73)**:
  - Inter-frame H.264 VBR compression creates a byte spike on *both* rising and falling flicker edges, so a stimulus at $f_s$ watermarks the encrypted bitrate at **$2f_s$**.
  - Because `24 FPS` video has a `12 Hz` Nyquist limit, $f_s$ is capped at `6 Hz` (`[67]`, §VII).
  - Combining LEDs (strong SNR in darkness) with smart window film (strong SNR in daylight) covers 24-hour ambient light (`0–1,000 lux`), while frequencies above `6 Hz` resist wind noise up to `15 km/h` (`[17]`, pp. 68–69; `[67]`, §X).
  - Covert operation is much weaker: IR LEDs show up clearly on the drone's controller screen, and a human-invisible BLE smart-bulb luma flicker (`2.3 Hz`, $\Delta Y = 5$) maintains `SNR > 1` only up to `15 m` (`[67]`, §IX).
  - Own analysis of `[67]` Table VII (p. 1414): the columns labeled `Error x (m), y (m), z (m)` list squared errors (`8.1–16.5`, matching $(\Delta_{\text{real}} - \Delta_{\text{pred}})^2$) rather than linear errors in meters, whose square roots match the prose `3.5 m` RMSE (§VIII-C).
- **SoK (`[69]`, pp. 1434–1451)**:
  - Core thesis (§IV, p. 1448): **drone security/privacy and societal security/privacy are in fundamental tension** — hardening FPV links (e.g., proprietary OcuSync or constant-bitrate video) protects the operator but defeats flicker-based spy detection.
  - Explicitly calls out two directions directly anticipating Privadome (§III-D4, p. 1448): (1) an **Internet-based Remote ID platform** so citizens can learn what drones operate nearby, and (2) detection methods for **fully autonomous drones** *"not based on utilizing the FPV channel"*.

## 2. How Privadome uses and connects to them

- **Where cited**: pp. 29 (`[69]`), 30 (`[17, 18, 67, 68]` and `[69]`), 31 (`[18, 67]`), 32 (`[67]`), and Section 6 p. 41 (full comparison of `[17, 18, 67, 68, 69]`).
- **What Privadome gets right**:
  - Correctly identifies the three structural gaps of FPV detection (p. 41): inapplicable to fully autonomous delivery drones without an FPV downlink; provides no compliance auditing or regulatory recourse; requires active citizen participation (window hardware or physical perturbation).
  - Correctly notes the complementarity (pp. 30, 41): FPV methods apply to unregulated consumer drones, and could serve as a front-end to `Pd-Ros` in place of `Pd-Mpc` when an FPV link exists.
  - `[69]` directly motivates Privadome's research gap: Privadome realizes the SoK's Internet-based Remote ID idea while adding **citizen location privacy (`Pd-Mpc`)** and **TEE-attested sanitization auditing (`Pd-Ros`)**, breaking the SoK's adversarial standoff within the regulated delivery sector.
- **Citation imprecisions spotted (own analysis)**:
  - **Wi-Fly? (`[18]`) grouped as FPV-capture detection (p. 30)**: Privadome writes that `[17, 18, 67, 68]` *"aim to detect if the drone has captured a citizen's footage in the first-person view"*. Wi-Fly does **not** detect camera orientation or whether the citizen is filmed — it only detects RF approach and `<5 m` proximity to a window (and its main Phantom 3 trials captured only the control link).
  - **"Apply to any FPV-based drones" (p. 41)**: All three verified papers (`[17, 18, 67]`) work **only on Wi-Fi FPV** links, not proprietary RF FPV protocols such as DJI OcuSync or Lightbridge (`[67]` §XIII; `[69]` p. 1446).
  - **Incidental passes and `[17]`**: Privadome (p. 32) critiques `[67]` for flagging well-intentioned drones during routine navigation; `[17]` (the 2021 magazine adaptation of `[67]`) explicitly added `MST` (minimum snooping time, p. 69) to tolerate brief passes, though it still cannot distinguish a hovering legitimate drone from a spy.
  - **Bibliographic check**: Privadome's `[17]` citation (`IEEE Security and Privacy, 19(1), 2021`) is accurate (Jan/Feb 2021 is Issue 1, printed pp. 65–73; author surname is printed unhyphenated `Ben Netanel`). On p. 30, `[69]` is cited for privacy concerns impeding delivery-drone adoption, although `[69]` is a technical S&P SoK rather than a user-perception study (unlike `[24, 96, 107]`).

## 3. Limitations, gaps and Q&A takeaways

- **If asked "Why can't citizens just run Wi-Fly or flicker detection instead of trusting a regulator?"**:
  1. Delivery drones fly autonomously (or over cellular/proprietary links), not over Wi-Fi FPV — `[69]` itself explicitly marks Wi-Fi FPV detection ineffective and calls for non-FPV methods for autonomous drones.
  2. Even on Wi-Fi drones, Wi-Fly only detects `<5 m` window proximity (useless outdoors or against zoom lenses), and covert flicker works only to `15 m`.
  3. Neither method tells a citizen *whether* footage was sanitized or deleted — they flag every legitimate delivery drone flying by.
- **If asked about `[69]`'s security-vs-privacy tension**: Privadome resolves it only for **regulated commercial fleets** via cooperative Remote ID + MPC + TEE auditing; **unregulated / rogue FPV drones** still fall back to detection methods like `[18, 67]` and counter-drone sensors ([Note 3](03-counter-drone-and-delivery-security.md)).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why does a `3 Hz` LED flicker create a `6 Hz` watermark in `[67]`? | `[67]` §VII; `[17]` pp. 67–68 (both on and off edges trigger VBR bursts) |
| What does Wi-Fly (`[18]`) actually detect, and why is Privadome's p. 30 grouping slightly loose? | `[18]` §V, §VII (window RF proximity `<5 m`, not camera FoV capture) |
| Which two gaps in `[69]` does Privadome directly answer? | `[69]` §III-D3–D4, pp. 1447–1448 (autonomous non-FPV detection; Internet Remote ID) |

## 5. References

`bennetanel2021spying`, `birnbach2017wifly`, `nassi2019flicker`, `nassi2021gameofdrones`, `nassi2021sok`, `pillai2024privadome`.
