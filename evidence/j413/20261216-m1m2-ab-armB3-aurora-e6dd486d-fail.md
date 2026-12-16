# J413 (MacBook Air 13" M2, T8112): M1/M2 driver A/B, Arm B v3 (drm/aurora, linux#6465 e6dd486d) FAIL

Second-family hardware row for [linux#6465](https://github.com/aurora-silicon/linux/pull/6465) at its exact head `e6dd486d`, with the cutover config. It follows the [Arm B v2 FAIL](20261216-m1m2-ab-armB2-aurora-c5cae94d-fail.md). The comparison arm is [Arm A](20261216-m1m2-ab-armA-asahi-a40ade53.md) (drm/asahi), which passed on the same J413 with the same suite and Mesa. This row does not change a cell, because the shipped GPU driver is still drm/asahi.

- **Date:** 2026-12-16 14:16–14:51 AEDT. Kernel-only one-shot on the saved install, default cmdline, dark and silent, FLEET5 dead-man renewed by 20 min while the GPU stayed healthy. HANDSON-DRIVER witnessed every phase: HD-AIRB3-1416 stage, 1417 arm, 1426G guard, 1429 run, 1447 restore, 1451 release.
- **Kernel:** `7.3.0-aurora-g14ab3` from [cloud-build 49688921817](https://github.com/aurora-silicon/cloud-build/actions/runs/49688921817), source `ab0d8607` (= `e6dd486d` + `cutover_aurora.config`). Image `0e2f9103`. drm_aurora.ko `4beaa012` bound as `aurora-agx 3.3.0`, Tier 3 firmware 27.2. Userspace and kit are the same as Arm A: Mesa `16e76679fe9c`, kit `6951e980`, gpubench timestamps on.
- **Boots:** trial `bbc3c4e2`. Saved `7.3.0+` before (`337b06b4`) and after (`a1475fc1`), with the four saved paths and Stage 2 identical.

**Result: FAIL.** The v2 firmware crash (DFSC 0x35) is gone, but the GPU hits a firmware timeout during glmark2:

- **Passed before the fault:**
  - gpubench-vk ×3: 44 records each, 0 invalid, 0 device-lost.
  - gpubench-stress ×3: `render.tiler` 1022 iterations, 0 errors.
  - gpubench-gl ×3.
- **The fault:** in glmark2 round 1, on the first `[buffer]` scene (`columns=200 … update-method=map`), at 14:40:20.97 (uptime about 14 min):
  - `Tier 3 fw event: Timeout { slot: -1 } phase=1 rec=0 fender=Some(8) fault_info=Some(0x2ffb21c85ff205a1) fault_addr=None`
  - then `Tier 3 recovery phase 3 timeout (phase=2); marking unhealthy`.
- **After the fault:** every submit fails with `ENODEV` (`DRM_IOCTL_ASAHI_SUBMIT … failed: No such device`). The workload was stopped as ordered, so there are 0 CTS files. The machine stayed up and restored normally.
- **Notes:**
  - Arm A runs the same glmark2 scene at 722 FPS.
  - Before the fault, the v3 glmark2 scenes ran flat at about 6500–6600 FPS (0.152 ms) across the build, texture, shading and bump scenes, against 1959–4294 FPS on Arm A. That needs an explanation.
  - The gpubench medians that completed are mostly lower (faster) than Arm A: 38 faster, 1 tie, 14 slower out of 53 cases. Validity and pacing of those numbers are not yet checked.
- **Evidence:** store `traces/gpu/20261216-j413-m1m2-ab/armB3-ab0d8607/`: stage/arm/run/restore/release logs, `trial-klog-full.txt`, `guard-stop.log`, `renew.log`, `pulled-out/out`, and `armB3-grade.md`.
