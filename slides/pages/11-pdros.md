---
clicks: 3
section: Solution
---

# The drone shows that apps see only blurred video

<PdRosFlow :step="$clicks" />

<Cite>§4 and Figure 5 (pp. 37–39). FE: front end; SMC: secure monitor call; SROS: Secure ROS. Prototype: NVIDIA Xavier NX, Trusty TEE.<br>Course: <em>Internet of Things Security</em>, slides 4 (attestation) and 32 (TrustZone).</Cite>

<!--
- today: apps read raw VideoFeed
- click: Sanitizer-FE only VideoFeed subscriber
- SMC → secure world, box blur
- apps read PrivVideoFeed
- click: launcher sends SROS manifests to secure world
- secure-world logger attests kernel, ROS 2, SROS
- click: logger signs, sends time-stamped trail
- this is the design: published code lacks the trail
- checks: integrity, Sanitizer-FE, pub/sub (pp. 38–39)
-->
