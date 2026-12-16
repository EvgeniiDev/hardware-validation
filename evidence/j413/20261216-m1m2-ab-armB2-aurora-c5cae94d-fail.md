# J413 (MacBook Air 13" M2, T8112): M1/M2 driver A/B, Arm B v2 (drm/aurora, linux#6465 c5cae94d) FAIL

Second-family hardware row for [linux#6465](https://github.com/aurora-silicon/linux/pull/6465) at its exact head `c5cae94d`, with the cutover config. Arm A (drm/asahi) on the same J413, suite and Mesa passed: [Arm A row](20261216-m1m2-ab-armA-asahi-a40ade53.md). This row does not change a cell, because the shipped GPU driver is still drm/asahi.

- **Date:** 2026-12-16 11:17-11:55 AEDT. Kernel-only one-shot on the saved install, default cmdline, dark and silent, FLEET5 dead-man. HANDSON-DRIVER witnessed every phase (HD-AIRB2-1116 stage, 1122 arm, 1123G guard, 1126 run, 1146 restore, 1155 release).
- **Kernel:** `7.3.0-aurora-g14ab2` from [cloud-build 49658376034](https://github.com/aurora-silicon/cloud-build/actions/runs/49658376034), source `8c0ee841` (= `c5cae94d` + `cutover_aurora.config`). drm_aurora.ko `200fd354` bound as `aurora-agx 3.3.0`, Tier 3 firmware 27.2 booted. Userspace and kit are the same as Arm A (Mesa `16e76679fe9c`, kit `6951e980`, gpubench timestamps on).
- **Trial boot:** `977e10ae`. Saved `7.3.0+` before (`614db11b`) and after (`33c86950`), four saved paths and Stage 2 identical.

**Result: FAIL.** The GPU firmware crashed at 356.76 s uptime, about 18 s into the suite:

- gpubench-vk run 1: `submit.empty` passed at depths 1, 4, 16 and 64, and `compute.light` passed at depth 1. At depth 4 it reported "GPU wait timed out", with timestamps on.
- Kernel log: `RTKit: co-processor has crashed`, exception taken from EL1h, ESR `0x96000035` (EC 0x25 data abort, DFSC 0x35 unsupported exclusive/atomic access), FAR `0xffffffa000286bf8`. drm_aurora then logged `GPU work of a client failed (EIO, asid 0, 4 commands in flight)`, `fail-stop (EIO); GPU unusable until reboot` and `device wedged`.
- After the crash every Vulkan CTS group reports `DeviceLost`: the timestamp, core, compute and sync groups.
- The machine stayed up on the same boot and was restored normally.

**Lead (not yet hardware-proven):** the FAR is about 0x6bf8 into the Tier 3 power controller object. drm/aurora maps that object uncached for the firmware (`PTE_FW_SHARED_RW`); drm/asahi maps it firmware-cached. A firmware atomic on an uncached view gives exactly DFSC 0x35. Candidate fix `7526a9e6` (test/mac-j413/b2-ctrlcached-20261216) maps it `PTE_FW_CACHED_RW`; a cloud kit is building for a re-row.

- **Evidence:** store `traces/gpu/20261216-j413-m1m2-ab/armB2-8c0ee841/` (stage/arm/run/restore logs, `trial-klog-full.txt`, pulled suite output).
