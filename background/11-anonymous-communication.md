# Anonymous communication (Tor)

Slides: [13 limitations](../slides/pages/13-limitations.md).

## 1. What it is

- Tor is a "circuit-based low-latency anonymous communication service" (Dingledine et al. 2004). The client builds a circuit of onion routers "incrementally", negotiating session keys "with each successive hop" (§1).
- Threat model (§3.1): an adversary who observes *some* fraction of traffic, controls some relays and can delay or modify traffic.
  - "Tor does not protect against" a global passive adversary.
  - It "does not claim to completely solve end-to-end timing or intersection attacks" (§3, non-goals).
- Hiding a real query among decoys is weak too: with query history, 93.67% of real trips were identified (SybilQuery, k = 5; Peddinti and Saxena 2011, abstract).

## 2. How Privadome uses it

- Queries "must obviously be anonymous to protect the citizen's identity, failing which the regulatory authority can simply use the set of queries from a citizen to compromise their location privacy". Such an interface can "easily [be] implemented using well-known methods (e.g., Tor)" (p. 39).
- The audit request to a shortlisted drone is also anonymous, directly or through the regulator (p. 32). Why this may still reveal something: [questions](../analysis/questions.md) Q15.

## 3. Limitations and open points

- Tor is neither cited nor evaluated. The reported latency (16.33 ± 4.09 s over 4G for n = 1000, Fig. 4) does not include Tor, and Tor would also carry 6.59 MB per query.
- Periodic queries, e.g. every 5 minutes (p. 37), create a timing pattern, and the regulator sees both the MPC traffic and its own drone data. Linking by timing is the kind of attack Tor does not claim to stop (own analysis).
- Anonymity also removes accountability for the citizen's inputs. Anonymous, unlinkable queries make probing with fake locations cheap ([hypotheses](../analysis/hypotheses.md) H1–H2).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Why must queries be anonymous if MPC already hides the location? | p. 39 |
| What does Tor not protect against? | Dingledine et al. 2004, §3 (non-goals) and §3.1 |

## 5. References

`dingledine2004tor`, `peddinti2011obfuscation`, `pillai2024privadome`.
