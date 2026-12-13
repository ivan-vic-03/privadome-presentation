# Anticipated questions

The three marked ★ are the most likely; each has its answer location in the paper (printed pages) and, where useful, a slide.
"Own analysis" marks answers that go beyond the paper.

## ★ Q1. Why MPC? Why not send the location to the regulator, which is a government body anyway?

- The regulator is honest-but-curious (p. 32).
- Even anonymous queries can be de-identified from their history (p. 31, citing [76]). Peddinti and Saxena (2011) attack decoy queries (SybilQuery): with query history, they identify 93.67% of the real trips (k = 5; abstract).
- MPC computes the field-of-view test without the regulator seeing the location (p. 31). As a side effect, drone locations are not handed to every querying citizen (pp. 31–32).
- Course link: *Privacy-Preserving Computation*, slides 14 and 147; *Threat Modeling and Secure Design*, slide 18, strategy *Hide* ("Encryption, homomorphic encryption, MPC").
- Caveat (own analysis): the citizen still learns more about drones than the shortlist. Slide 14, [`hypotheses.md`](hypotheses.md) H1.

## ★ Q2. What stops a dishonest operator from simply not using PD-ROS?

- Out of scope by design: unregistered and rogue drones, and attached cameras such as a Go-Pro (p. 33). Suggested deterrent: a live photograph of the drone before take-off (p. 33).
- In scope: DSPs are untrusted, and the TEE attests the normal-world stack (pp. 32–33, 38–39).
- A drone that cannot show an audit trail "can be reported" (p. 32).
- Residual risks the authors list: TOCTOU (F1), SROS bypass (F2), a trusted sanitizer with covert channels (F3) (pp. 47–48).

## ★ Q3. Is it practical on a phone?

- For n = 1000 drones: 6.59 MB per query (Fig. 3, p. 36), 16.33 ± 4.09 s over 4G to Azure US East (Fig. 4, p. 37), about 76 mAh per hour at one query every 5 minutes (p. 37).
- Why 6.59 MB for 1000 drones (~6.59 KB/drone) when p. 36 quotes 45.1 KB for one loop iteration? The paper does not explain it. Own analysis (`scripts/check_numbers.py`): Fig. 3 fits a fixed cost of about 31 KB per query plus 6.56 KB per drone, so one drone alone would cost about 37 KB. A fixed set-up cost, spread over all drones, therefore explains most of the gap, not all of it.
- Own measurement (`scripts/check_artifact.py`): the published programs exchange 7.1 MB from regulator to citizen for n = 1000 and 15.1 MB in both directions. The paper does not say which it counts ([`artifact-review.md`](artifact-review.md) R20).
- Caveat: the phone was emulated by an NVIDIA Xavier NX board, because, the authors say, no public MPC framework exists for Android (p. 36). Yet Abidi et al. (2022), cited by the paper as [3], ported a client built on EMP to an Android phone (Samsung Galaxy M21), so a test on a real phone was possible ([`paper-errata.md`](paper-errata.md) E9). The energy figure is per MB, measured with Android's Battery Historian on an unnamed device ([`hypotheses.md`](hypotheses.md) H5).
- On the drone (PD-ROS, Xavier NX): the system 5V rail rises +20.34% (4.14 → 4.98 W), while the CPU+GPU sub-rail doubles (+101.8% printed, +101.9% recomputed) and `cam2image` launch grows from 4.78 s to 10.66 s (+123%, pp. 39–40).

Measured values behind slide 12 (Figs. 3–4, pp. 36–37; Fig. 6c, p. 39; launch time p. 40):

| Drones in city | 100 | 200 | 500 | 1000 | 2000 | 10,000 |
|---|---|---|---|---|---|---|
| MB per query | 0.69 | 1.34 | 3.31 | 6.59 | 13.14 | 65.60 |
| LAN, mean ms | 3.73 | 10.77 | 28.36 | 78.66 | 153.56 | 1281.32 |
| 4G, mean ± s.d. s | 4.52 ± 1.29 | 8.84 ± 1.59 | 13.36 ± 1.96 | 16.33 ± 4.09 | 23.82 ± 4.06 | 65.89 ± 29.02 |

| PD-ROS (Xavier NX) | Baseline | With PD-ROS |
|---|---|---|
| Time (250 frames) | 16.643 s | 16.687 s (+0.26%) |
| CPU use | 18.68% | 31.82% (+70.34%) |
| System 5V rail | 4138.58 mW | 4980.73 mW (+20.34%) |
| SoC rail | 1217.15 mW | 1250.11 mW (+2.71%) |
| CPU+GPU rail | 744.22 mW | 1502.87 mW (+101.8%; recomputed +101.9%) |
| `cam2image` launch | 4.78 s | 10.66 s (+123%) |

