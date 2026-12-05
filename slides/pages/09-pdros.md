---
clicks: 3
---

# The drone shows that apps see only blurred video

<PdRosFlow :step="$clicks" />

<Cite>§4 and Figure 5 (pp. 37–39). Prototype: ARM TrustZone, Trusty TEE, NVIDIA Xavier NX. Course: lesson 2 (attestation).</Cite>

<!--
- today: apps read raw VideoFeed
- click: Sanitizer-FE only VideoFeed subscriber
- SMC → secure world, box blur
- apps read PrivVideoFeed
- click: launcher stores manifests
- logger attests kernel, ROS 2, SROS per launch
- click: citizen gets signed, time-stamped trail
- checks: integrity, Sanitizer-FE, pub/sub (pp. 38–39)
-->
