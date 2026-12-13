# Fleet Trials: `mesa#2643` Borealis CTS A/B + `aura#771` + `aurora-platform#71` + `nixos-aurora#515`

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/mesa#2643` (`305956d525e9` vs `aurora-wip@e9a78b83`, `cloud-build` `49167773231`; `#issuecomment-7682313625`, `traces/gpu/20261214-gx-rows-mesa2643/`)
  - `aurora-silicon/aura#771` (`411fb94c97f5`, `unified-windows` base; `#issuecomment-7682416255`, `traces/boot/20261214-gx-rows-aura771/`)
  - `aurora-silicon/aurora-platform#71` (`122e934b94c8`; `#issuecomment-7682463309`, `traces/boot/20261214-gx-rows-platform71/`)
  - `aurora-silicon/nixos-aurora#515` (`b50b1611828a`; `#issuecomment-7682489502`, `traces/display/20261214-gx-rows-nixos515/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `mesa#2643` (`305956d525e9`) | `J616s` (`G16S B1`), `J700` (`G17P B1` `AGX3B`) | PASS | Borealis Vulkan CTS A/B `458/496` pass (`0` fail, `38` NotSupported, `0` regressions, `0` new dmesg) on both Macs with verified `driverInfo` (`git-e9a78b83ea` vs `git-305956d525`) |
| `aura#771` (`411fb94c97f5`) | `J616s` (`T6040`), `J473` (`T8112`), `J700` (`T8140`) | PARTIAL | Guarded Stage 2 `aura-try`: `J616s` PASS (`s2=1.0.0b19-263-g411fb94c`, `43` feats, `fail=0`, `oops=0`); `J473` + `J700` fell back on pre-`main` `unified-windows` base; all 3 byte-identically restored (`T8142` Windows HV path separate) |
| `aurora-platform#71` (`122e934b94c8`) | `J615` (`T8122`), `J700` (`T8140`) | PASS | Zero-reboot native aarch64 check: `3/3` `test_sources.py` OK (`0.130s`/`0.176s`), `systemd-analyze verify` clean, `MODPROBE_PATH=/usr/bin/modprobe`, `0` failed units, `Enforcing` |
| `nixos-aurora#515` (`b50b1611828a`) | `J615` (`T8122`), `J700` (`T8140`) | PASS | Zero-reboot native aarch64 `gjs 1.90.2` ES-module check (`parseCaptureIndicator`, `readCaptureIndicator`, `computeIndicatorKeepout`, extension wiring), `0` failed units, `Enforcing` |