## Other questions

**Q4. Why secret sharing and not garbled circuits?** (slide 14)
- Algorithm 2 as a garbled circuit takes 685 MB for n = 1000 against about 6.5 MB, and a fresh one is needed per query (p. 35).
- The GC variant (Algorithm 3) uses a non-oblivious `if`, so the regulator learns how many drones are near the citizen (p. 44). It still needs 12.1 MB per query with 10 drones nearby, about double the 6.59 MB of secret sharing (Fig. 8, p. 45).
- Why MOTION? The paper gives no comparison between secret-sharing frameworks; it names ABY and ABY2.0 as options to explore (p. 36, [35, 75]). Own analysis: PD-MPC has two parties, while MOTION is generic for any number. Its authors report a two-party neural network 7× slower than ABY on LAN and 2× on WAN (Braun et al. 2022, p. 8:29). For biometric matching, closer to the test of PD-MPC, the result is mixed: ABY from slightly slower to 1.8× faster on LAN, MOTION from 2.0× faster to 1.4× slower on WAN, with three parties in MOTION and two in ABY (Table 7, pp. 8:27–8:28). So a specialised framework may help, but nobody has measured it for PD-MPC. ABY2.0, co-written by two Privadome authors, makes the online traffic of a dot product "independent of the vector dimension" (Patra et al. 2021, §1).
- Fig. 7, p. 45: 51.9 ± 6.2 s over WAN for n = 1000 with 10 drones nearby, on a different WAN (Azure US West-Central, RTT 282 ms).

**Q5. How accurate is the field-of-view test?**
- 19 of 20 field trials with a Samsung M31's GPS; 100% with Google Maps markers (p. 37).
- A fixed camera stood in for the drone, at a known position and orientation (p. 37): the geometry was tested, not a drone in flight.
- The single error was a person inside the view classified outside: a false negative, although the paper calls it a false positive.

**Q6. Why approximate the distance by coordinate differences?**
- Haversine in MOTION: 284 gates and 179.9 KB per distance. Coordinate differences: 6 gates and 0.239 KB (p. 35).
- 0.001° of latitude ≈ 111 m ([55], p. 35).
- Own check: the equirectangular error is below 0.03% up to about 14 km ([`scripts/check_geometry.py`](../scripts/check_geometry.py)).

**Q7. Why do the masks not leak?**
- Algorithm 2 masks only the vicinity values, with positive factors that keep the sign (p. 35).
- Own analysis: this is not a one-time pad (H2). DotP and NormSquare are revealed unmasked for every drone (H1). Additive masks in Appendix A2 are bounded by the 32-bit range (H3).

**Q8. What do overflow and #b have to do with privacy?**
- Fixed point with #b fractional bits in 32-bit integers: more bits give more precision and earlier overflow (Fig. 9, p. 46).
- Algorithm 4 reveals masked intermediates to both parties so that the computation can be re-encoded between multiplications (pp. 46–47).
- Own reproduction: [`scripts/check_fixed_point.py`](../scripts/check_fixed_point.py).

**Q9. Is blurring enough?**
- No. The sanitizer is a simple box blur, chosen to measure the cost of redirection (p. 39).
- Blurring gives no formal guarantee (Yang et al. 2022), and neural networks recognise blurred faces (McPherson et al. 2016).
- Better sanitizers fit the same framework (p. 39); with TZPC, face detection could run in the secure world (p. 48).

**Q10. Does regulation already make drones report their position?** (slide 15)
- The paper cites the FAA rule for drones updating the FAA (p. 31).
- The final rule (86 FR 4390) dropped network reporting: drones broadcast (86 FR 4393, 4507). A regulator with live positions needs a network or traffic-management service. See [`paper-errata.md`](paper-errata.md) E5.
- In the EU, yes but only in U-space airspace designated by a Member State: the network identification service processes each drone's remote identification throughout the flight and passes it to "the relevant competent authorities" (Reg. 2021/664, Arts. 1(2), 3(2), 8; applies from 26 Jan 2023). Elsewhere, EU drones of class C1–C3 only broadcast locally (Reg. 2019/945, Annex, Parts 2–4). See [`background/01`](../background/01-delivery-drones-and-regulation.md).
- Course link: *Drones*, slide 27, "Remote ID helps accountability but makes drones trackable".

**Q11. What is wrong in the published code?** (slide 15; own analysis, [`artifact-review.md`](artifact-review.md))
- We ran the MPC programs with MOTION as of April 2022. The ROS nodes, Trusty and the kernel patch need the board: those parts were read, not run.
- The regulator recovers the citizen's coordinates: outputs go to both parties by default, and phase 1 adds only the regulator's mask (R4–R5). Algorithm 4 adds a mask from each party before revealing X and Y to both (p. 46).
- The citizen recovers every drone's position: one mask is 65,536 times too small and both masks are used twice (R16).
- The nearness test loses its sign in 32 bits: a drone 50 m away counted as far, one 5 km away as near (R2).
- No audit trail is stored, time-stamped or signed (R23). The "blur" does not average (R24).
- These are faults of the published prototype. They do not show that the design is wrong, and the authors may have used other code for their measurements.

