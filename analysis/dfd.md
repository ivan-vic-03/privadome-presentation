# Data flow diagram of the scenario

Own DFD of the scenario, in the notation of the course (lesson 11, slide 5; lesson 12, slide 8):
rectangle = external entity, rounded box = process, cylinder = data store, arrow = data flow, dashed box = trust boundary.
It is drawn from the paper's text (§2, §4), not from Figure 1.
Slides: [4 DFD](../slides/pages/04-dfd.md), [9 solution](../slides/pages/09-solution.md), [17 clincher](../slides/pages/17-clincher.md).

## Elements

| ID | Element | Type | Source in the paper |
|---|---|---|---|
| E1 | Bystander citizen (filmed, never asked) | external entity | p. 29–30 |
| E2 | E-commerce company / delivery service provider (DSP) | external entity | p. 32–33 |
| P1 | Camera app, publishes `VideoFeed`; with PD-ROS, the only application with raw access to the camera | process, drone normal world | p. 38, Fig. 5 |
| P6 | ROS 2 applications that consume the video (navigation, upload) | process, drone normal world | p. 38, Fig. 5 |
| P2 | Location reporting (identity, position, heading) | process, drone | p. 31 (step 1) |
| P3 | Regulatory authority service | process | p. 31–32 |
| D1 | Footage store (on board or operator cloud) | data store | p. 29 |
| D2 | Drone registry and live location log | data store | p. 32; offline log p. 40 |
| *Added by Privadome* | | | |
| P4 | Citizen app (PD-MPC client, φ test) | process, citizen's phone | p. 31, Algorithm 2 |
| P5 | Trusted sanitizer and audit logger (TrustZone secure world) | process, drone secure world | p. 38, Fig. 5 |
| D3 | Audit trail (signed manifests, attestation measurements) | data store, secure world | p. 38–39 |

| ID | Flow | Crosses |
|---|---|---|
| F1 | E1 → P1: image of the person (optical) | public space → drone |
| F2 | P6 → D1 → E2: footage and telemetry (raw today, sanitised with PD-ROS) | drone → operator |
| F3 | P2 → P3 → D2: identity, live position, heading | drone → regulator |
| F4 | E1 → P4: own location (GNSS) | inside the phone |
| F5 | P4 ↔ P3: MPC messages (shares, OT); masked results to the citizen | phone ↔ regulator |
| F6 | P1 → P5 → P6: raw frames in, sanitised frames out on `PrivVideoFeed`, through Sanitizer-FE; replaces F9 | normal ↔ secure world |
| F7 | P5 ↔ D3: manifests and measurements stored; read back and signed on request (p. 38) | inside secure world |
| F8 | P4 ↔ P5: audit request, signed audit trail (anonymous, e.g. Tor) | phone ↔ drone, via regulator or direct |
| F9 | P1 → P6: raw frames on `VideoFeed`; only without Privadome (Fig. 5 crosses this arrow out) | inside the drone normal world |

The camera and the applications are separate processes because their privileges differ: on a well-intentioned drone with PD-ROS, the applications no longer receive raw frames, except vetted cases (p. 38).
Sanitizer-FE, a normal-world application that relays the frames to P5, is left out at this level of detail; slide 12 shows it.

## Trust boundaries

| ID | Boundary | Trust assumption in the paper |
|---|---|---|
| T1 | Citizen's phone | the citizen's own device |
| T2 | Regulatory authority | honest-but-curious; no collusion with operators (p. 32) |
| T3 | Drone, normal world | controlled by the DSP: not trusted (p. 33); ROS apps may be malicious (pp. 39, 47–48) |
| T4 | Drone, secure world | trusted root (TrustZone): it attests the normal world (pp. 32–33, 38); its own integrity rests on boot-time attestation (p. 47) |
| T5 | Operator cloud | e-commerce company: trusted only to deploy trusted hardware (p. 32) |

## Scenario without Privadome

```mermaid
flowchart LR
  E1["E1 Bystander citizen"]
  E2["E2 E-commerce company / DSP"]
  subgraph T3["T3 Drone (DSP-controlled)"]
    P1("P1 Camera app")
    P6("P6 ROS 2 apps")
    P2("P2 Location reporting")
  end
  subgraph T5["T5 Operator cloud"]
    D1[("D1 Footage store")]
  end
  subgraph T2["T2 Regulatory authority"]
    P3("P3 Regulator service")
    D2[("D2 Registry + live locations")]
  end
  E1 -- "F1 image (optical)" --> P1
  P1 -- "F9 raw frames" --> P6
  P6 -- "F2 footage, telemetry" --> D1
  D1 --> E2
  P2 -- "F3 ID, position, heading" --> P3
  P3 --> D2
  style T2 stroke-dasharray: 6 4
  style T3 stroke-dasharray: 6 4
  style T5 stroke-dasharray: 6 4
```

## Scenario with Privadome

```mermaid
flowchart LR
  E1["E1 Bystander citizen"]
  E2["E2 E-commerce company / DSP"]
  subgraph T1["T1 Citizen's phone"]
    P4("P4 Citizen app (PD-MPC)")
  end
  subgraph T3["T3 Drone normal world (untrusted)"]
    P1("P1 Camera app")
    P6("P6 ROS 2 apps")
    P2("P2 Location reporting")
  end
  subgraph T4["T4 Drone secure world (TrustZone)"]
    P5("P5 Trusted sanitizer + audit logger")
    D3[("D3 Audit trail")]
  end
  subgraph T5["T5 Operator cloud"]
    D1[("D1 Footage store")]
  end
  subgraph T2["T2 Regulatory authority"]
    P3("P3 Regulator service")
    D2[("D2 Registry + live locations")]
  end
  E1 -- "F1 image" --> P1
  P1 -- "F6 raw frames" --> P5
  P5 -- "F6 sanitised frames" --> P6
  P5 <-- "F7 manifests, measurements" --> D3
  P6 -- "F2 sanitised footage" --> D1
  D1 --> E2
  P2 -- "F3 ID, position, heading" --> P3
  P3 --> D2
  E1 -- "F4 own location" --> P4
  P4 <-- "F5 MPC: shares, OT, masked results" --> P3
  P4 <-- "F8 audit request / trail (Tor)" --> P5
  style T1 stroke-dasharray: 6 4
  style T2 stroke-dasharray: 6 4
  style T3 stroke-dasharray: 6 4
  style T4 stroke-dasharray: 6 4
  style T5 stroke-dasharray: 6 4
```
