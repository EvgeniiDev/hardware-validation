# J316s (M1 Pro) Post-Deep Camera Fix Verification: linux#6362 (isp_dart0 DAPF)

- **Date:** 2026-12-15
- **Board:** J316s (M1 Pro MacBook Pro 16, 27.2, `apple,j316s`)
- **PR:** https://github.com/aurora-silicon/linux/pull/6362 (`18354a9ab66acef854ba50d81201b6fe3ab9fb99`, `arm64: dts: apple: t600x: name the ISP CPU DART's address filter`)
- **Controlled A/B delta:** Exact `07adaadd88ab` `7.3.0+` kernel (`8797f7419806`) + unchanged Stage 2 `aura.bin` (`dev-8785b07e4bf4`, `03e90f8dae61`) and U-Boot (`34df061ce229c79a`), with ONLY `arch/arm64/boot/dts/apple/t600x-die0.dtsi` `isp_dart0` (`iommu@3860e8000`) adding `<0x3 0x860ec000 0x0 0x4000>` and `reg-names = "dart", "dapf"` in `t6000-j316s.dtb` (`023dc047b61a` -> `feb1cc37af61`, Stage 2 `0096324e9263` -> `02360b66201e`).
- **Witnessed boot chain:** `250884f8-ed0c-4b2b-b491-2c649467000d` (saved `07adaadd`, `0096324e`) -> `1639ba09-03c6-4b21-aa06-0f98d041c7d8` (one-shot `m1n1/camdapf-trial.bin` `02360b66`, 2-line `aura-try` `spent`, live `iommu@3860e8000` `reg-names=dart,dapf`, `reg` len 32) -> `c8d32d4b-bb3b-4446-bd23-d04f43c0fa66` (plain-reboot return to saved `0096324e`, `TRIAL=none`, `ISP_DART0_REG_NAMES=absent`, `boot_success=1`, `next_entry` empty, `Enforcing`, `failed=0`, `aura-try` & candidate removed).
- **Prior baseline failure (same kernel `07adaadd` without `"dapf"`):** [20261215-camera-07adaadd-vs-488bd033.md](20261215-camera-07adaadd-vs-488bd033.md) (`CAMERA_BYTES=0`, `VIDIOC_STREAMON -1 ENODEV`, `3860e8000.iommu` `code:0x800` at `0x10000cc0000` after `deep`).

## 3-Resume Camera Gate Results (`1639ba09`, `02360b66`)

| Phase | Suspend sequence (`rtc1`) | `v4l2-ctl` frames & bytes | ISP calibration & tuning | Kernel errors / DART faults | Gate result |
| --- | --- | --- | --- | --- | --- |
| `before` (cold) | `boot` (`success=0`, `fail=0`) | `20/20`, `62,208,000` B | `module_grid=15x15 (8-bit)`, `stream_shading=1`, `stream_upload=1` (`apple/isp_1921_01XX.dat`) | 0 | **PASS** |
| `wake1` (`s2idle #1`) | `boot,s2idle` (`success=1`, `fail=0`) | `20/20`, `62,208,000` B | `stream_shading=1`, `stream_upload=1` | 0 | **PASS** |
| `wake2` (`s2idle #2`) | `boot,s2idle,s2idle` (`success=2`, `fail=0`) | `20/20`, `62,208,000` B | `stream_shading=1`, `stream_upload=1` | 0 | **PASS** |
| `after` (`deep #1`) | `boot,s2idle,s2idle,deep` (`success=3`, `fail=0`) | `20/20`, `62,208,000` B | `stream_shading=1`, `stream_upload=1` | **0** | **PASS** |

Validated by `camera_gate.py j316s` (PASS) with independent `HANDSON-DRIVER` before, at-spent (`m1pro-retry-spent-210019.log`, `r2-frames-2059.log`), and saved-return readbacks.
