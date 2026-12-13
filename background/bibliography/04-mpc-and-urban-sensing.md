# Faster oblivious transfer and private urban sensing

Privadome references: `[3]`, `[29]` (pp. 36, 40, 41, 44). The frameworks `[20]`, `[35]`, `[75]` are compared in [note 5](../05-mpc-frameworks.md).
Read first: [MPC foundations](../04-mpc-foundations.md).
Slides: [13 limitations](../../slides/pages/13-limitations.md), [14 leaks](../../slides/pages/14-leaks.md).

## 1. What the cited works say

**Silver** (Couteau, Rindal, Raghuraman, CRYPTO 2021, `[29]`): oblivious transfer with almost no communication.
- MPC consumes millions of oblivious transfers (OT). Classic methods exchange data for each of them.
- With *silent* OT the two parties exchange a short seed, and each expands it on its own into millions of transfers.
- For 10⁷ transfers Silver sends 122 KB, about 1300 times less than the classic IKNP protocol, and it is also faster.
- The price: its security rests on a new assumption, tested experimentally and not proved (§1.2).

**Abidi et al.** (NDSS 2022, `[3]`): private pollution maps.
- Taxis with sensors measure the air in a city. A client asks for the pollution in some area.
- *Both* sides have a secret: the client hides where it asks; the fleet hides where its taxis are.
- The client's secret is protected with two-party computation (EMP). The fleet's secret is protected with differential privacy, that is, calibrated noise added to the result, and with a minimum size of the area.
- They ran the client on a real Android phone: 0.57 s to 2.67 s for an average (Table V).

## 2. How Privadome uses them

| Claim in the paper | Correct? |
|---|---|
| Silver promises "up to 1300× reduction" in the OT step (p. 40) | Yes, for that step only. The other messages of the protocol remain, so a query would not shrink by 1300× ([errata](../../analysis/paper-errata.md) E13) |
| No public MPC framework exists for Android (p. 36) | Abidi et al. had already run an EMP client on one (E9) |
| Drone density maps could reveal the citizen, "e.g., see Abidi et al. [3] for such an attack" (p. 44) | The attack they show goes the other way: a client locates the *fleet* (E10) |
| Their ideas could protect drone fleets from competitors (p. 41) | Plausible, with a conflict: see below |

**The conflict** (own analysis). Differential privacy blurs the answer. Privadome must return exact drone identities, because the citizen needs them for the audit. This is why p. 40 proposes proxy identifiers, not noise.

## 3. Limitations

- Silver was measured on one machine, not over a mobile network.
- Nobody has combined either work with PD-MPC, so any gain is a guess.

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why would Silver not make a query 1300 times smaller? | `[29]` §7 |
| What do Abidi et al. protect that Privadome does not? | Privadome §6, p. 41 |

## 5. References

`abidi2022urbansensing`, `couteau2021silver`, `pillai2024privadome`.
