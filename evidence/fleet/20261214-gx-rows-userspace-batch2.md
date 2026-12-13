# Fleet Trials: Zero-Reboot 2-Family Native aarch64 Userspace Checks (`fedora-aurora#794`, `alarm-aurora#695`, `nixos-aurora#514`, `nixos-aurora#512`)

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/fedora-aurora#794` (`1b83ad48bc5d`, `aurora-gnome-topbar: reserve live kernel capture_indicator rect`; `#issuecomment-7680401931`, `traces/display/20261214-gx-rows-fedora794/`)
  - `aurora-silicon/alarm-aurora#695` (`077e3c917b65`, `aurora-gnome-topbar: reserve live kernel capture_indicator rect`; `#issuecomment-7680402221`, `traces/display/20261214-gx-rows-alarm695/`)
  - `aurora-silicon/nixos-aurora#514` (`671ea5727eb1`, `aurora-gdm-monitors-sync`; `#issuecomment-7680435225`, `traces/display/20261214-gx-rows-nixos514v2/`)
  - `aurora-silicon/nixos-aurora#512` (`3645d8dab14f`, `proton: package matching Aurora FEX Wine pairs`; `#issuecomment-7680435678`, `traces/gpu/20261214-gx-rows-nixos512/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `fedora-aurora#794` (`1b83ad48bc5d`) | `J316s` (`T6000`), `J615` (`T8122`) | PASS | `node v24.22.3` 4/4 OK + `gjs 1.90.2` full ES-module suite PASS on `J316s`; 3/3 Python + `gjs 1.90.2` full ES-module suite PASS on `J615` |
| `alarm-aurora#695` (`077e3c917b65`) | `J316s` (`T6000`), `J615` (`T8122`) | PASS | `bash -n PKGBUILD` OK, byte-identical JS parity with `fedora-aurora#794`, `node` 4/4 OK on `J316s`, `gjs 1.90.2` full ES-module suite PASS on `J316s` + `J615` |
| `nixos-aurora#514` (`671ea5727eb1`) | `J316s` (`T6000`), `J615` (`T8122`) | PASS | Zero-reboot 2-family native aarch64 suite PASS on `J316s` + `J615` |
| `nixos-aurora#512` (`3645d8dab14f`) | `J316s` (`T6000`), `J615` (`T8122`) | PASS | Zero-reboot 2-family native aarch64 suite PASS: 14/14 OK (0.008 s) on `J316s`, 14/14 OK (0.007 s) on `J615` |
