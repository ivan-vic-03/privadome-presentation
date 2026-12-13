# Five hypotheses about the paper, checked

Page numbers are the printed pages of PoPETs 2024(2).
"Own analysis" marks reasoning or computation that is not in the paper; the scripts named in each section reproduce it.

| # | Hypothesis | Verdict |
|---|---|---|
| H1 | The citizen receives masked intermediates for every drone; this leaks more than the ideal functionality. | **Partly wrong**: the citizen receives intermediates for every drone, but two of the four values are not masked at all, and drone identities come too. The leak is real and larger than stated. |
| H2 | Multiplicative masking with positive reals is not a one-time pad. | **Correct.** |
| H3 | Appendix A2 reveals masked intermediates to both parties, and mask size is in tension with overflow. | **Correct**, with a quantitative caveat below. |
| H4 | The adversary is semi-honest; rogue drones and external cameras are out of scope. | **Partly correct**: only the regulatory authority is honest-but-curious; delivery service providers and ROS applications are treated as malicious. |
| H5 | The phone is emulated by an embedded board, and WAN latency is reported. | **Correct**; exact setup and figures below. |

## H1. What the citizen learns about every drone

**What the paper says.**
- Algorithm 2 (p. 35) adds ⟨Id^i, DotP^i, NormSquare^i, NearbyLat^i, NearbyLong^i⟩ to the result for every drone i = 1…n (line M11), "revealed only to citizen".
- DotP^i = D^i · C^i (line M7) and NormSquare^i = |D^i|² |C^i|² (line M8) carry no mask. Only NearbyLat and NearbyLong (lines M4, M5) are masked.
- The φ test (lines M13–M15) runs on the phone, outside MPC: this is the "early termination" that cuts one iteration from 21.5 MB to 45.1 KB (p. 36).
- The text says the citizen learns less: "The identities of drones that are in the citizen's vicinity are revealed to the citizen" (p. 32). PD-MPC also has "the pleasant side-effect" of keeping drone locations from querying citizens, "to an extent" (pp. 31–32).
- The paper discusses three things the citizen learns beyond the shortlist:
  - the identities of all drones in the vicinity, not only those filming, called "an acceptable tradeoff" (p. 36);
  - the angle θ of each drone, called "not sensitive" (p. 36);
  - with colluding citizens, a map of delivery drones, built by publishing the shortlisted identities with their own locations (p. 40).
- Footnote 2 (p. 36) explains why NearbyLat and NearbyLong are masked: "the raw values would reveal the locations of the drones to the citizen". The paper does not say that DotP and NormSquare are raw values too, nor that they arrive for drones outside the vicinity.

**Reference point.** The paper gives no ideal functionality or simulation proof.
Taking Algorithm 1 as the intended function, the citizen should learn one bit per drone ("may film me"), or only the shortlisted identities.

**Leak beyond it (own analysis, `scripts/check_leakage.py`, H1 and H2 parts).**
1. The full roster of drone identities in the city, at every query.
2. cos φ_i = DotP_i / √NormSquare_i for every drone, and the product |D_i| |C_i|. If drone speed is known or typical, |C_i| is the exact distance to every drone.
3. Three queries from chosen locations, inside the same location snapshot, give D·(c_k − c_1) for two independent directions. From these, the heading vector D_i, then |C_i|, then the position of every drone by trilateration. The script recovers 1000 random drones exactly.
4. The location and the vicinity thresholds are unauthenticated citizen inputs, so the three locations can be fake. Queries are anonymous (via Tor, p. 39), so the regulator cannot link them.
   Even an ideal functionality would let a citizen probe with chosen inputs: in the malicious model the simulator extracts whatever input the party uses (Evans et al. 2018, §2.3.3).
   Algorithm 2 makes each probe return values for all n drones at once.
