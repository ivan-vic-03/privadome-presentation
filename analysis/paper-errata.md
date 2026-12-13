# Paper errata and imprecisions

Statements in the paper that its own sources, a primary source or a recomputation contradict.
Printed page numbers of PoPETs 2024(2); source keys refer to [`docs/sources.md`](../docs/sources.md).
None of these items changes the paper's main idea; several matter for questions.

## Claims about sources

| # | Paper (page) | What the source says | Source |
|---|---|---|---|
| E1 | "88% of the participants were concerned about delivery drones recording their footage and using it for marketing and advertising" (p. 29) | Two separate answers: 88% think delivery drones should not record on their property; 83% think companies should not use drone data for marketing or advertising. Google Surveys, ≥1,500 responses per question, February 2020. | `covington2020zebra` |
| E2 | "Regulatory frameworks like GDPR only obligate data gatherers to protect private data of registered end-users" (p. 30) | Personal data is "any information relating to an identified or identifiable natural person" (Art. 4(1)). Video of identifiable passers-by is in scope, and the household exemption is "narrowly construed" and excludes cameras covering "even partially, a public space". | `gdpr2016`, `edpb2020video` §2.3 |
| E3 | "California's Consumer Protection Act (CCPA)" (p. 30) | California Consumer Privacy Act of 2018, amended by the CPRA (in effect since 2023-01-01). | `ccpa` |
| E4 | "India's recent Digital Personal Data Protection Bill (2023)" (p. 30) | Enacted as the Digital Personal Data Protection Act, 2023 (No. 22 of 2023), assent 2023-08-11. | `dpdp2023` |
| E5 | "the US Federal Aviation Authority (FAA) has proposed that all delivery drone operations from 2023 must comply with remote identification rules, which require each drone to update the FAA with its identity, current location, altitude and velocity" (p. 31; also "Federal Aviation Authority", p. 29) | The cited document [13] is a final rule, not a proposal, issued by the Federal Aviation *Administration*. It "eliminate[d] the requirement … to transmit remote identification messages through an internet connection" (86 FR 4393). Drones broadcast ID, position, altitude, velocity, time mark and emergency status (§ 89.305, 86 FR 4507); nothing is sent to the FAA. The paper's assumption that drones report their location to a regulator therefore needs a network Remote ID or traffic-management service. | `faa2021remoteid` |
| E6 | SROS binds "the application's code and this manifest … via an X.509 certificate" and detects "the launch of any applications whose code or manifest have been modified" (p. 38) | The cited arXiv paper [98] describes per-node X.509 certificates carrying access-control policies, TLS and AppArmor profiles; the ROS 2 documentation describes enclaves with signed permissions per topic. Neither binds application code. Ref. [99] (arXiv v1, read in full) attaches policy profiles to node *namespaces*, "as opposed to attaching to a process by its executable's path", and generates certificates and signed permission files: no code binding either. Ref. [97] (DOI 10.1007/978-3-319-91590-6_11) was not obtained: **[TO VERIFY]**. In PD-ROS, code integrity has to come from the attestation of launched applications (p. 39, step 2), not from SROS. | `white2016sros`, `white2018ppac`, `ros2-security-docs` |
| E7 | "recent work has shown that some facial features can still be identified with blurring [105]" (p. 39) | Yang et al. study recognition accuracy on face-obfuscated ImageNet. They state that obfuscation "does not provide any formal guarantee of privacy" and that identity may be inferred from "cues outside faces such as height and clothing". Direct recognition through blur is shown by McPherson et al. (2016). | `yang2022faceobf`, `mcpherson2016defeating` |
| E8 | "AliDrone [61] is tailored to ensure that drones remain on drone lanes … It uses trusted hardware to securely store proofs-of-alibi … used to prove to host airspaces that the drone was in compliance" (p. 41) | AliDrone proves that a drone did not enter circular no-fly zones, to a trusted auditor. Its secure world reads and signs GPS samples; the normal world encrypts them for the auditor and keeps them "in the local storage". Drone lanes are a policy of Privaros [16]. | `liu2018alidrone` §§III–V, `beck2020privaros` |
| E9 | "there are no publicly-available MPC frameworks for Android devices in the public domain" (p. 36) | Abidi et al., cited by the paper as [3], built a two-party client with the public EMP-toolkit and ran it on a Samsung Galaxy M21 with Android 11, "by porting the Prac2PC C++ library to ARM". No ready-made Android package is claimed, but a measurement on a real phone was possible. | `abidi2022urbansensing` §IX–X, Tables IV–V |
| E10 | A regulator may use drone density maps to locate the querying citizen, "e.g., see Abidi et al. [3] for such an attack" (p. 44) | Abidi et al. consider a server that wants to learn where the client queries, but the density attack they show runs the other way: a client infers the locations and density of the fleet. | `abidi2022urbansensing` §§IV–VII |
| E11 | Wi-Fly and the methods of Nassi et al. [17, 18, 67, 68] "aim to detect if the drone has captured a citizen's footage in the first-person view" (p. 30) and "apply to any FPV-based drones" (p. 41) | Wi-Fly detects a drone that approaches a window from its signal strength, not what the camera sees. The flicker method is "currently only effective for Wi-Fi FPV drones". Ref. [68] was not obtained: **[TO VERIFY]**. | `birnbach2017wifly`, `nassi2021sok` PDF p. 13 |
| E12 | "Prior work has attempted to harden the normal world kernel against zero-day exploits [14, 50]" (p. 39) | Both protect the integrity of kernel code. TZ-RKP puts return-oriented and data-only attacks out of scope, and in its own test two exploits "succeeded to write the kernel data". SPROBES assumes a kernel with an exploitable flaw and limits the attacker to approved kernel code. | `azab2014tzrkp` §§4, 6, `ge2014sprobes` |
| E13 | "up to 1300× reduction in the amount of live network traffic needed in the OT step [29]" (p. 40) | Correct for the OT step only: Silver compares the generation of 10⁷ oblivious transfers with the IKNP protocol. It notes that in GMW (for Boolean circuits) the remaining messages then dominate, so a PD-MPC query would not shrink by 1300×. | `couteau2021silver` §§1.5, 7 |

