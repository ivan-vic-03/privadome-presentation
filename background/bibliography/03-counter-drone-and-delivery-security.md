# Counter-drone detection and delivery-drone security

Privadome references: `[21]`, `[22]`, `[26]`, `[49]`, `[70]`, `[79]`, `[84]` (all cited in Section 6, p. 41).
Slides: [7 problem](../../slides/pages/07-problem.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works teach

Section 6 (p. 41) cites these works in two groups: **rogue-drone detection** outside regulatory purview (`[21, 22, 26, 70, 84]`) and **delivery-drone operational security** (`[49, 79]`).

### A. Rogue-drone detection (acoustic, RF, vision, LiDAR)

| Ref | Paper | Modality | Mechanism & hardware | Headline results | Key limitations |
|---|---|---|---|---|---|
| `[21]` | Busset et al., SPIE Vol. 9647, 2015 | Acoustic camera | Distran Omni360 **120-element spherical mic array** + wide-angle/Ladybug optical camera; `60 Hz` full-sphere SPL phase imaging + particle filter tracking + digital fixed beamformer | Max detection near traffic road (Table 1, p. 6): Parrot AR Drone 2.0 **`150 m`**, DJI F450 **`160 m`**, DJI Phantom 2 **`290 m`** (Abstract summarizes `160–250 m`). Extracts ~`4 kHz` rotor tones at `~140 m` and intelligible **human speech at `80–100 m`** | No accuracy/FPR metrics reported (on readable pp. 1–3, 6, 8; pp. 4, 5, 7 are blank in text extraction); industrial hardware; 3D requires multiple arrays; **80–100 m speech capture poses severe bystander audio-privacy risks** |
| `[22]` | Case, Zelnio, Rigling, IEEE NAECON 2008, pp. 110–113 | Linear acoustic array | `$3,768` DIY rig: 24 condenser mics (`10 in` line) + MOTU 24-ch board + Mac G4 / MATLAB; chirp TDOA self-calibration; `450 Hz–3 kHz` band-pass, `8 kHz` downsample, `1°` delay-and-sum beamforming waterfall | Qualitative waterfall plots on RC **fixed-wing airplanes** in an open field; **zero quantitative range, accuracy, or latency metrics** | Severe spatial aliasing (**grating lobes `>700 Hz`** inside passband); 1D azimuth only; offline MATLAB, no multi-drone separation or classifier; manual chirp recalibration on move |
| `[26]` | Church, Grebe, Matheson, Owens, SPIE Vol. 10636, 2018 | LiDAR | **[TO VERIFY]** — SPIE PDF (`10.1117/12.2304348`) was not downloadable | **[TO VERIFY]** | **[TO VERIFY]** |
| `[70]` | Nguyen et al., **Matthan**, ACM MobiSys 2017, pp. 211–224 | Passive RF | USRP B200 mini (`100 kHz`) + `20 dBi` directional antenna (`21°` beam) + offline MATLAB; 6-evidence fusion detecting **body shifting** (`<5 Hz`, 64-scale Mexican hat wavelet + DTW) and **propeller vibration** (`20–140 Hz` in Table 1, STFT) imprinted on Wi-Fi RF | Bebop `50 m` urban (10 s window): **`93.9%` acc / `92.2%` prec / `95.6%` rec**; `10 m` `96.5%`; `100 m` `89.4%`; **`600 m` sub-urban `84.9%` acc / `81.5%` prec / `90.3%` rec** (§4.2.2; Conclusion p. 222 loosely cites `90%`). 7-drone model ID: `73.3%–89.7%` (Fig. 17) | **Blind to radio-silent autonomous drones**; requires manually knowing Wi-Fi channel and aiming a `21°` antenna; single-drone binary presence only (no localization); `10–60 s` windows, offline MATLAB; LOS only |
| `[84]` | Rozantsev, Lepetit, Fua, CVPR 2015 (`arXiv:1411.7715v1` read) | Monocular vision | Airborne moving camera (`752×480`); `40×40×4` spatio-temporal cubes stabilized per patch by HoG Gradient-Boosted Regression Trees (no optical flow) + AdaBoost normalized-gradient classifier | UAV dataset (20 drone-mounted videos, 8k boxes, `10–100 px`): **`0.751` AveP** vs. `0.652` ACF and `0.485` unstabilized cubes (Table 1, p. 6). Aircraft dataset: **`0.789` AveP**. Collision-course subset: `0.904` AveP (`~100%` at `35–75 px`, degrades `<30 px`) | Designed for **airborne collision avoidance**, not ground privacy defense; no runtime/FPS evaluation; daytime LOS only; degrades `<30 px`; no bird-vs-drone test, ID, or camera-state detection |

### B. Delivery-drone security (recipient authentication & anti-sabotage)

| Ref | Paper | Threat | Mechanism & setup | Headline results | Key limitations |
|---|---|---|---|---|---|
| `[79]` | Ramesh, Pathier, Han, **SoundUAV**, ACM DroNet 2019, pp. 27–32 | Delivery-drone impersonation when PKI certificates are compromised | Acoustic **2FA** at a courier docking station: captures BLDC motor manufacturing-defect noise (`0.37 s` frames, full-band `0–22 kHz` cepstral filterbanks instead of `<7 kHz` MFCCs) + one-vs-all RBF-SVM (open-world threshold `0.3`) | `54` motors across `6` types, `11` identical-model quadcopters in a **sound booth** bolted at fixed `6,045 RPM`, **without propellers**: motor type `92.65%`, single motor `91.83%`, closed-world 11-drone ID **`99.48%`**, **open-world unseen attacker `90.8%`** (§5–6, pp. 30–31) | **Tested without propellers**, stationary, sound booth, constant RPM/voltage, `$130` Blue Yeti Pro mic; `9.2%` error in open-world mode with just 11 drones; no wear/aging or acoustic-replay evaluation |
| `[49]` | Garg & Roy, HotMobile 2020 — *Enabling Self-defense in Small Drones* (**DopplerDodge**, full 6p paper; Privadome cites companion poster/demo) | Midair thrown-projectile sabotage / cargo theft | Single-mic active acoustic Doppler (`18 kHz` or `40 kHz` speaker + `ADMP-401` MEMS mic): a **Hit** keeps Doppler shift $\Delta f$ constant ($\theta=0$), while a **Miss** causes $\Delta f$ to drop exponentially; time-domain buffer multiplication avoids MCU FFTs | Benchtop test (Keysight DAQ + laptop) throwing objects including a `0.91 cm²` Nerf dart from **`4 m`** (Hit $\le 10\text{ cm}$): **`100%` Hit TPR** detected **`~100 ms` before impact**; frequency translation runs `~50%` faster than FFT (§3, pp. 18–19) | **Never tested on a flying drone** (no rotor noise, vibration, or flight Doppler); `4 m` tested range; 1-bit Hit/Miss lacks DOA (authors note heavier delivery drones need DOA to dodge, §5 p. 20); vulnerable to acoustic jamming/spoofing; excludes firearms, RF jammers, birds |

## 2. How Privadome uses and connects to them

- **Where cited**: Section 6 (*Related Work*, p. 41).
- **Rogue-drone detection (`[21, 22, 26, 70, 84]`)**: Privadome accurately frames these as complementary city-scale security tools for detecting or deterring **unregulated/rogue drones outside regulatory purview** (where Privadome's cooperative Remote ID assumption does not hold).
- **Delivery security (`[49, 79]`)**: Privadome contrasts drone *security* (reliable package delivery via recipient authentication and anti-sabotage) with its own focus on *bystander citizen privacy*.
- **Nuances Privadome omits (own analysis)**:
  - **No detection modality replaces Privadome**: RF (`[70]`) misses radio-silent autonomous drones; acoustic (`[21, 22]`) suffers from ambient noise, cost (`120-mic Omni360` or `$3,768` 24-mic rig), and `[21]`'s 80–100 m speech-eavesdropping capability would introduce a worse neighborhood privacy hazard than delivery drones; vision (`[84]`) was built for airborne sense-and-avoid and gives `0.751` AveP in daytime LOS only. None of them reveals *who operates the drone*, *why it is there*, or *whether camera frames are sanitized*.
  - **Lab-stage maturity of `[49]` and `[79]`**: Both delivery-security prototypes are early lab proof-of-concepts — SoundUAV (`[79]`) was never tested with propellers or outdoors (and drops to `90.8%` open-world), while DopplerDodge (`[49]`) was never mounted on a flying drone and explicitly lacks the DOA estimation heavier delivery drones require.
  - **Social link to `[49]`**: Garg & Roy motivate anti-projectile self-defense partly because angry citizens throw objects at passing drones; Privadome tackles that root trust problem by giving citizens verifiable privacy compliance instead of an adversarial dodge-and-spoof arms race.
  - **Bibliographic note on `[49]`**: Privadome cites Garg & Roy's HotMobile '20 poster/demo (*Acoustic Sensing for Detecting Projectile Attacks on Small Drones*, `10.1145/3376897.3379167`); the full technical paper from the same workshop is *Enabling Self-defense in Small Drones* (`10.1145/3376897.3377866`).

## 3. Limitations, gaps and Q&A takeaways

- **Why Privadome does not try to detect rogue drones**: Any single passive sensor has blind spots (autonomous RF silence, noise, lighting, range, high hardware cost), and even multi-sensor fusion (used by `18/33` commercial vendors in `[69]`) only detects *presence*, not footage compliance. Privadome therefore scopes itself to **regulated delivery fleets** and leaves rogue flights to counter-UAS infrastructure (`[21, 22, 26, 70, 84]` and modern tri-modal detectors such as TRIDENT in [`../13-follow-up-work.md`](../13-follow-up-work.md)).
- **Version notes**: `[84]` was verified from `arXiv:1411.7715v1` (2014 preprint of CVPR 2015); `[21]` had blank text extraction on PDF pp. 4, 5, 7 (3D triangulation and speech details); `[26]` was not downloadable (`[TO VERIFY]`).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why can't Matthan (`[70]`) detect fully autonomous delivery drones? | `[70]` §1, §6 (requires active Wi-Fi RF transmission + known channel + `21°` beam) |
| What unintended privacy risk would deploying Busset et al.'s acoustic camera (`[21]`) in residential areas create? | `[21]` Abstract, p. 1 (extracts intelligible human speech from `80–100 m`) |
| What lab assumptions limit SoundUAV (`[79]`) and DopplerDodge (`[49]`)? | `[79]` §5–6 (no propellers, sound booth, fixed RPM, `90.8%` open-world); `[49]` §3, §5 (benchtop-only, `4 m`, no DOA) |

## 5. References

`busset2015acoustic`, `case2008acoustic`, `church2018lidar`, `garg2020selfdefense`, `nguyen2017matthan`, `ramesh2019sounduav`, `rozantsev2015flying`, `nassi2021sok`, `pillai2024privadome`.
