# Bibliography deep dives

Detailed reading notes on the key works cited across Privadome's main text (pp. 30–40) and all references discussed in Section 6 (*Related Work*, p. 41) of Pillai et al. (PoPETs 2024(2), pp. 29–48).
Each thematic note records what the cited papers actually build and measure, how Privadome uses or contrasts with them, where Privadome's citations are accurate or imprecise, and key points for Q&A.
Privaros, AliDrone, Wi-Fly? and MOTION have their own [topic guides](../topics/README.md): here they appear only in comparisons.
Follow-up and citing works are tracked separately in [`../13-follow-up-work.md`](../13-follow-up-work.md).

## Thematic notes

| # | Note | Privadome refs | Paper locations |
|---|---|---|---|
| 1 | [FPV spying-drone detection and drone SoK](01-fpv-detection-and-drone-sok.md) | `[17]`, `[18]`, `[67]`, `[68]`, `[69]` | pp. 29–32, 41 |
| 2 | [Host-airspace policy, drone TEEs and routing privacy](02-airspace-tee-and-routing.md) | `[16]`, `[41]`, `[60]`, `[61]` | pp. 29, 30, 39, 41, 48 |
| 3 | [Counter-drone detection and delivery security](03-counter-drone-and-delivery-security.md) | `[21]`, `[22]`, `[26]`, `[49]`, `[70]`, `[79]`, `[84]` | p. 41 |
| 4 | [MPC optimizations and urban-sensing dual privacy](04-mpc-and-urban-sensing.md) | `[3]`, `[29]`, `[35]`, `[75]` (with `[20]`) | pp. 36, 40, 41, 44 |
| 5 | [TrustZone kernel hardening](05-trustzone-kernel-hardening.md) | `[14]`, `[50]` | pp. 38, 39 |
| 6 | [Bystander image degradation and face obfuscation](06-video-degradation-and-obfuscation.md) | `[40]`, `[105]` | p. 39 |

## Unobtainable works (`[TO VERIFY]`)

Three scientific items could not be downloaded and are marked `[TO VERIFY]` in the notes and in [`docs/sources.md`](../../docs/sources.md):

| Ref / Group | Work | DOI | Status |
|---|---|---|---|
| `[26]` | Church, Grebe, Matheson, Owens, *Aerial and surface security applications using LIDAR*, SPIE Vol. 10636, 2018 | `10.1117/12.2304348` | Not downloadable (SPIE paywall) |
| `[68]` | Nassi, Ben-Netanel, Shamir, Elovici, *Game of Drones – Detecting Spying Drones Using Time Domain Analysis*, CSCML 2021, LNCS 12716 | `10.1007/978-3-030-78086-9_10` | Not downloadable (Springer paywall) |
| Follow-up | *Integrating Drones into Manufacturing: Real Time Inspection, Environmental Monitoring, and Quality Assurance*, IGI Global, 2026 | `10.4018/979-8-3373-5756-0.ch007` | Not downloadable (publisher paywall) |

Additional source-scope notes:
- `[29]` Couteau et al. (*Silver*, CRYPTO 2021): full paper prose and equations (§§1–7) verified from HTML-to-Markdown copy (Table 1 and Figs. 1–7 plots omitted in source HTML).
- `[49]` Garg & Roy (HotMobile 2020): Privadome cites the companion poster/demo (`10.1145/3376897.3379167`); the note analyzes the full 6-page HotMobile '20 paper *Enabling Self-defense in Small Drones* (`10.1145/3376897.3377866`).
- Follow-up work Dong et al. (ACM Computing Surveys 2025, `10.1145/3763788`) is also not yet obtained locally and remains `[TO VERIFY]` in [`../13-follow-up-work.md`](../13-follow-up-work.md).

## Non-paper citations (regulation, technical docs, industry and news)

The remaining 19 underlined citations from pp. 30–32, 39 and Section 6 (p. 41) are regulatory documents, technical tutorials, commercial pages or news reports rather than scientific papers.

| Group | Refs | What Privadome cites them for (page) | Where covered in this repository |
|---|---|---|---|
| **US & EU Remote ID** | `[13]`, `[47]` | US FAA Remote ID (86 FR 4390) and EU Implementing Regulation 2019/947 as examples of regulatory tracking (p. 31) | Verified primary texts in [`../01-delivery-drones-and-regulation.md`](../01-delivery-drones-and-regulation.md) and [`../../analysis/paper-errata.md`](../../analysis/paper-errata.md) (E5: FAA rule is broadcast-only, not network reporting to the FAA) |
| **Other national drone rules** | `[34]`, `[54]`, `[72]`, `[73]`, `[101]` | Switzerland Remote ID pilot (2021), India DGCA RPAS Guidance Manual (2019), Australia OAIC privacy guidance & ACT Inquiry Report 6 (2019), France draft Remote ID law (2018) (p. 31) | Context for international Remote ID adoption; primary texts of `[34]`, `[54]`, `[72]`, `[73]`, `[101]` were not read in full (`[TO VERIFY]`) |
| **ROS AppArmor tutorial** | `[9]` | `wiki.ros.org/SROS/Tutorials/AppArmorAndROS` cited alongside Privaros `[16]` for keeping applications inside SROS mediation (p. 39) | SROS and AppArmor role covered in [`../09-ros2-and-sros.md`](../09-ros2-and-sros.md) and [Note 2](02-airspace-tee-and-routing.md) (`[16]`) |
| **E-commerce delivery fleets & DSPs** | `[5]`, `[28]`, `[43]`, `[46]`, `[62]` | Amazon Prime Air autonomous delivery (p. 30); decentralized third-party Delivery Service Partners (Amazon DSP, Flipkart franchise, Swiggy drone pilot) motivating why operators cannot fully trust fleet handlers (p. 32) | Background motivation for the untrusted-DSP threat model (shared with Privaros `[16]`); commercial/news links not archived |
| **Drone attack news reports** | `[19]`, `[32]`, `[57]` | News reports of drone attacks in Japan (2015), Iraq (2021) and Venezuela (2018) motivating counter-drone security work (p. 41) | Context only for Section 6 contrast between drone *security* and citizen *privacy* |
| **Commercial radar / LiDAR detection** | `[1]`, `[45]`, `[92]` | 3DEO LiDAR rogue-drone page, Defense Update mobile radar (2013), Quanergy LiDAR press release (2016) (p. 41) | Commercial counterparts to academic counter-drone sensors covered in [Note 3](03-counter-drone-and-delivery-security.md) |
