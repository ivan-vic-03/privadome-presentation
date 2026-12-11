# Delivery drones, regulation and privacy concerns

Slides: [3 scenario](../slides/pages/03-scenario.md), [6 problem](../slides/pages/06-problem.md).

## 1. What it is

- Delivery drones carry cameras for navigation and obstacle avoidance. Their footage can capture people on the ground and private spaces (paper, p. 29).
- Course view: drones *sense, decide, act, communicate*; they are cyber-physical, mobile, constrained, and "data collector[s]" of "cameras and sensors on people and places" (lesson 12, slides 2 and 6).
- Regulation identifies drones (registration, Remote ID) and sorts operations into risk categories. In the EU these are *open*, *specific* and *certified*; traffic management is called U-space (lesson 12, slide 35).
- **US Remote ID final rule** (FAA, 86 FR 4390, 15 Jan 2021; operators comply from 16 Sep 2023):
  - The rule dropped the proposed *network* reporting through Remote ID service suppliers (86 FR 4393).
  - Standard Remote ID drones *broadcast* their identity, the position and altitude of drone and control station, velocity, a time mark and emergency status (§ 89.305, 86 FR 4507).
- **EU rules** (Regulations 2019/945 and 2019/947 as published in 2019; 2021/664 consolidated to 22 Feb 2026):
  - Operations are *open*, *specific* or *certified* (2019/947, Art. 3).
  - Operators register; in the open category this includes any drone "equipped with a sensor able to capture personal data" (Art. 14(5)(a)(ii)). The registration number is displayed on the drone (Art. 14(8)).
  - *Direct* remote identification is a "local broadcast" (2019/947, Art. 2(13)). A class C1 drone broadcasts, in real time, the operator's registration number, its serial number, position and height, course and ground speed, and the pilot's position, receivable "by existing mobile devices" (2019/945, Annex, Part 2, point 12).
  - *Network* identification exists only in U-space airspace that a Member State designates (2021/664, Arts. 1(2), 3(2); applies from 26 Jan 2023). It processes each drone's remote identification "throughout the duration of the flight" and passes it to authorised users, among them "the relevant competent authorities" and the general public for information "deemed public" (Art. 8(1), 8(4)).
- Public concern: in a February 2020 Google Surveys poll (≥1,500 answers per question):
  - 88% of Americans think delivery drones should not record on their property;
  - 83% think drone data should not be used for marketing (Covington 2020).

## 2. How Privadome uses it

- It assumes a city-scale regulatory authority that knows each drone's identity and receives real-time location updates (§2, p. 31, Figure 1, step 1). The paper cites the FAA rule as an example of such a requirement.
- It targets the regulated *delivery* sector only. Unregulated, rogue drones are left to other methods (pp. 30, 33).

## 3. Limitations and open points

- The FAA final rule requires broadcast, not reporting to the FAA, contrary to the paper's wording (p. 31; [`analysis/paper-errata.md`](../analysis/paper-errata.md) E5). A regulator with live locations needs a network Remote ID or traffic-management service.
- In EU U-space airspace, the network identification service gives competent authorities live drone positions (2021/664, Art. 8). This is the closest match to the regulator Privadome assumes, but it covers only designated U-space airspace, not every city.
- Later amendments to Regulations 2019/945 and 2019/947 were not read.
- Remote ID "helps accountability but makes drones trackable" (lesson 12, slide 27). Broadcast trajectories can link delivery customers to their purchases (Ding et al. 2022).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What does Privadome assume the regulator knows about each drone? | §2, p. 31 |
| Which drones are out of scope, and why? | §1, p. 30; §2, p. 33 |
| What does the FAA final rule actually require drones to transmit, and to whom? | 86 FR 4393 and 4507 |
| Who receives live drone positions under the EU U-space rules, and where? | Reg. 2021/664, Arts. 1(2), 3(2), 8 |

## 5. References

`faa2021remoteid`, `eu2019-945`, `eu2019-947`, `eu2021-664`, `covington2020zebra`, `ding2022routing`, `pillai2024privadome`. Course: lesson 12, slides 2, 6, 27, 35.
