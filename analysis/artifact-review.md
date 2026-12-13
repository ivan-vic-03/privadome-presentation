# Review of the published code

Artifact: *Code for Privadome*, Zenodo DOI 10.5281/zenodo.6442206 (`PrivaDome.zip`, SHA-256 `7c445d2e…da0`).
Everything here is own analysis. Each item is a gap between the published code and the paper, not a flaw of the design; the authors may have used other code for their measurements.
Paths are relative to `PrivaDome-master/` (local copy in `docs/local/`, not in git).

The last column of each table says how the item was established:

- **run**: the authors' code was executed on 2026-12-12 ([`scripts/artifact/run.py`](../scripts/artifact/run.py), recorded in [`scripts/check_artifact.py`](../scripts/check_artifact.py));
- **computed**: derived from the code's formulas by `check_artifact.py`;
- **read**: from the source only. The ROS nodes, the Trusty application as a whole and the kernel patches need the Jetson board and were not run.

## Main findings

1. The regulatory authority can compute the citizen's position, the secret PD-MPC protects (R4, R5).
2. The citizen can compute the position of every drone, near or not (R16).
3. The vicinity test gives wrong answers (R2, R3).
4. The audit trail is not implemented (R23), and the "blur" is not a blur (R24).

## PD-MPC, MOTION implementation (`PD-MPC/GMW-MOTION/`)

| # | Where | What the code does | Why it matters | How |
|---|---|---|---|---|
| R1 | `privadome/common/privadome.cpp` l. 29, 37–59 | Every input (coordinates, thresholds, identities, masks, cosines) is encoded with 16 fractional bits into `uint32` (MOTION2NX `fixed_point::encode`). | Products double the scale and there is no truncation (`truncate_shared` exists in MOTION2NX but is unused). | read |
| R2 | same, l. 72–73 | `NearbyLat = (latDiff − latVicinity) × clientMask × regMask`: three encodings multiplied, so scale 2^48 reduced mod 2^32. | The sign is lost: a drone 70 m away counted as far, one 5 km away as near. Right for half of random drones; always 0 with whole-number masks. | run |
| R3 | same, l. 63–66 | `latDiff = X_r − X_c`: signed, no absolute value. | The vicinity test is one-sided: it accepts any drone to the south-west (see [`paper-errata.md`](paper-errata.md) A2). | run |
| R4 | same, l. 82–83 | `x_2 = (Y_c − Y_r)·cos + regMaskX`; `y_2 = (X_c − X_r) + regMaskY`. Only the regulatory authority's mask is added. | Algorithm 4 adds one mask from each party (line MFP7, p. 46). | read |
| R5 | same, l. 89–93 | Outputs use `Out()` with no argument. In MOTION the default owner is `kAll`, so all parties receive every output. | With R4, the authority removes its own mask and gets the citizen's latitude and longitude. Algorithm 2 reveals results "only to citizen" (p. 35); Algorithm 4 reveals X and Y to both, but masked by both (line MFP11). | run |
| R6 | `privadome/privadome_main.cpp` l. 47–61, 65 | Masks come from the command line; the program prints only run-time and communication statistics and never decodes the outputs. | The artifact measures cost, not correctness. | run |
| R7 | `privadome-pt-2/common/phase2.cpp` l. 40–58 | Phase 2 reveals `dotP`, `den_1` (= \|D\|² scaled) and `den_2` (= \|C\|²) separately. | The citizen learns its distance to every drone (Algorithm 2 reveals only the product \|D\|²\|C\|²). `den_1` is stored as 0 if the drone moved less than 9.7 m. | computed |
| R8 | `PD-MPC/README.md` | Algorithm 2 is split into two binaries "to avoid overflow issues". | Matches Appendix A2. | read |
| R16 | `privadome.cpp` l. 72–73, 82–83 | In `x_2` the mask has scale 2^16 and the product it hides 2^32. The same two masks also multiply the vicinity values; Algorithm 4 has separate ones. | The mask moves the longitude by at most 54 m. From there the citizen solves for both masks and gets the drone's exact position: 3 of 3 drones in the recorded run, over 99% of simulated ones (masks below 32). | run, computed |
| R17 | `phase2.cpp` l. 44–51 | `x2` and `y2` are multiplied by 1000, the masks subtracted from them are not. | 999 times the mask stays in C. Following the README gives cos φ = 1.48. | run |
| R18 | `privadome_main.cpp`; `privadome.cpp` l. 30 | Negative numbers in a list are refused as options. n = 1000 is fixed, and list lengths are not checked. | Western longitudes and southern latitudes cannot be entered as the README shows. | run; n, lengths: read |
| R19 | both programs | Lines M12–M17 of Algorithm 2 (vicinity test, angle, comparison with θ on the phone) are in no program. | Nothing in the artifact outputs which drones see the citizen. | read |
| R20 | both programs, n = 1000 | 7.1 MB go from the authority to the citizen and 7.9 MB back: 15.1 MB. | Fig. 3 says 6.59 MB (p. 36), close to one direction. The paper does not say what it counts, so this is an open question, not an error. Same traffic with MOTION of August 2021 and June 2023 (checked once, outside `run.py`). | run |

## PD-MPC, garbled-circuit variant (`PD-MPC/GC-EMP/privadome.cpp`)

