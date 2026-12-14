# Fleet Trials: `aura#752` + `fex#95` + `aurora-gnome-topbar` Cutout-Less Scaling Trio

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/aura#752` (`72f3d15727c3`, `1.0.0b20-96-g72f3d157`; `#issuecomment-7683634747`, `traces/boot/20261214-gx-rows-aura752/`)
  - `aurora-silicon/fex#95` (`426eae4b8538`; `#issuecomment-7683849754`, `traces/perf/20261214-gx-rows-fex95/`)
  - `aurora-silicon/fedora-aurora#798` (`ecb49b23a46b`; `#issuecomment-7683997160`, `traces/display/20261214-gx-rows-fedora798/`)
  - `aurora-silicon/alarm-aurora#697` (`fd38eb34c74f`; `#issuecomment-7683997597`, `traces/display/20261214-gx-rows-alarm697/`)
  - `aurora-silicon/nixos-aurora#517` (`4965f8b117e2`; `#issuecomment-7683998014`, `traces/display/20261214-gx-rows-nixos517/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `aura#752` (`72f3d15727c3`) | `J473` (`T8112`), `J615` (`T8122`) | PASS | Guarded Stage 2 `aura-try` regression: `J473` (`c1cddf10 -> e8e8d56f`) + `J615` (`c0f17341 -> 04dd4001`), `8/8` CPUs, `43` feats, `dcp_bound=2/2`, `handoff_errors=0`, `wifi_ping=ok` on `J615`, `oops=0`, `failed=0`, byte-identical restore |
| `fex#95` (`426eae4b8538`) | `J700` (`T8140`), `J473` (`T8112`) | PASS | Zero-reboot native `aarch64` Clang 23.1.6 build + `LookupBlockNoFP.cpp.o` audit (`395` insns, `0` FP/SIMD/SVE regs, `0` `FPCR`/`FPSR`, `0` external `bl`/`blr`); `59/59` assertions PASS (`CodeBufferAlignment` `8/8`, `HardwareTSO` `50/50`, `FEXCore_Tests_LookupCache` `1/1`) on both Macs, `dmesg_delta=0`, `Enforcing`, `0` failed units |
| `fedora-aurora#798` / `alarm-aurora#697` / `nixos-aurora#517` | `J615` (`T8122`), `J473` (`T8112`) | PASS | 3-way SHA-256 identical (`extension.js` `3d784ed067ea2364`, `geometry.js` `75d68e9da982b277`); zero-reboot native `aarch64` check: `3/3` `test_aurora_topbar` OK (`0.496s`/`0.583s`), live DRM preferred widths (`eDP-1=2880px`, `HDMI-A-1=1920px`), `PKGBUILD` + `gschema` OK, `gjs 1.90.2` ES-module fractional scaling 100%–200% + cutout/fallback suite PASS, `Enforcing`, `0` failed units |
