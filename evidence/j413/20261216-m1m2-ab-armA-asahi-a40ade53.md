# J413 (MacBook Air 13" M2, T8112): M1/M2 driver A/B, Arm A (drm/asahi) row

Arm A of the drm/asahi vs drm/aurora comparison (ORCH5 05:25/07:37). Arm B (drm/aurora, linux#6465) is on hold until the J274 live-bug fixes are rebuilt and re-reviewed (ORCH5 08:37 P1). This row is the baseline. It does not change a cell.

- **Date:** 2026-12-16 08:33-09:09 AEDT. Kernel-only one-shot on the saved install, default cmdline, panel dark, silent, FLEET5 dead-man. Every phase was witnessed by HANDSON-DRIVER (HD-AIRA-0831 stage, 0832 arm, 0834G guard, 0835 run, 0905 GLES supplement, 0906 restore, 0909 release).
- **Kernel:** `7.3.0-asahi-g14ab` from [cloud-build 49615480152](https://github.com/aurora-silicon/cloud-build/actions/runs/49615480152), source `a40ade534d37`, config `aurora_defconfig asahi.config`. GPU driver `drivers/gpu/drm/asahi/aurora.ko` (`eb0e7c38`), DRM name `aurora`. Image raw `3db3dff4`. The Arm B kit (`d209e5cf`, run 49630627354) has the same toolchain and byte-identical DTBs. Its config differs only in DRM_ASAHI vs DRM_AURORA, plus the dependent DRM_EXEC/GPUVM/SCHED built-in to module changes.
- **Userspace:** Mesa overlay `16e76679fe9c` (tar `48bc3d0f`). Shared kit `kits/test/20261216-m1m2-ab` (SHA256SUMS `6951e980`, suite `35ef871a`, gpubench-vk `b9e26b03`, stress `282a37f8`, gl `53f15fa5`). gpubench timestamps **on**, 3 runs each.
- **Trial boot:** `829f9c9a`. Saved `7.3.0+` before (`68aaae8c`) and after (`037400c5`), four saved paths and Stage 2 identical, `boot_success=1`, `next_entry` empty.

| CTS (Mesa 16e76679, drm/asahi) | Pass | Not supported | Fail |
|---|---|---|---|
| dEQP-VK.pipeline timestamp (8 cases) | 8 | 0 | 0 |
| Vulkan core case list | 458 | 38 | 0 |
| dEQP-VK.compute.pipeline.basic | 79 | 2 | 0 |
| dEQP-VK.synchronization.smoke | 10 | 2 | 0 |
| GLES case list, supplement on the same boot (1 CompatibilityWarning: rbo_multisample_4 lines_wide) | 127 | 0 | 0 |
| EGL (create/query/fence_sync) | not run: the shared deqp-egl is an X11 build, no surfaceless WSI | | |

No `VK_ERROR_DEVICE_LOST` or device-loss line in any output.

| gpubench (median of 3) | J413 drm/asahi | J274 drm/asahi (Thomas, timestamps off) |
|---|---|---|
| compute.light, depth 4 (us/submit) | 52.62 | 76.83 |
| render.light, depth 4 (us/submit) | 242.42 | 197.82 |
| render.pass_chain, depth 4 (us/submit) | 4878.05 | 4761.90 |
| render.mdi, depth 4 (us/submit) | 1069.52 | 843.88 |
| render.tiler (Mtris/s, higher is better) | 3.18 | 29.94 |

The J274 numbers are context only: different SoC (M1 vs M2), timestamps off vs on, and a different source. The J413 tiler figure is the 45 s stress total (143.47 Mtris / 45 s, the same as J316s Arm A at 143.66), so it is not on the same scale as the J274 value. Compare it only against Arm B from this kit.

- **Notes:**
  - The suite's GLES step failed to load `libEGL.so` because the loader links are in `glcts/lib`. The supplement reran the same pbuffer command with that directory on `LD_LIBRARY_PATH` (script `supp-gles.sh` `7b1ce29f`). The first supplement attempt failed closed before running anything because suite cleanup had removed the Mesa tar, so both inputs were re-uploaded and hash-checked.
  - The suite's `GPU_ERRORS=12` is a grep false positive: the journal hostname `aurora` matches every line, and the 12 hits are "default"/"recovery" boot lines. There were no GPU messages.
  - The two AVC denials were systemd-hostnamed (unlink default-hostname) and power-profiles-daemon (read passwd). Neither is GPU-related.
  - The runner's 20-min fallback reboot timer was stopped under HD-AIRA-0834G so the suite could finish. The dead-man stayed armed and was extended every 300 s.
- **Evidence:** store `traces/gpu/20261216-j413-m1m2-ab/armA-a40ade53/` (stage/arm/run/restore logs, pulled suite output, `supp-gles/`, `armA-grade.txt`).