| # | Where | What the code does | How |
|---|---|---|---|
| R9 | l. 95, 102–103 | `count = 100` drones; citizen coordinates parsed with `atoi`: whole degrees only (about 111 km). | read |
| R10 | l. 75–76 | `num = sum(x1+x2, y1+y2)` and `den_2 = sum(x2+x2, y2+y2)`: sums where Algorithm 3 needs products. For n = 1000 the circuit takes 371 MB; with the products, 702 MB, near the paper's 685 MB (p. 35). | run |
| R11 | l. 78–81 | `nearby`, `num`, `den_1`, `den_2` are revealed to ALICE (the citizen) for every drone; there is no conditional, so the version of Algorithm 3 measured in Figs. 7–8 is not published. | read |
| R12 | l. 63, 68, 70, 88 | π as 3.14 and radians-to-degrees as 57.324 (180/π = 57.296). | read |
| R21 | l. 40, 79–88 | One variable each for `numerator`, `denominator_1` and `denominator_2`, overwritten at every drone: the final loop uses the last drone's values for all. The angle is neither printed nor compared with θ. | run |

## PD-ROS (`PD-ROS/`)

| # | Where | What the code does | Why it matters | How |
|---|---|---|---|---|
| R13 | `0001-changes-in-ros2run-to-send-manifest-to-secure-world.patch` | `ros2 run` passes `…/enclaves/<package>/<executable>/permissions.xml` to a helper (`CA_PATH`) that sends it to the secure world. | The "manifest" is the SROS2 permissions file; no hash of the application binary is sent (see [`paper-errata.md`](paper-errata.md) E6). | read |
| R14 | `sros2_demo/demo_keystore/enclaves/image_tools/{cam2image,dummy,showimage}/permissions.xml` l. 13–40 | All three enclaves may publish and subscribe to `rt/*`, i.e. every topic. | The demo does not restrict the viewer to the sanitised topic, which is the property PD-ROS relies on (p. 38). The private CA keys are shipped too (`demo_keystore/private/`), as is usual for a demo. | read |
| R15 | `dev_ws/src/image_tools/src/dummy_node.cpp` l. 193–262 | The sanitiser front end copies blocks of 20 rows × 96 bytes to a Trusty application over TIPC and writes the result back into the frame before publishing. | The path matches the paper, the filter does not (R24). Raw frames pass through normal-world memory, as the non-TZPC design states (p. 48). | read |
| R22 | `showimage.cpp` l. 247; `cam2image.cpp` l. 77 | The published viewer subscribes to `image`, the raw camera topic; the sanitiser publishes on `dummy`. | As published, the viewer shows raw video. It may have been left in the baseline configuration of Fig. 6. | read |
| R23 | `Trusty/hwkey-agent/rng_srv.c` l. 41–44; whole folder | The secure world copies the manifest into its reply and keeps nothing. No code stores, time-stamps or signs an entry, attests ROS 2 or SROS, or answers a citizen. | The audit trail of p. 38 (goal G2, compliance proof) is not in the artifact. | read |
| R24 | `rng_srv.c` l. 49, 82–84 | The filter stores the sum of nine pixels in one byte and never divides by 9. It skips the border of every block. | A uniform grey of 100 becomes 132. Colours are garbled, shapes stay visible, and 15.6% of the pixels form a black grid. The paper says "a simple box blur filter" (p. 39). | run |
| R25 | `rng_srv.c` l. 34–35 | The block's height and width come from the caller and are not checked. | Normal-world code can make the secure world read and write past its buffer: the opposite of the isolation the design relies on. | run on a PC |
| R26 | `Trusty/0001-binary-file-attestation-implemneted.patch` l. 118–122 | The hash loop advances the file position twice per read. | Every other 512-byte block is skipped: two files that differ only there get the same digest. | run on a PC |
| R27 | same patch | Hashing starts disabled. The system call that enables it is defined but not added to the system-call table. | As published, no application is hashed at launch. | read |
| R28 | `dev_ws/src/image_tools/CMakeLists.txt` | The nodes are components in the shared library `libimagetools.so`; the launched executable only loads it. | Hashing the executable would miss the sanitiser's own code. | read |
| R29 | `dummy_node.cpp` l. 73–75, 202–212; `ros2run` patch | If the secure world cannot be reached, the sanitiser publishes the frame unchanged, and the launcher starts the application anyway. | Both fail open: goal G1, "Use only sanitized data" (p. 37), needs them to stop. | read |
| R30 | Fig. 6c (p. 39) | 250 frames in 16.643 s are 15 frames per second, not the stated 30. | The camera sets the pace, so +0.26% shows that the pipeline keeps up, not how much later each frame arrives. | computed |
| R31 | `optee/` | A second variant, for OP-TEE, which the paper does not mention. The digest only goes to a debug log. | It does not fill the gaps above. | read |

## What this means for the talk

- The artifact supports the order of magnitude of the cost figures, with an open question on the traffic (R20). It does not support functional correctness or the stated output privacy.
- R5 is the most important item for a question about trust in the regulatory authority; R23 for one about the operator.
- Slide 15 shows R5, R2 and R23. Answers for the questions: [`questions.md`](questions.md) Q11.