**Q12. Would the proxy identifiers of p. 40 stop the leak?** (slide 14; own analysis)
- They stop what the paper has in mind: colluding citizens who publish drone names to draw a map (p. 40).
- They do not stop the three-query attack. DotP and NormSquare still arrive for every drone, and the values themselves link the drones between queries ([`hypotheses.md`](hypotheses.md) H1, point 5).
- Simulation, 300 drones, fresh identifiers at every query: at least 299 linked, median position error below 1 m (`scripts/check_leakage.py`).
- They also add a server "trusted both by citizens and drone delivery authorities" (p. 40): one more party to trust.

**Q13. How would you close the leak?** (own analysis)
- Reveal only the final bit: finish the test inside the MPC.
- Neither arccos nor a square root is needed. For θ below 90°, φ ≤ θ is the same as DotP ≥ 0 and DotP² ≥ cos²θ · NormSquare: products and comparisons only (checked on 100,000 random cases, `scripts/check_geometry.py`).
- The price is the switch to Boolean sharing. For the two nearness comparisons alone the paper measures 104.7 MB instead of 6.59 MB for n = 1000 (p. 36). The squares also need more than 32 bits. We did not implement it.
- Even then a citizen can probe with fake positions, one bit per drone and query. Stopping that needs rate limits or proof of location, in tension with anonymous queries.

**Q14. If the regulator could publish compliance reports, why is MPC needed?**
- The paper asks this itself (p. 39): the regulator could check all audit trails and "publish a compliance report for all drones on a public forum". If the report also gave drone positions, citizens could look up the drones near them.
- Its answer: such a report "does not provide any mechanism for the citizens to seek further accountability". With PD-MPC the citizen knows which drones to ask, and could request their own footage (p. 39).
- Own analysis: a public report with positions would also expose every delivery route, the risk studied by Ding et al. (2022).

**Q15. Does the audit request reveal what the query hid?** (slide 8; own analysis)
- Partly, yes. The citizen asks the shortlisted drones for their trails, directly or through the regulator (p. 39). The regulator knows where those drones are, so it learns roughly where *somebody* is.
- The paper relies on anonymity here, "e.g., Tor" (p. 39). But it argues that anonymity is not enough for the first step: anonymous location queries can be de-identified from their history (p. 31, citing [76]). The same objection applies to the second step.
- Possible answers: direct radio contact with the drone, requests to extra random drones, or audit trails that every drone publishes regularly.

**Q16. Who has built on Privadome?**
- Nobody among the citing works we could read: seven of nine, all read in full; none extends, implements or measures PD-MPC or PD-ROS ([`background/13`](../background/13-follow-up-work.md)).
- Two were not obtained: a survey on trusted execution for UAVs (Dong et al., ACM Computing Surveys, 2025) and a book chapter. The survey is the most likely to discuss PD-ROS.

**Q17. How does it compare with threshold PSI for drones (Cornacchia, Lazzeretti, Rigoni, Ventura, PoPETs 2026)?**
- Different parties are protected: Privadome protects citizens from drones, t-PSI protects cooperating *drones* from each other and from the ground station. The drones learn which zones at least t of them have visited, and nothing about who went where.
- Same tool family, secret sharing, used differently: Privadome runs an interactive two-party computation (6.59 MB per query, n = 1000); t-PSI sends one anonymous message per drone and round (113.1 KB for 64 drones, 1000 zones; p. 301), prepared by an offline Key-Holder.
- Opposite view of position reports: Privadome needs them; the t-PSI paper lists rules that make drones broadcast their position among the risks to address (§9, p. 302).
- In both, the cryptographic protocol assumes semi-honest parties (t-PSI adds an active attacker on the network), and both assume an anonymous channel they do not evaluate (Privadome p. 39; t-PSI §3.1, p. 293).

**Q18. How is this related to the course?**
- *Threat Modeling and Secure Design*: bystanders (slide 17), privacy design strategies Hide, Enforce, Demonstrate (slide 18).
- *Drones*: drone DFD and STRIDE (slides 8–9), Remote ID trackability (slide 27).
- *Privacy-Preserving Computation*: MPC (slide 14), garbled circuits (slides 61–84), secret sharing (slides 87–90), MPC from secret sharing (slide 147 onwards).
- *Internet of Things Security*: attestation and TOCTOU (slides 4, 18, 26–32).