## Numbers

Recomputed by [`scripts/check_numbers.py`](../scripts/check_numbers.py) and [`scripts/check_fixed_point.py`](../scripts/check_fixed_point.py).

| # | Paper (page) | Recomputed |
|---|---|---|
| N1 | "The lone false positive" (p. 37): a person inside the field of view classified as outside | A false negative. |
| N2 | 76 mAh per hour is "1.2% … of a standard 6000mAh … battery" (p. 37) | 1.27%. |
| N3 | CPU+GPU rail power +101.8% (Fig. 6c, p. 39) | (1502.87 − 744.22)/744.22 = +101.9%. The other four match within 0.01 points. |
| N4 | GC circuits "10-100× larger" (pp. 35, 44); example 685 MB vs 6.5 MB | 105×, above the stated range. |
| N5 | Secret-shared circuit for n = 1000 "about 6.5MB" (p. 35) and "about 7MB" (p. 44) | Same quantity, two values. |
| N6 | "under two drone flights per hour over a fixed 100m2 area" (p. 34), from 16,667 flights per hour over ~100 km² | 1.67 per hour over (100 m)²; 0.017 over 100 m². The statement holds either way, but it is tight only for (100 m)². |
| N7 | 632031 "differs from the real value by 0.001%" (p. 47); Fig. 9 error 0.0008% for #b = 6 (p. 46) | 0.0017% and 0.00088%: truncated, not rounded. All printed values of Fig. 9 are otherwise reproduced. |

## Algorithms

| # | Location | Issue |
|---|---|---|
| A1 | Algorithm 2 (p. 35) | The output line lists ⟨DotP, NormSquare, NearbyLat, NearbyLong⟩ "for all drones". Line M11 also adds Id^i, and the text on p. 32 says only identities "in the citizen's vicinity" are revealed. See [`hypotheses.md`](hypotheses.md) H1. |
| A2 | Algorithms 2 and 4, LatitudeDiff/LongitudeDiff | Absolute or signed difference is not specified. An absolute value needs a comparison in MPC, which the design avoids (p. 36). With a signed difference (as in the artifact), "NearbyLat ≤ 0" accepts every drone south of the citizen, at any distance. |
| A3 | Algorithm 4 (p. 46) | D^i is used at line MFP16 but is not among the regulatory authority's inputs. |
| A4 | Algorithm 1, Vectorize (p. 34) | Coordinate differences stay in degrees (only the cosine argument is converted). Harmless: X and Y share the factor, so φ is unchanged ([`scripts/check_geometry.py`](../scripts/check_geometry.py)). |
| A5 | §3, PD-MPC | No ideal functionality and no simulation proof; security rests on the MPC framework plus the argument that outputs are masked. |

## Bibliography

| # | Reference | Issue |
|---|---|---|
| B1 | [20] MOTION, "ACM Transactions on Privacy and Security, 8:8:1–8:35, May 2022" | ACM TOPS 25(2), Article 8, February 2022, DOI 10.1145/3490390. |
| B2 | [98] "R. White, D. Christensen, I. Henrik, and D. Quigley" | arXiv lists three authors: Ruffin White, Henrik I. Christensen, Morgan Quigley. |
| B3 | [55] USNA page | Retired on 2023-10-15; archived copy of 2022-02-14 confirms "0.001° = 111 m". |
| B4 | [31] The Zebra survey | Live page now returns HTTP 403; archived copy used. |
| B5 | Tor (p. 39) | Proposed for anonymous queries but neither cited nor evaluated (latency, traffic analysis). |
| B6 | [11] in the text (p. 48) | "TrustZone Peripheral Controller (TZPC)". ARM's name, also in the paper's own reference [11], is TrustZone *Protection* Controller. |
| B7 | [40] "E. Thomasz" | Edison Thomaz. |
