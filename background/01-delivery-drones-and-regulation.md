# Delivery drones, regulation and privacy concerns

Slides: [3 scenario and DFD](../slides/pages/03-dfd.md), [7 problem](../slides/pages/07-problem.md).

## 1. What it is

- Delivery drones carry cameras for navigation and obstacle avoidance. Their footage can capture people on the ground and private spaces (paper, p. 29).
- Course view: drones *sense, decide, act, communicate*. They are cyber-physical, mobile and constrained, and "data collector[s]" of "cameras and sensors on people and places" (*Drones*, slides 2 and 6).
- In the EU, operations are *open*, *specific* or *certified*, by risk (Reg. 2019/947, Art. 3). Traffic management is called U-space (*Drones*, slide 35).
- EU operators register, also in the open category if the drone has "a sensor able to capture personal data", toy drones excepted (Art. 14(5)(a)(ii)). The drone displays the registration number (Art. 14(8)).

**Who learns where a drone is?** Remote identification comes in two forms, and the difference matters for Privadome.

| Rule | Form | What it sends, and to whom |
|---|---|---|
| US final rule (FAA, 86 FR 4390, 15 Jan 2021; operators comply from 16 Sep 2023) | Broadcast only. The proposed reporting over the network was dropped (86 FR 4393). | Identity, position and altitude of drone and control station, velocity, a time mark and emergency status (§ 89.305, 86 FR 4507). Nothing is sent to the FAA. |
| EU *direct* remote identification (Reg. 2019/947, Art. 2(13); 2019/945, Annex, Part 2, point 12, class C1) | "Local broadcast" | Operator's registration number, serial number, position and height, course and speed, and the pilot's position, receivable "by existing mobile devices". |
| EU *network* identification (Reg. 2021/664, Arts. 1(2), 3(2), 8; applies from 26 Jan 2023) | Over the network, only in U-space airspace designated by a Member State | The drone's identification "throughout the duration of the flight", to authorised users. Among them are "the relevant competent authorities"; the public gets only information "deemed public". |

**Public concern.** In a Google Surveys poll of February 2020 (at least 1,500 answers per question), 88% of Americans thought delivery drones should not record on their property, and 83% that drone data should not be used for marketing (Covington 2020).

## 2. How Privadome uses it

- It assumes a city-scale regulatory authority that knows each drone's identity and receives live positions (§2, p. 31, Figure 1, step 1).
- It covers the regulated *delivery* sector only. Unregistered and rogue drones are left to other methods (pp. 30, 33).

## 3. Limitations and open points

- The paper cites the FAA rule as an example of live reporting to a regulator, but that rule only requires broadcast ([errata](../analysis/paper-errata.md) E5).
- The closest match to the regulator Privadome assumes is EU network identification. It exists only in designated airspace, not in every city.
- Remote ID "helps accountability but makes drones trackable" (*Drones*, slide 27). Broadcast routes can link delivery customers to their purchases ([bibliography note 2](bibliography/02-airspace-tee-and-routing.md)).
- Later amendments to Regulations 2019/945 and 2019/947 were not read.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What does Privadome assume the regulator knows about each drone? | §2, p. 31 |
| Which drones are out of scope, and why? | §1, p. 30; §2, p. 33 |
| Who receives live drone positions under the US and the EU rules? | Table above |

## 5. References

`faa2021remoteid`, `eu2019-945`, `eu2019-947`, `eu2021-664`, `covington2020zebra`, `ding2022routing`, `pillai2024privadome`. Course: *Drones*, slides 2, 6, 27, 35.
