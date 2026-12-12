# Source register

Every external source used in this repository, with the date it was last checked and what was checked.
Paper locations use the printed page numbers of PoPETs 2024(2) (pp. 29–48).
Keys in square brackets are the BibTeX keys of [`background/references.bib`](../background/references.bib).

Status: **checked** = opened and read this session; **identity only** = title, authors and venue confirmed, content not read; **not reachable** = see the note.

## The paper and its artifact

| Key | Source | Checked | Notes |
|---|---|---|---|
| `pillai2024privadome` | Pillai, Suresh, Gupta, Ganapathy, Patra. *Privadome: Delivery Drones and Citizen Privacy*. PoPETs 2024(2), 29–48. DOI [10.56553/popets-2024-0039](https://doi.org/10.56553/popets-2024-0039). CC BY 4.0. | 2026-12-05, checked | Not in git; downloaded to `docs/local/pillai2024privadome.pdf` (see `docs/README.md`). Byte-identical to <https://petsymposium.org/popets/2024/popets-2024-0039.pdf> (SHA-256 `b3a0aeee956d972d0c8720738f70936b728e6c59ec6061c5bbb02e4624c46ebc`). Read in full. |
| `pillai2022privadome` | Pillai, Gupta, Suresh, Ganapathy, Patra. *Privadome: Protecting Citizen Privacy from Delivery Drones*. arXiv:2205.04961 (v1, 2022-05-10). | 2026-12-05, identity only | Earlier version, cited by TriFSS (see below). |
| `privadome2022code` | *Code for Privadome*. Zenodo, DOI [10.5281/zenodo.6442206](https://doi.org/10.5281/zenodo.6442206), creator "Anon", 2022-05-02, CC BY 4.0. | 2026-12-05, checked | `PrivaDome.zip` SHA-256 `7c445d2ec62268913d3f6dfeb7dbc6f16441667059d5f993447741c0ebae5da0`. Code read again on 2026-12-12; the MPC programs, the blur and the hash loop were run ([`scripts/artifact/run.py`](../scripts/artifact/run.py)), the ROS nodes and the kernel and Trusty builds were not. Not read: NVIDIA's `platform/tegra_se/` and `gen_ekb.py`. Findings in [`analysis/artifact-review.md`](../analysis/artifact-review.md). |

## Secure computation

| Key | Source | Checked | Notes |
|---|---|---|---|
| `braun2022motion` | Braun, Demmler, Schneider, Tkachenko. *MOTION – A Framework for Mixed-Protocol Multi-Party Computation*. ACM TOPS 25(2), Art. 8, Feb 2022. DOI 10.1145/3490390. Open copy: <https://encrypto.de/papers/BDST22.pdf>. | 2026-12-05, checked | §3.4 adversary model (passive, N−1 corruptions); §6.1 arithmetic GMW over Z_2^ℓ with multiplication triples, `z = c + e·x + d·y − d·e`. The paper's ref. [20] gives "8:8:1–8:35, May 2022": the volume is 25, issue 2. |
| `motion-src` | MOTION source, <https://github.com/encryptogroup/MOTION> (master; commits `6ccf5afc36`, `9db1841f5e`, `6a7c1c759d`). | 2026-12-12, checked | `ShareWrapper::Out()` default owner `kAll` = all parties, confirmed by running `6a7c1c759d` (2022-04-01). |
| `motion2nx-src` | MOTION2NX `src/motioncore/utility/fixed_point.h`, <https://github.com/encryptogroup/MOTION2NX> (commit `50e608f421`). | 2026-12-12, checked | `encode` = `lround(x · 2^f)`; `truncate_shared` exists, unused by the artifact. |
| `demmler2015aby` | Demmler, Schneider, Zohner. *ABY – A Framework for Efficient Mixed-Protocol Secure Two-Party Computation*. NDSS 2015. DOI 10.14722/ndss.2015.23113. <https://encrypto.de/papers/DSZ15.pdf>. | 2026-12-05, checked | Paper's ref. [35]. |
| `patra2021aby2` | Patra, Schneider, Suresh, Yalame. *ABY2.0: Improved Mixed-Protocol Secure Two-Party Computation*. USENIX Security 2021. <https://www.usenix.org/system/files/sec21-patra.pdf>. | 2026-12-05, checked | Paper's ref. [75]. Semi-honest 2PC; not the framework Privadome uses. |
| `evans2018pragmatic` | Evans, Kolesnikov, Rosulek. *A Pragmatic Introduction to Secure Multi-Party Computation*. NOW Publishers, 2018 (version of 2022-06-11). <https://securecomputation.org/docs/pragmaticmpc.pdf>. | 2026-12-05, checked | §2.3 real/ideal paradigm, semi-honest and malicious security (input extraction); §3.1 Yao's garbled circuits (constant rounds; evaluator's keys by OT; point-and-permute); §3.2 GMW (rounds grow with circuit depth); §3.4 Beaver triples; §3.7 OT. Used instead of Lindell's ePrint tutorial (ePrint returned HTTP 403). |
| `xing2023trifss` | Xing, Li, Hao, Chen, Zeng. *TriFSS: Secure Trigonometric Function Evaluation via Function Secret Sharing*. IEEE ICC 2023. DOI 10.1109/ICC45041.2023.10279374. | 2026-12-05, identity only | Cites `pillai2022privadome` (Crossref reference list). |

## Trusted hardware, attestation, robotics middleware

| Key | Source | Checked | Notes |
|---|---|---|---|
| `arm2009trustzone` | ARM. *Building a Secure System using TrustZone Technology*. PRD29-GENC-009492C, 2009. | 2026-12-05, checked | Course copy (references of *Internet of Things Security*). Monitor mode and SMC: PDF p. 38 (§3.3.1); TZPC: PDF pp. 54, 59. Paper's ref. [10]. |
| `android-trusty` | Android Open Source Project. *Trusty TEE*. <https://source.android.com/docs/security/features/trusty>. | 2026-12-05, checked | TEE OS for Android on TrustZone, kernel derived from Little Kernel; "each new app increases the area of the trusted computing base". |
| `cerdeira2020sok` | Cerdeira, Santos, Fonseca, Pinto. *SoK: Understanding the Prevailing Security Vulnerabilities in TrustZone-assisted TEE Systems*. IEEE S&P 2020. DOI 10.1109/SP40000.2020.00061. | 2026-12-05, identity only | Paper's ref. [23]. |
| `nunes2021toctou` | De Oliveira Nunes, Jakkamsetti, Rattanavipanon, Tsudik. *On the TOCTOU Problem in Remote Attestation*. ACM CCS 2021. DOI 10.1145/3460120.3484532. | 2026-12-05, identity only | Paper's ref. [71]. |
| `sailer2004ima` | Sailer, Zhang, Jaeger, van Doorn. *Design and Implementation of a TCG-based Integrity Measurement Architecture*. USENIX Security 2004. | 2026-12-05, identity only | Paper's ref. [85] (OpenAlex W1504669610). |
| `white2016sros` | White, Christensen, Quigley. *SROS: Securing ROS over the wire, in the graph, and through the kernel*. arXiv:1611.07060, 2016. | 2026-12-05, checked | Read in full (2 pages). Per-node X.509 certificates carrying access-control policies, TLS, AppArmor profiles. No binding of application code. The paper's ref. [98] lists four authors ("D. Christensen, I. Henrik, D. Quigley"); arXiv lists three. |
| `white2018ppac` | White, Christensen, Caiazza, Cortesi. *Procedurally Provisioned Access Control for Robotic Systems*. arXiv:1810.08125v1, 2018 (paper's ref. [99]: IEEE/RSJ IROS 2018). PDF supplied by the presenter, `docs/local/`. | 2026-12-05, checked (read in full, 8 pages; arXiv v1, not compared with the IROS version) | ComArmor: an AppArmor-like policy language that attaches profiles to subjects "by their Uniform Resource Identifier (URI), e.g. a node namespace", "as opposed to attaching to a process by its executable's path". Keymint: generates per-node X.509 certificates, keys and S/MIME-signed DDS permissions and governance files. Nothing binds application code. The paper's ref. [97] (White, Caiazza, Christensen, Cortesi, *SROS1: Using and Developing Secure ROS1 Systems*, in *Robot Operating System (ROS), Vol. 3*, Springer, pp. 373–405, DOI 10.1007/978-3-319-91590-6_11, per Crossref on 2026-12-05) was not obtained. |
| `ros2-security-docs` | ROS 2 documentation (rolling): *About security*, *Setting access controls*, *Introducing ROS 2 security*. <https://docs.ros.org/en/rolling/Developer-Tools/Launch/Security/>. | 2026-12-05, checked | Enclaves; six security files; security off by default; `ROS_SECURITY_STRATEGY=Enforce` needed, or non-compliant participants run without security; `permissions.xml` allow rules per topic, signed by the Permissions CA. |

## Drone privacy and related work

| Key | Source | Checked | Notes |
|---|---|---|---|
| `nassi2021sok` | Nassi, Bitton, Masuoka, Shabtai, Elovici. *SoK: Security and Privacy in the Age of Commercial Drones*. IEEE S&P 2021. DOI 10.1109/SP40001.2021.00005. | 2026-12-05, checked | Course copy (references of *Drones*). PDF p. 13: flickering-LED watermark on the FPV bitrate, "only effective for Wi-Fi FPV drones"; PDF p. 15: autonomous drones need detection "not based on utilizing the FPV channel". |
| `nassi2019flicker` | Nassi, Ben-Netanel, Shamir, Elovici. *Drones' Cryptanalysis – Smashing Cryptography with a Flicker*. IEEE S&P 2019. DOI 10.1109/SP.2019.00051. | 2026-12-05, identity only | Paper's ref. [67]. |
| `nassi2021gameofdrones` | Nassi, Ben-Netanel, Shamir, Elovici. *Game of Drones – Detecting Spying Drones Using Time Domain Analysis*. CSCML 2021, LNCS. DOI 10.1007/978-3-030-78086-9_10. | 2026-12-05, identity only | Paper's ref. [68]. |
| `bennetanel2021spying` | Ben Netanel, Nassi, Shamir, Elovici. *Detecting Spying Drones*. IEEE Security & Privacy 19(1), 2021. DOI 10.1109/MSEC.2020.3034171. | 2026-12-05, identity only | Paper's ref. [17]. |
| `birnbach2017wifly` | Birnbach, Baker, Martinovic. *Wi-Fly?: Detecting Privacy Invasion Attacks by Consumer Drones*. NDSS 2017. DOI 10.14722/ndss.2017.23335. | 2026-12-05, checked (abstract, §I) | Open copy from ora.ox.ac.uk. COTS hardware measures the signal strength of the drone–controller link. |
| `beck2020privaros` | Beck, Vijeev, Ganapathy. *Privaros: A Framework for Privacy-Compliant Delivery Drones*. ACM CCS 2020. DOI 10.1145/3372297.3417858. arXiv:2002.06512. | 2026-12-05, checked (abstract) | Mandatory access control on ROS for host-airspace policies; same group as Privadome. |
| `liu2018alidrone` | Liu, Hojjati, Bates, Nahrstedt. *AliDrone: Enabling Trustworthy Proof-of-Alibi for Commercial Drone Compliance*. IEEE ICDCS 2018. DOI 10.1109/ICDCS.2018.00086. | 2026-12-05, checked (abstract) | Signed GPS readings in a secure enclave, proving compliance with no-fly zones to an auditor. |
| `ding2022routing` | Ding, Berke, Gopalakrishnan, Degue, Balakrishnan, Li. *Routing with Privacy for Drone Package Delivery Systems*. ICRAT 2022; arXiv:2203.04406. | 2026-12-05, checked (abstract) | Paper's ref. [41]. Remote ID broadcast lets "third-party observers … link customers with their purchases"; privacy-aware routing. |
| `covington2020zebra` | Covington. *Could Delivery Drones Be the Next Tech Privacy Violation? 88% of Americans Think So*. The Zebra, updated 2023-01-02. | 2026-12-05, checked (archived copy) | Live page returned HTTP 403; read <https://web.archive.org/web/20230206185852/https://www.thezebra.com/resources/home/delivery-drones-survey/>. Google Surveys, ≥1,500 responses per question, February 2020: 88% think delivery drones should not record on their property; 83% think companies should not use drone data for marketing. |

## Anonymous communication

| Key | Source | Checked | Notes |
|---|---|---|---|
| `peddinti2011obfuscation` | Peddinti, Saxena. *On the Limitations of Query Obfuscation Techniques for Location Privacy*. UbiComp 2011, pp. 187–196. DOI 10.1145/2030112.2030139. | 2026-12-12, checked (abstract; identity on Crossref) | Paper's ref. [76]. Attacks SybilQuery, which hides a real query among k − 1 decoys: with query history, machine learning identifies 93.67% of user trips (k = 5). The paper (p. 31) cites it for de-identifying citizens from historical query data. |
| `dingledine2004tor` | Dingledine, Mathewson, Syverson. *Tor: The Second-Generation Onion Router*. USENIX Security 2004. <https://www.usenix.org/legacy/publications/library/proceedings/sec04/tech/full_papers/dingledine/dingledine.pdf>. | 2026-12-05, checked (§1, §3.1) | Low-latency onion routing. "Tor does not protect against" a global passive adversary; "does not claim to completely solve end-to-end timing or intersection attacks". Not cited by the paper, which names Tor once (p. 39). |

## Video sanitisation

| Key | Source | Checked | Notes |
|---|---|---|---|
| `yang2022faceobf` | Yang, Yau, Fei-Fei, Deng, Russakovsky. *A Study of Face Obfuscation in ImageNet*. ICML 2022; arXiv:2103.06191. | 2026-12-05, checked (abstract, §2) | "face obfuscation does not provide any formal guarantee of privacy"; identity may be inferred from "cues outside faces such as height and clothing". Paper's ref. [105]. |
| `mcpherson2016defeating` | McPherson, Shokri, Shmatikov. *Defeating Image Obfuscation with Deep Learning*. arXiv:1609.00408, 2016. | 2026-12-05, checked (abstract) | Neural networks recognise faces through mosaicing, blurring and P3. Not cited by the paper. |

## Geometry

| Key | Source | Checked | Notes |
|---|---|---|---|
| `snyder1987pp1395` | Snyder. *Map Projections – A Working Manual*. USGS Professional Paper 1395, 1987. <https://pubs.usgs.gov/pp/1395/report.pdf>. | 2026-12-05, checked | Equidistant cylindrical projection, eqs. (12-1) `x = R(λ − λ0) cos φ1`, (12-2) `y = Rφ`, book p. 91 (PDF p. 103). The paper cites Snyder's 1993 book (ref. [88]), not openly available. |
| `usna-equivalents` | Guth. *Approximate Metric Equivalents for Degrees, Minutes, and Seconds*. USNA, last revision 2019-05-08. | 2026-12-05, checked (archived copy) | The original URL (paper's ref. [55]) now shows a retirement notice (site retired 2023-10-15). Archived copy of 2022-02-14: "0.001° = 111 m". |

## Regulation

| Key | Source | Checked | Notes |
|---|---|---|---|
| `faa2021remoteid` | FAA. *Remote Identification of Unmanned Aircraft*. Final rule, 86 FR 4390, 2021-01-15. <https://www.govinfo.gov/content/pkg/FR-2021-01-15/pdf/2020-28948.pdf>. | 2026-12-05, checked | Effective 2021-03-16; operators must comply from 2023-09-16 (p. 4390). The network-based requirement was eliminated (p. 4393); standard Remote ID UA broadcast the § 89.305 message elements (p. 4507): ID, control-station and UA position and altitude, UA velocity, time mark, emergency status. |
| `gdpr2016` | Regulation (EU) 2016/679 (GDPR), OJ L 119, 4.5.2016. | 2026-12-05, checked | Course copy (references of *Threat Modeling and Secure Design*). Art. 2(2)(c) household exemption; Art. 4(1) "any information relating to an identified or identifiable natural person"; Art. 5(2) accountability; Arts. 15, 17, 25; Art. 35(3)(c) DPIA for "systematic monitoring of a publicly accessible area on a large scale". EUR-Lex could not be read this session (it answers scripts with an anti-bot challenge). |
| `edpb2020video` | EDPB. *Guidelines 3/2019 on processing of personal data through video devices*, v2.0 (2020-01-29). | 2026-12-05, checked (§2) | Course copy. §2.3: household exemption "narrowly construed"; it does not cover surveillance that covers "even partially, a public space" (CJEU C-212/13 Ryneš). |
| `ccpa` | California Department of Justice. *California Consumer Privacy Act (CCPA)*. <https://oag.ca.gov/privacy/ccpa>. | 2026-12-05, checked | Official name "California Consumer Privacy Act of 2018"; amended by the CPRA (Proposition 24), in effect since 2023-01-01. |
| `dpdp2023` | India. *The Digital Personal Data Protection Act, 2023* (No. 22 of 2023), assent 2023-08-11. MeitY PDF. | 2026-12-05, checked (title page) | Enacted after the paper's data and not mentioned by it. |
| `easa-faq-drones` | EASA. *Drones (UAS) FAQ*. <https://www.easa.europa.eu/en/the-agency/faqs/drones-uas>. | 2026-12-05, checked (registration items) | Operators upload their registration number into the drone's remote identification system; required for class C1 by `eu2019-945`, Annex, Part 2, point 12(a). |
| `eu2019-945` | Commission Delegated Regulation (EU) 2019/945 on unmanned aircraft systems and on third-country operators of UAS. OJ L 152, 11.6.2019, p. 1. Original text (EUR-Lex PDF supplied by the presenter, kept in `docs/local/`). | 2026-12-05, checked (Art. 3(31); Annex, Parts 2–4 and 6, direct remote identification) | Direct remote identification = "local broadcast" (Art. 3(31)). Class C1 (Part 2, point 12): upload of the operator registration number; real-time broadcast of registration number, serial number, position and height, course and ground speed, pilot position, "received directly by existing mobile devices"; the user cannot modify points ii–v. Same requirement, "unless tethered", for C2 (Part 3, point 14) and C3 (Part 4, point 9); add-on in Part 6. Later amendments not read. |
| `eu2019-947` | Commission Implementing Regulation (EU) 2019/947 on the rules and procedures for the operation of unmanned aircraft. OJ L 152, 11.6.2019, p. 45. Original text (supplied PDF, `docs/local/`). | 2026-12-05, checked (Arts. 2, 3, 14; Annex UAS.OPEN.020–060, UAS.SPEC.060) | Art. 3: open, specific, certified categories. Art. 2(13): direct remote identification. Art. 14(5)(a)(ii): open-category operators register drones "equipped with a sensor able to capture personal data" (unless compliant with Directive 2009/48/EC); 14(8): registration number displayed on the drone. Subcategory A1 with class C1 requires "active and updated direct remote identification". Applies from 1 July 2020 (Art. 23). Later amendments not read. |
| `eu2021-664` | Commission Implementing Regulation (EU) 2021/664 on a regulatory framework for the U-space. OJ L 139, 23.4.2021, p. 161; consolidated text of 22.02.2026 including Implementing Regulation (EU) 2023/203 (supplied PDF, `docs/local/`). | 2026-12-05, checked (Arts. 1–10, 19) | Applies only within UAS geographical zones designated as U-space airspace (Art. 1(2)); network identification is mandatory there (Art. 3(2)(a)). Art. 8: "continuous processing of the remote identification of the UAS throughout the duration of the flight"; messages carry registration number, serial number, position, altitude and height, course and ground speed, pilot position, emergency status, time; authorised users include "the general public as regards information that is deemed public", other U-space service providers, air traffic services, the single common information service provider and "the relevant competent authorities". Applies from 26 January 2023. |

## Course material (local, not in this repository)

Lecturer's slides, Security and Privacy of Smart Environments, Sapienza, A.Y. 2026/27. Checked 2026-12-05; titles and slide numbers again on 2026-12-12.
Cited by the title on the first slide of each set, with the printed slide numbers; *Drones* is short for *Security and Privacy in the Internet of Things: Drones*.

| Slide set (file) | Slides used |
|---|---|
| *Internet of Things Security* (`02 - IoT.pdf`) | 4 (remote attestation), 18 (TOCTTOU), 26–29 (hardware attestation, roots of trust), 32 (hybrid attestation, TrustZone) |
| *Privacy-Preserving Computation* (`04 - Secure computation.pdf`) | 14 (multi-party computation), 23 (semi-honest, malicious, covert), 61–84 (garbled circuits, OT), 87–90 (secret sharing), from 147 (MPC from secret sharing). From PDF p. 95 on, the printed numbers run ahead of the pages |
| *Threat Modeling and Secure Design* (`11 - Threat_modeling_and_secure_design_template.pdf`) | 3 (four questions), 4 (bystanders), 5–7 (DFD, trust boundaries), 9–11 (STRIDE), 15–17 (privacy threat model, LINDDUN, bystanders), 18 (privacy design strategies), 19 (threat to control), 26 (pitfalls) |
| *Drones* (`lecture12-slides.pdf`) | 2, 6–9 (drone DFD and STRIDE), 27 (privacy issues, Remote ID trackability), 33 (defence in depth), 35 (regulation) |
| *Drone Security* (`12b - drones.pdf`, guest lecture) | `cornacchia2026tpsi`. t-PSI work: Cornacchia, Lazzeretti, Rigoni, Ventura, *When Drones Meet Privately: Secure Coordination with t-PSI*, PoPETs 2026(4), DOI 10.56553/popets-2026-0121. Related work by the lecturer; it does not cite Privadome (full text searched). |

## Follow-up work (cited-by search, 2026-12-05)

OpenAlex (W4393952232, 12 citations, 11 listed) and Semantic Scholar (6 citations) were queried.
The citation was confirmed in the citing work's Crossref reference list for:

| Citing work | DOI |
|---|---|
| Dong et al., *Escorting the Confidentiality and Integrity of UAVs: What Exactly Can Trusted Execution Environment Offer?*, ACM Computing Surveys, 2025 | 10.1145/3763788 |
| Alla, Yahia, Loscrì, *TRIDENT: Tri-modal Real-time Intrusion Detection Engine for New Targets*, Computers & Security, 2025 | 10.1016/j.cose.2025.104676 |
| Su et al., *Visually meaningful encryption for UAV image management…*, Peer-to-Peer Networking and Applications, 2025 | 10.1007/s12083-025-02127-0 |
| Xing et al., *TriFSS*, IEEE ICC 2023 (cites the arXiv version) | 10.1109/ICC45041.2023.10279374 |
| Tariq, Ahanger, Ahmed, *Systematic review of trends in deep learning for UAV cybersecurity*, Frontiers in AI, 2026 | 10.3389/frai.2026.1752124 |
| Ahmad et al., *Flight into the future…*, Artificial Intelligence Review, 2025 | 10.1007/s10462-025-11449-7 |

Two OpenAlex entries (a hotel-marketing study, DOI 10.21272/mmi.2024.1-09, and a media-ethics study, DOI 10.26740/jsm.v9n1.p283-301) do not cite Privadome in their Crossref reference lists: indexing errors.
dblp could not be queried by script (anti-bot challenge); search it by hand if needed.

## Tooling

| Source | Checked | Notes |
|---|---|---|
| EMP toolkit, <https://github.com/emp-toolkit>: `emp-tool` `e8a06ebea2`, `emp-ot` `5ef3187393`, `emp-sh2pc` `61589f5211` | 2026-12-12 | Last commits before the artifact's date (2022-05-02); used to run the garbled-circuit program. |
| Linux 4.9, `fs/read_write.c`, <https://github.com/torvalds/linux/blob/v4.9/fs/read_write.c> | 2026-12-12 | `vfs_read` passes `pos` on and `new_sync_read` writes the new position back (l. 431–446, 460–482). |
| ROS 2 Galactic, `rclcpp_components/src/node_main.cpp.in`, <https://github.com/ros2/rclcpp/tree/galactic> | 2026-12-12 | The generated executable only loads the node's shared library (`class_loader`). |
| Slidev docs, <https://github.com/slidevjs/slidev/tree/main/docs> (commit `dd05e1d`) | 2026-12-05 | Notes = last comment block of a slide; `src:` imports; directory conventions; export needs `playwright-chromium`; GitHub Pages workflow. |
| `@slidev/cli` on npm | 2026-12-05 | Latest 53.2.1 (2026-11-29), Node ≥ 22.22.0. |
| GitHub Docs, *About READMEs* | 2026-12-05 | A README in `.github/` takes precedence over the root README, so `.github/` has none. |
| W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, Recommendation 12 December 2024, <https://www.w3.org/TR/WCAG22/> | 2026-12-05 | Relative luminance (threshold 0.04045) and contrast ratio (L1 + 0.05)/(L2 + 0.05); SC 1.4.3 text 4.5:1 (AA), 1.4.6 7:1 (AAA), 1.4.11 non-text 3:1. Used by `scripts/check_contrast.py`. |
| GitHub API, latest releases of `actions/checkout`, `actions/setup-node`, `actions/upload-artifact`, `pnpm/action-setup` | 2026-12-05 | v7.0.1, v7.2.0, v7.0.2, v6.1.1; pinned by commit SHA in `.github/workflows/ci.yml`. |
| GitHub API, latest releases of `actions/configure-pages`, `actions/upload-pages-artifact`, `actions/deploy-pages` | 2026-12-05 | v6.0.0, v5.0.0, v5.0.1; pinned by commit SHA in `.github/workflows/pages.yml`. |
| GitHub Docs, *What is GitHub Pages?*; *About rulesets*; *Changing the visibility of your GitHub Pages site* (Enterprise Cloud) | 2026-12-05 | Pages and rulesets on private repositories need GitHub Pro, Team or Enterprise Cloud; a Pages site can be published privately only with Enterprise Cloud, so this site is public. |
| Sapienza Università di Roma, *Manuale di Identità Visiva: Elementi base* (PDF, last modified 2024-01-29). Official URL <https://www.uniroma1.it/sites/default/files/field_file_allegati/elementibase_brand_acrhitecture_rev.pdf> returned "Pagina non trovata" on 2026-12-05; read from the Internet Archive capture of 2026-09-14, whose SHA-1 matches the archive's record of the original. | 2026-12-05, checked (pp. 12–14 of the PDF) | p. 12: Open Sans semibold, regular, light; Arial when Open Sans is missing. p. 13: Rosso PMS 202 EC = RGB 130, 36, 51 = HTML 822433; Oro PMS 871 EC (no RGB); Nero 000000; Bianco FFFFFF. p. 14: six complementary pairs; the right column is for charts, tables and text boxes, including multimedia presentations; used here: PMS 110 EC (215, 169, 0), PMS 7536 EC (170, 163, 142), PMS 7534 EC (215, 211, 199). The 2007 and 2013 editions use Frutiger instead of Open Sans. |
| `@fontsource/open-sans` 5.3.0 on npm | 2026-12-05 | Licence OFL-1.1 (package `LICENSE`, Copyright 2020 The Open Sans Project Authors). Bundled into the site, no web-font requests. |
| Creative Commons, *Attribution 4.0 International* legal code, <https://creativecommons.org/licenses/by/4.0/legalcode.txt>; SPDX `MIT` text (`spdx/license-list-data`) | 2026-12-05 | Copied unchanged into `LICENSE`; MIT text reflowed, copyright line filled in `LICENSE-CODE`. |
| shields.io static badges, `https://img.shields.io/badge/<label>-<message>-<colour>` | 2026-12-05 | Three test badges returned SVGs titled "slides: live", "PDF: download", "GitHub Pages: deployments". |
