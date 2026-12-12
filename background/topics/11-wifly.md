# Wi-Fly? (`[18]`)

Standalone guide to **Wi-Fly?** (*Detecting Privacy Invasion Attacks by Consumer Drones*; Simon Birnbach, Richard Baker, and Ivan Martinovic, NDSS 2017, pp. 1–15; cited by Privadome as `[18]` on pp. 30, 31, and 41).
Related repo notes: [`../02-drone-privacy-prior-work.md`](../02-drone-privacy-prior-work.md), [`../bibliography/01-fpv-detection-and-drone-sok.md`](../bibliography/01-fpv-detection-and-drone-sok.md).
Slides: [7 problem](../../slides/pages/07-problem.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. Overview and motivation

Consumer quadcopters equipped with live First-Person View (FPV) Wi-Fi cameras allow an attacker standing outside a fence or down the street (at launch distance $d_l$) to fly a drone up to an upper-story home window (at surveillance distance $d_s \approx 1\text{–}2\text{ m}$) and peer inside private rooms without physical trespassing (`birnbach2017wifly`, §§I, IV, pp. 1, 4).
Commercial counter-drone hardware (radar, acoustic arrays, optical cameras) is far too expensive and complex for ordinary homeowners.

**Wi-Fly?** (University of Oxford, NDSS 2017) proposes a low-cost, passive, **window-mounted detector** built from commodity off-the-shelf hardware (a Raspberry Pi Model A with a USB Wi-Fi adapter in monitor mode) that detects approaching Wi-Fi consumer drones, tracks the three phases of a window-peeping attack (**Approach → Surveillance → Escape**), and triggers a proximity alert before the drone reaches the window—without needing to decrypt Wi-Fi traffic or modify the drone (`birnbach2017wifly`, §§I, V–VI).

## 2. How it works

### Physical intuition: free-space flight vs. indoor multipath

Wi-Fly? does not analyze video content or MAC vendor OUIs (which an attacker could spoof).
Instead, it exploits the **physics of wireless propagation** and **Received Signal Strength (RSS)** statistics (`birnbach2017wifly`, §§IV–V, pp. 4–7):

- **Indoor transmitters (laptops, phones, access points)** sit behind walls and furniture, suffering strong multipath fading and typically moving slowly or remaining stationary. Even over a very short time window, indoor multipath and motion produce higher RSS noise or stay stationary over long windows.
- **An airborne spying drone** must establish a **Line-of-Sight (LOS)** path to the window to film through it, operating mostly in uncluttered **free space** where RSS is dominated by Free-Space Path Loss ($\text{FSPL} \propto 20 \log_{10} d$) plus receiver measurement noise $X_N$ with variance $\sigma^2$.

### Three-stage detection pipeline (§V, Fig. 2, pp. 4–7)

```mermaid
flowchart LR
  Cap["Window-mounted RPi\nWi-Fi Monitor Mode (dumpcap)"] --> Pre["1. Pre-processing\nSeparate flows by MAC;\nfilter for high packet rate (FPV)"]
  Pre --> Stat["2. Statistical RSS Tests\nBaseline noise sigma from home AP;\nShort window w_s (0.1 s): s(w_s) < sqrt(2)*sigma\nLong window w_l (5-30 s): s(w_l) > sqrt(2)*sigma"]
  Stat --> Phase["3. Attack Analysis\nPhase FSM: Approach -> Surveillance -> Escape;\nProximity alert when drone reaches d_s (< 5 m)"]
```

1. **Pre-processing (§V-A).** Captured IEEE 802.11 frames are grouped by transmitter MAC address. Because a live FPV video downlink sustains high packet rates (e.g., `~400 pkt/s` and `4 MB/s` on a Parrot Bebop), low-rate background flows are filtered out.
2. **Noise calibration and dual-window statistical tests (§V-B, p. 5).** The detector continuously monitors a known static indoor transmitter (such as the homeowner's Wi-Fi access point over `30 s`) to calibrate the receiver's baseline noise standard deviation $\sigma$. Assuming path-loss change and receiver noise are independent ($\text{Var}(\text{FSPL} + X_N) = \text{Var}(\text{FSPL}) + \sigma^2$), Wi-Fly? compares the RSS sample standard deviation $s(w)$ of each candidate flow over two rolling windows against the threshold $\sqrt{2}\,\sigma$:
   - **Free-space propagation test (short window $w_s = 0.1\text{ s}$):** During `0.1 s`, a flying drone moves very little, so $\text{Var}(\text{FSPL}) < \sigma^2$ and therefore **$s(w_s) < \sqrt{2}\,\sigma$**. This separates uncluttered free-space aerial links from noisy indoor multipath links.
   - **Movement test (long windows $w_l \in \{5, 10, 15, 30\}\text{ s}$ run in parallel):** Over several seconds of approach, the drone's distance changes enough that $\text{Var}(\text{FSPL}) > \sigma^2$, giving **$s(w_l) > \sqrt{2}\,\sigma$**. Running multiple window lengths in parallel handles both fast straight approaches and slow or zig-zag evasive flights.
3. **Attack phase determination and proximity alerting (§V-C, pp. 6–7).** Once both statistical tests classify a flow as an approaching drone:
   - Rising mean RSS with elevated $s(w_l)$ signals the **Approach** phase.
   - When the drone stops to hover outside the window ($d_s \approx 1\text{–}2\text{ m}$), $s(w_l)$ drops sharply while mean RSS peaks, transitioning to the **Surveillance** phase (though small wind-correction hovers still cause occasional spikes).
   - Falling mean RSS with rising $s(w_l)$ marks the **Escape** phase.
   - Steepening RSS slope (because $\frac{d}{dd}(-20\log_{10} d) \propto -1/d$ accelerates dramatically as $d \to 0$) triggers a **proximity alert** when the drone comes within **`5 m`** of the window.

### Experimental setup, headline results, and critical quirks (§§VI–VII, pp. 7–14)

Birnbach et al. validated Wi-Fly? using a Raspberry Pi Model A with a Wi-Pi USB adapter running `dumpcap`, progressing from preliminary flights with a 3D Robotics X8+ (carrying a Pi running `iPerf 2` at `4 MB/s`, `400 pkt/s`) to full outdoor trials with a **DJI Phantom 3** and a **Parrot Bebop** at a **secluded UK farmhouse** (`birnbach2017wifly`, §§VI–VII):

- **Detection range and proximity (Table VI, p. 13).** Across all 9 LOS Phantom 3 approach runs (straight, zig-zag, back-and-forth), Wi-Fly? detected the drone between **`48.65 m` and `60.22 m`** from the window (beating the theoretical `24.5 m` minimum because real takeoff/acceleration fluctuations boosted $s(w_l)$) and triggered proximity alerts within **`5 m`**.
- **Experimental quirk 1 — Control link instead of video (§VII, p. 10).** On the DJI Phantom 3, the authors accidentally captured only the **`40 pkt/s` control link** rather than the high-rate video downlink! As a result, movement, phase tracking, and proximity were evaluated on the Phantom 3's control link, while the `0.1 s` short-window free-space test had to be validated separately on the Parrot Bebop (`~400 pkt/s`).
- **Experimental quirk 2 — Channel hopping disabled & zero cross-traffic (§VI-A, §IX).** Hopping across all eleven 2.4 GHz Wi-Fi channels cut measured capture rates from `400 pkt/s` down to `50–250 pkt/s`, so channel hopping was disabled during evaluation (the authors suggest parallel Wi-Fi dongles for real use), and the farmhouse test site had **zero competing Wi-Fi traffic**—leaving dense urban apartment interference untested.

## 3. Role in Privadome

Privadome cites Wi-Fly? `[18]` on **pp. 30, 31, and 41** as the earliest representative of **FPV wireless-channel privacy-violation detection**, grouped alongside Nassi et al.'s flicker-watermarking papers (`[17, 67, 68]`).

### Where Privadome's contrast holds

In **§6 (p. 41)**, Privadome correctly identifies three structural reasons why Wi-Fly? cannot solve citizen privacy for commercial delivery drones:
1. **Inapplicable to autonomous delivery drones.** Delivery drones navigate autonomously (or over cellular/4G/5G and proprietary links such as DJI OcuSync/Lightbridge), without an IEEE 802.11 Wi-Fi FPV link to a local human pilot.
2. **No regulatory recourse or compliance proof.** Even if a window detector alerts a homeowner that a drone is nearby, it cannot tell the citizen *who* operates the drone, *whether* footage was sanitized or deleted, or provide cryptographic evidence to a regulator—and it would falsely flag legitimate delivery drones passing near homes.
3. **Active citizen hardware deployment.** Wi-Fly? requires installing dedicated Wi-Fi sniffing hardware in every window of a home and does nothing for citizens walking outdoors on public streets.

### Citation imprecisions spotted in Privadome (own analysis)

Direct comparison with `birnbach2017wifly` reveals two subtle inaccuracies in Privadome's framing (`background/bibliography/01-fpv-detection-and-drone-sok.md`):

1. **Grouping Wi-Fly? as FPV footage-capture detection (p. 30).** Privadome writes that `[17, 18, 67, 68]` *"aim to detect if the drone has captured a citizen's footage in the first-person view"*. That accurately describes Nassi et al.'s flicker-watermarking attacks (`[17, 67]`), **not Wi-Fly? (`[18]`)**. Wi-Fly? has **zero knowledge of camera orientation, field of view, or whether the citizen was actually filmed**—it only infers RF movement and `<5 m` physical proximity to a window (and its main Phantom 3 trials did not even capture the FPV video stream).
2. **"Apply to any FPV-based drones" (p. 41).** Neither Wi-Fly? (`[18]`) nor Nassi et al. (`[17, 67]`) works on *any* FPV drone; all three require **IEEE 802.11 Wi-Fi** frames and fail against proprietary RF FPV protocols (`[69]`, p. 1446).

## 4. Limitations, nuances, and exam takeaways

- **Useless against zoom lenses or outdoor bystanders.** Because Wi-Fly? triggers its proximity alert only when a drone flies within `~5 m` of a window-mounted Raspberry Pi, a spying drone hovering `20–30 m` away with an optical zoom lens—or a delivery drone filming a pedestrian in a park—completely evades proximity alerting.
- **Urban Wi-Fi interference and non-LOS evasion.** Evaluated at an isolated farmhouse on a fixed single channel, Wi-Fly?'s noise calibration $\sigma$ and MAC-based packet-rate filtering face much harder false-positive and capture-loss challenges in dense apartments packed with 2.4/5 GHz routers, Bluetooth, and passing Wi-Fi smartphones. Similarly, approaching along a Non-Line-of-Sight (NLOS) path around a building corner sharply shrinks detection range (`birnbach2017wifly`, Fig. 6 & Fig. 20).
- **Complementarity with Privadome (p. 41).** Wi-Fly? targets **unregulated hobbyist/rogue Wi-Fi drones** spying through home windows—an adversary class explicitly **out of scope** for Privadome, which relies on regulated delivery fleets participating in Remote ID and PD-ROS. The two approaches therefore address complementary halves of the drone-privacy landscape.
- **Q&A takeaway.** If asked *why a citizen cannot just use Wi-Fly? instead of Privadome*, give three concrete facts: (1) Wi-Fly? only detects **Wi-Fi RF proximity (`< 5 m`) to a fixed home window** (not camera orientation, not outdoor bystanders, and not autonomous/non-Wi-Fi delivery drones); (2) it was tested on a fixed channel at an isolated farmhouse with zero cross-traffic (and accidentally logged only the Phantom 3's `40 pkt/s` control link); and (3) it cannot distinguish a benign delivery drone from a spy or provide verifiable sanitization proof.

## 5. References

`birnbach2017wifly`, `nassi2019flicker`, `bennetanel2021spying`, `nassi2021sok`, `pillai2024privadome`.
