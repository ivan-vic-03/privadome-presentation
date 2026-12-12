# ROS 2 and its security (SROS, SROS2)

Slides: [11 PD-ROS](../slides/pages/11-pdros.md).

## 1. What it is

- **ROS / ROS 2.**
  - Robotics middleware: applications ("nodes") exchange messages on named *topics* through publish/subscribe.
  - ROS 2 runs on DDS.
  - In ROS 1 all traffic was in clear text, and there was no access control on which topics a node may use (White et al. 2016, §II–III).
- **SROS** (ROS 1; White et al. 2016, arXiv, 2 pages):
  - TLS for all transport;
  - a per-node X.509 certificate signed by a CA, with *access-control policies* embedded in certificate extensions;
  - AppArmor profiles for processes;
  - audit, complain and enforce modes.
- **SROS2** (ROS 2 documentation, rolling, checked 2026-12-05):
  - DDS-Security plugins.
  - Each node runs in an *enclave* with six files: identity CA certificate, node certificate and key, permissions CA certificate, signed governance, signed permissions.
  - `permissions.xml` lists `allow_rule` entries per topic for publish and subscribe, signed by the Permissions CA.
  - Security is off by default. With `ROS_SECURITY_ENABLE=true` but without `ROS_SECURITY_STRATEGY=Enforce`, non-compliant participants still start without security.

## 2. How Privadome uses it

- PD-ROS relies on SROS application *manifests* (the topics an application publishes and subscribes to) to force the camera feed through the sanitizer (pp. 37–38).
- It stores each manifest in the secure world as part of the audit trail (p. 38). In the artifact, a patched `ros2 run` sends the enclave's `permissions.xml` to the secure world, which does not store it ([`analysis/artifact-review.md`](../analysis/artifact-review.md) R13, R23).

## 3. Limitations and open points

- The paper says SROS binds "the application's code and this manifest" and detects modified code (p. 38). The sources describe certificates that bind *policies* to *node identities*; White et al. (2018) attach policies to node namespaces, "as opposed to … the executable's path". Code integrity must come from attestation ([`analysis/paper-errata.md`](../analysis/paper-errata.md) E6).
- Applications can bypass ROS topics through sockets or shared memory (factor F2; Beck et al. 2020).
- The artifact's demo permissions allow every topic (`rt/*`), so they would not stop a viewer from reading the raw feed (R14).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| What does a manifest contain, and who checks it? | p. 38; ROS 2 *Access controls* tutorial |
| What does SROS bind to an X.509 certificate? | White et al. 2016, §III |
| What happens with security enabled but not enforced? | ROS 2 *About security* page |

## 5. References

`white2016sros`, `white2018ppac`, `ros2-security-docs`, `beck2020privaros`, `pillai2024privadome`.
