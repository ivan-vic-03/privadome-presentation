# Review of the published artifact

Artifact: *Code for Privadome*, Zenodo DOI 10.5281/zenodo.6442206 (`PrivaDome.zip`, SHA-256 `7c445d2e…da0`, read on 2026-12-05).
The code was **read, not built or run**. Every item is an own reading of the source, with file and line, and is presented as a reproducibility gap, not as a flaw of the design in the paper.
Paths are relative to `PrivaDome-master/`.

## PD-MPC, MOTION implementation (`PD-MPC/GMW-MOTION/`)

| # | Where | What the code does | Why it matters |
|---|---|---|---|
| R1 | `privadome/common/privadome.cpp` l. 29, 37–59 | Every input (coordinates, thresholds, identities, masks, cosines) is encoded with 16 fractional bits into `uint32` (MOTION2NX `fixed_point::encode`). | Products double the scale and there is no truncation (`truncate_shared` exists in MOTION2NX but is unused). |
| R2 | same, l. 72–73 | `NearbyLat = (latDiff − latVicinity) × clientMask × regMask`: three encodings multiplied, so scale 2^48 reduced mod 2^32. | With integer masks the product is 0 mod 2^32; otherwise its sign is unrelated to the true sign ([`scripts/check_fixed_point.py`](../scripts/check_fixed_point.py), last block). |
| R3 | same, l. 63–66 | `latDiff = X_r − X_c`: signed, no absolute value. | The vicinity test is one-sided (see [`paper-errata.md`](paper-errata.md) A2). |
| R4 | same, l. 82–83 | `x_2 = (Y_c − Y_r)·cos + regMaskX`; `y_2 = (X_c − X_r) + regMaskY`. Only the regulatory authority's mask is added (Algorithm 4 adds both parties' masks). | — |
| R5 | same, l. 89–93 | Outputs use `Out()` with no argument. In MOTION the default owner is `kAll` (`share_wrapper.h`, `arithmetic_gmw_gate.h`, checked at commits `6ccf5afc36`, `9db1841f5e` and master), so all parties receive every output. | With R4, the regulatory authority receives `y_2`, knows `X_r` and its own mask, and so learns the citizen's latitude `X_c` (and the longitude from `x_2`). Algorithm 2 reveals results "only to citizen". |
| R6 | `privadome/privadome_main.cpp` l. 47–61, 65 | Masks come from the command line; the program prints only run-time and communication statistics and never decodes the outputs. | The artifact measures cost, not correctness. |
| R7 | `privadome-pt-2/common/phase2.cpp` l. 40–58 | Phase 2 reveals `dotP`, `den_1` (= \|D\|² scaled) and `den_2` (= \|C\|²) separately. | The citizen learns its exact distance to every drone (Algorithm 2 reveals only the product \|D\|²\|C\|²). |
| R8 | `PD-MPC/README.md` | Algorithm 2 is split into two binaries "to avoid overflow issues". | Matches Appendix A2. |

## PD-MPC, garbled-circuit variant (`PD-MPC/GC-EMP/privadome.cpp`)

| # | Where | What the code does |
|---|---|---|
| R9 | l. 95, 102–103 | `count = 100` drones; citizen coordinates parsed with `atoi` (integers only). |
| R10 | l. 75–76 | `num = sum(x1+x2, y1+y2)` and `den_2 = sum(x2+x2, y2+y2)`: sums where Algorithm 3 needs products. |
| R11 | l. 78–81 | `nearby`, `num`, `den_1`, `den_2` are revealed to ALICE (the citizen) for every drone; there is no conditional, unlike Algorithm 3. |
| R12 | l. 63, 68, 88 | π as 3.14 and radians-to-degrees as 57.324 (180/π = 57.296). |

## PD-ROS (`PD-ROS/`)

| # | Where | What the code does | Why it matters |
|---|---|---|---|
| R13 | `0001-changes-in-ros2run-to-send-manifest-to-secure-world.patch` | `ros2 run` passes `…/enclaves/<package>/<executable>/permissions.xml` to a helper (`CA_PATH`) that stores it in the secure world. | The "manifest" is the SROS2 permissions file; no hash of the application binary is sent (see [`paper-errata.md`](paper-errata.md) E6). |
| R14 | `sros2_demo/demo_keystore/enclaves/image_tools/{cam2image,dummy,showimage}/permissions.xml` l. 13–40 | All three enclaves may publish and subscribe to `rt/*`, i.e. every topic. | The demo does not restrict the viewer to the sanitised topic, which is the property PD-ROS relies on (p. 38). The private CA keys are shipped too (`demo_keystore/private/`), as is usual for a demo. |
| R15 | `dev_ws/src/image_tools/src/dummy_node.cpp` l. 193–262 | The sanitiser front end copies 96 × 20-byte blocks to a Trusty trusted application over TIPC and writes the result back into the frame before publishing. | Matches the paper. Raw frames pass through normal-world memory, as the non-TZPC design states (p. 48). The block sizes assume 320×240 RGB frames. |

## What this means for the talk

- The published numbers (Figs. 3–4) measure circuit size and communication, which do not depend on R2–R5. The artifact supports the cost figures, not functional correctness or the stated output privacy.
- R5 is the most important item for a question about trust in the regulatory authority. It is an implementation gap: Algorithm 4 adds both masks and reveals to the citizen only.