5. Proxy identifiers, the safeguard of p. 40, do not stop the attack. Even with fresh identifiers at every query, the revealed values link the drones: three queries give six equations for four unknowns per drone (position and heading vector), and the two spare equations tell right triples from wrong ones.
   In a simulation with 300 drones, values rounded to one unit and up to 5 s between queries, at least 299 drones are linked and located with a median error below 1 m. With values rounded to 100 units, 238 are linked, with a median error of about 60 m.
   Assumptions: plane, straight flight at constant speed, 10 km square (`scripts/check_leakage.py`).

**Verdict.** H1 is right that every drone's intermediates reach the citizen and that this exceeds the intended functionality. It is wrong that they are masked: DotP and NormSquare are revealed in the clear.

## H2. Positive multiplicative masks

**What the paper says.** NearbyLat^i = (Γdiff[i] − LatVicinity) × c_Γ^i × r_Γ^i, with masks "drawn from ℝ+" (Algorithm 2, p. 35). The citizen tests NearbyLat ≤ 0 (line M13). The mask distribution is not specified.

**Own analysis.**
- Sign is preserved by design: this is how the test works.
- Zero is preserved exactly.
- Magnitude is hidden only within the ratio of the largest to the smallest mask.
- The citizen knows its own factor c, so c adds nothing against the citizen, the party who receives the output. c only hides the value from the regulator, which does not receive it.
- The citizen also chooses LatVicinity. Each query is therefore a sign oracle for Γdiff − LatVicinity, for all n drones at once. A binary search over LatVicinity finds every drone's latitude difference to about 1 cm in 21 queries (`check_leakage.py`, H2).
- A one-time pad over a ring hides everything: the masked value is uniform whatever the secret. A positive real factor is not a pad.

**Verdict.** Correct.

## H3. Masked intermediates revealed to both parties (Appendix A2)

**What the paper says.**
- Algorithm 4 (p. 46) adds an additive mask from each party: X^i + x_α^i + x_β^i and Y^i + y_α^i + y_β^i (line MFP7), "revealed to both parties" (line MFP11).
- The values are then "re-encode[d] … in the clear (i.e., not in the MPC framework)" (line MFP13), to change the number of fractional bits #b between multiplications (pp. 46–47).
- Masks are again "from ℝ+".
- PD-MPC uses 32-bit integers (p. 46).

