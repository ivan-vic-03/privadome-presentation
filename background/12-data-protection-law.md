# Data protection law: GDPR, CCPA, DPDP Act

Slides: [3 scenario and DFD](../slides/pages/03-dfd.md), [15 code and text](../slides/pages/15-code-and-text.md).

## 1. What it is

**GDPR** (Regulation (EU) 2016/679).
- Personal data is "any information relating to an identified or identifiable natural person" (Art. 4(1)).
- Processing "by a natural person in the course of a purely personal or household activity" is out of scope (Art. 2(2)(c)).
- The controller "shall be responsible for, and be able to demonstrate compliance" ("accountability", Art. 5(2)).
- Data subjects have rights of access (Art. 15) and erasure (Art. 17).
- Controllers must apply data protection by design and by default (Art. 25).
- A DPIA is required for "a systematic monitoring of a publicly accessible area on a large scale" (Art. 35(3)(c)).

**EDPB Guidelines 3/2019 on video devices** (v2.0, 2020).
- The household exemption "must be narrowly construed".
- It does not cover cameras that cover "even partially, a public space" (§2.3, citing CJEU C-212/13 Ryneš).

**CCPA.** California Consumer Privacy Act of 2018, amended by the CPRA (Proposition 24), in effect since 1 Jan 2023. Rights include knowing about and deleting the personal information a business collected.

**DPDP Act.** India's Digital Personal Data Protection Act, 2023 (No. 22 of 2023), assent 11 Aug 2023.

## 2. How Privadome uses it

- The paper says that GDPR, "California's Consumer Protection Act (CCPA)" and "India's recent Digital Personal Data Protection Bill (2023)" call for accountability mechanisms (p. 30).
- Privadome offers one: an audit trail that a citizen can request.

## 3. Limitations and open points

- The paper claims that GDPR obliges data gatherers to protect only "registered end-users" (p. 30). Art. 4(1) covers any identifiable person, including bystanders on video (EDPB §2.3).
- The CCPA is misnamed, and the DPDP Bill had become an Act ([`analysis/paper-errata.md`](../analysis/paper-errata.md) E2–E4).
- Privadome gives *evidence* for accountability (Art. 5(2)). It does not replace a DPIA (Art. 35) or a legal basis for filming.
- The regulator's live location log is itself personal data when drones can be linked to delivery customers (Ding et al. 2022). The paper does not discuss this.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Is a bystander on drone video a data subject under GDPR? | GDPR Art. 4(1); EDPB §2.3 |
| Which GDPR principle does an audit trail support? | GDPR Art. 5(2) |

## 5. References

`gdpr2016`, `edpb2020video`, `ccpa`, `dpdp2023`, `ding2022routing`, `pillai2024privadome`.
