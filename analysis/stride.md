# Short STRIDE on PD-ROS

Security threats to the drone side (trust boundaries T3 and T4 of [`dfd.md`](dfd.md)), using STRIDE per element (*Threat Modeling and Secure Design*, slides 9–10; drone example: *Drones*, slide 9).
Slide 4 ([`slides/pages/04-threats.md`](../slides/pages/04-threats.md)) marks the starred rows on the DFD; slide 6 ([`slides/pages/06-stride.md`](../slides/pages/06-stride.md)) lists all six.

| ID | STRIDE | Element | Threat | Status | Evidence |
|---|---|---|---|---|---|
| S1 | Spoofing | F8 | A drone answers with another drone's or an old audit trail. | partly | Entries are time-stamped and the secure world signs the trail it sends (p. 38). No challenge nonce binding the answer to the request is described. |
| T1 ★ | Tampering | P1, P6 | The normal world is modified after it was attested (time of check to time of use). | partly | Acknowledged as factor F1; mitigation left to future work (TOCTOU attestation, Nunes et al. 2021; path attestation) (p. 47). |
| R1 | Repudiation | P6, D3 | The operator denies how footage was processed. | addressed | Signed manifests in the secure world (p. 38). The published code neither stores nor signs them ([`artifact-review.md`](artifact-review.md) R23). |
| I1 ★ | Information disclosure | P6 | A malicious ROS app bypasses SROS (raw sockets, shared memory) or signals through a covert bit in the stream. | not addressed | Factors F2 and F3; MAC hardening "also appl[ies]" (p. 39); covert channels "out of scope" (p. 48). The demo keystore grants `rt/*` to all apps ([`artifact-review.md`](artifact-review.md) R14). |
| D1 | Denial of service | F8 | A drone does not answer audit requests. | addressed by policy | It "can be reported" (p. 32). |
| E1 ★ | Elevation of privilege | P1, P6 | A zero-day in the normal-world kernel, ROS 2 or SROS. | not addressed | Explicitly assumed away (p. 39). Code integrity is also not what SROS provides ([`paper-errata.md`](paper-errata.md) E6). |
