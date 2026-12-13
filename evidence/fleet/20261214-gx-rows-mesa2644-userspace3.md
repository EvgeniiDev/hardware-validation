# Fleet Trials: `mesa#2644` Borealis CTS A/B + `nixos-aurora#482` + `aurora-installer#459`

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/mesa#2644` (`659877f01e9d` vs `aurora-wip@17e007ae`, `cloud-build` `49159739234`; `#issuecomment-7680993570`, `traces/gpu/20261214-gx-rows-mesa2644/`)
  - `aurora-silicon/nixos-aurora#482` (`80767c095cd6`; `#issuecomment-7680920024`, `traces/camera/20261214-gx-rows-nixos482/`)
  - `aurora-silicon/aurora-installer#459` (`c819aa03cd85`; `#issuecomment-7681135795`, `traces/installer/20261214-gx-rows-installer459/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `mesa#2644` (`659877f01e9d`) | `J616s` (`G16S B1`), `J700` (`G17P B1`) | PASS | Borealis Vulkan CTS `290/296` pass (`0` fail, `6` NotSupported, `0` regressions, `0` new dmesg) on both default (`vendorID=0x10005`) and live `RDR2.exe` override (`vendorID=0x106b`) |
| `nixos-aurora#482` (`80767c095cd6`) | `J616s` (`T6040`), `J700` (`T8140`) | PASS | Zero-reboot native aarch64 check: tarball SHA-256 + SRI match, `99-aurora-camera-denoise.conf` (462 B), `track-sources.py` + Nix wiring, live `video0=apple-isp` + `wireplumber=active` |
| `aurora-installer#459` (`c819aa03cd85`) | `J316s` (`T6000`), `J616s` (`T6040`) | PASS | Zero-reboot native aarch64 check: `bash -n` OK on both `build-app.sh` scripts + isolated `umask 077` 6/6 mode assertions PASS |
