# Fleet Trials: `aurora-installer#469`, `#467` + `mesa#2655` (`4f9afc13ec0d`)

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/aurora-installer#469` (`996b06a832d5`; `#issuecomment-7685054147`, `traces/installer/20261214-gx-rows-installer469/`)
  - `aurora-silicon/aurora-installer#467` (`f4054d29f92d`; `#issuecomment-7685054556`, `traces/installer/20261214-gx-rows-installer467/`)
  - `aurora-silicon/mesa#2655` (`4f9afc13ec0d`, `so=eef5b92e3126c855`, baseline `aurora-wip@96233e92b4`; `#issuecomment-7685065201`, `traces/gpu/20261214-gx-rows-mesa2655-4f9afc13/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `aurora-installer#469` (`996b06a832d5`) | `K114s` (`T6050`), `J413` (`T8112`) | PASS | Zero-reboot native `aarch64` Python check (`3.14.10`/`3.15.2`): `35/35` `test_firmware_qualification.py` + `test_distribution_payload.py` OK (`0.219s`/`0.258s`), `J514c`/`J516c` verified in JSON, `Enforcing`, `0` failed units |
| `aurora-installer#467` (`f4054d29f92d`) | `K114s` (`T6050`), `J413` (`T8112`) | PASS | Zero-reboot native `aarch64` Python check: `35/35` OK (`0.217s`/`0.250s`), `aura` submodule `4dbe902be7f3` (`1.0.0b21`) + `constraints.json` schema 1 valid, `Enforcing`, `0` failed units |
| `mesa#2655` (`4f9afc13ec0d`) | `J700` (`G17P B1`), `J616s` (`G16S B1`) | PASS | Native Fedora 45 `aarch64` Borealis build (`clang 23.1.6`) + zero-reboot 2-family Vulkan CTS A/B: `458/496` Pass on both Macs (`0` fail, `0` regressions, `dmesg +0`, `Enforcing`, `0` failed units) |