**Own analysis** (`check_fixed_point.py`, `check_leakage.py` H3).
- Each party learns the value plus the other party's mask. X^i is the citizen's position relative to drone i, which the regulator knows, so the regulator learns the citizen's coordinate plus the citizen's mask.
- Re-encoding in the clear needs the masked value to be a real number that fits the fixed-point range. The mask therefore cannot wrap around the ring, and its range M is bounded by 2^(31−#b) in the unit of X.
- For one value, two candidate positions V apart are distinguished with statistical distance V/M. Cryptographic hiding (around 2^−40) needs a mask about 40 bits longer than the value. For V = 10 km the 32-bit range leaves about 18 bits with #b = 0, and 2 with #b = 16.
- The regulator sees n such values, one per drone, all depending on the same citizen position and each with an independent mask. With uniform masks the citizen is confined to an interval of about 2M/(n+1): for n = 1000 and M = 10 km, about 20 m.
- Larger masks need fewer fractional bits, and fewer fractional bits cost precision. Fig. 9 shows the same trade-off for products: #b = 6 overflows where #b = 4 and #b = 5 do not.

**Caveat.** How bad this is depends on the mask distribution and units, which the paper does not specify. The statement is a bound under stated assumptions (uniform masks), not a measured attack.

**Verdict.** Correct.

## H4. Adversary model and scope

**What the paper says.**
- The regulatory authority "is assumed to be honest-but-curious" (p. 32). Collusion between the authority and drone operators is ruled out, because the authority is operated "by a trusted entity (e.g., the government)" (p. 32).
- E-commerce companies are trusted only to deploy drones with trusted hardware (p. 32).
- Delivery service providers (DSPs) are not trusted: the trusted hardware attests that they have not tampered with the software stack (p. 33).
- ROS 2 applications may be malicious: they may try to bypass SROS through raw sockets (p. 39), and Appendix A3 discusses factors F1–F3 (pp. 47–48).
- Excluded:
  - drones "not registered with the regulatory authority and other rogue drones that deliberately try to hide their current location" (p. 33);
  - drones with "attached cameras … outside of the purview of the drone's attested software stack", e.g. a Go-Pro (p. 33);
  - audio recording (p. 33);
  - zero-day exploits on SROS, ROS 2 or the normal-world kernel (p. 39);
  - covert side channels such as a single signalling bit in the video stream (p. 48).
- The citizen's own behaviour is not modelled.

**MPC layer.** MOTION, used for PD-MPC, is secure against passive (semi-honest) adversaries only (Braun et al. 2022, §3.4). The GC variant uses EMP's semi-honest two-party setup (artifact, `GC-EMP/privadome.cpp`).

**Verdict.** Correct about scope (rogue and unregistered drones, external cameras). Too narrow about the adversary: semi-honest applies to the MPC parties, while DSPs and ROS applications are malicious within the limits above.

## H5. Evaluation setup and figures

**Setup** (pp. 36–37).
- Regulatory authority: Intel Core i7-7700 (3.60 GHz), 16 GB RAM, Linux 5.11.0-37 (Ubuntu 20.04).
- Citizen's phone: modelled by an NVIDIA Xavier NX (ARMv8.2 64-bit 6-core, 8 GB RAM, Linux for Tegra). Reason given: no public MPC framework for Android; PAL [65] is not public and supports an older Android. The reason is weaker than it sounds: see E9 in [`paper-errata.md`](paper-errata.md).
- LAN: 1 Gbps, RTT 0.220 ms.
- WAN: the citizen device on 4G ("a mobile provider based in India"), the authority on Azure US East; RTT 253.28 ms; upload 1.89–12.96 Mbps (average 6.78). 5 runs, mean ± standard deviation.
- Inputs crafted to vary n (p. 37).

**Figures.**

| n | Data per query (MB, Fig. 3) | LAN (ms, Fig. 4) | WAN (s, Fig. 4) |
|---|---|---|---|
| 100 | 0.69 | 3.73 ± 1.40 | 4.52 ± 1.29 |
| 200 | 1.34 | 10.77 ± 2.76 | 8.84 ± 1.59 |
| 500 | 3.31 | 28.36 ± 7.63 | 13.36 ± 1.96 |
| 1000 | 6.59 | 78.66 ± 15.23 | 16.33 ± 4.09 |
| 2000 | 13.14 | 153.56 ± 28.29 | 23.82 ± 4.06 |
| 10,000 | 65.60 | 1281.32 ± 126.20 | 65.89 ± 29.02 |

- Energy: "∼0.96 mAh per MB", measured "with the Battery Historian tool" (p. 36). That tool analyses Android bug reports (ref. [48]; google/battery-historian, archived), so this figure comes from an Android device the paper does not name, not from the Xavier board. Battery use is extrapolated per MB (76 mAh per hour at one query every 5 minutes, p. 37).
- Accuracy: 20 field trials, 19 correct, using a Samsung M31's GPS; 100% with Google Maps markers (p. 37). A fixed camera at a known position and orientation stood in for the drone: no drone flew, so motion, altitude and GPS lag of a real flight were not tested.
- PD-ROS (Fig. 6c, p. 39), on the Xavier NX: 250 frames at 320×240 and 30 fps; time +0.26%, CPU utilisation +70.34%, power +20.34% (5V rail); cam2image launch 4.78 s → 10.66 s (p. 40).
- GC variant (Fig. 7, p. 45): a different WAN (Azure US West-Central, RTT 282 ms, upload 74–328 KBps). Its latencies are not directly comparable with Fig. 4.

**Verdict.** Correct. The data-consumption figure is a property of the protocol and transfers to a phone. Latency on a real phone's CPU was not measured.
