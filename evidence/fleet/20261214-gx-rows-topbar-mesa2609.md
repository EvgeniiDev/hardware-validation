# Fleet Trials: `fedora-aurora#796` + `nixos-aurora#516` + `mesa#2609`

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/fedora-aurora#796` (`8fc672b18796`; `#issuecomment-7683253968`, `traces/display/20261214-gx-rows-fedora796/`)
  - `aurora-silicon/nixos-aurora#516` (`16e52dd126d2`; `#issuecomment-7683254329`, `traces/display/20261214-gx-rows-nixos516/`)
  - `aurora-silicon/mesa#2609` (`be8df6d2b95c`, `cloud-build 49175887882`, base `feat/aurora-buffer-mappings@88c98398e94f`; `#issuecomment-7683484474`, `traces/gpu/20261214-gx-rows-mesa2609/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `fedora-aurora#796` (`8fc672b18796`) | `J615` (`T8122`), `J700` (`T8140`) | PASS | Zero-reboot native aarch64 check: `3/3` `test_aurora_topbar` OK (`0.475s`/`0.502s`), `glib-compile-schemas --strict` OK, `gjs 1.90.2 -m` ES-module suite PASS (`modes=split,right`, `default=split`), 5/5 files byte-identical with `nixos-aurora#516`, `0` failed units, `Enforcing` |
| `nixos-aurora#516` (`16e52dd126d2`) | `J615` (`T8122`), `J700` (`T8140`) | PASS | Zero-reboot native aarch64 check: `glib-compile-schemas --strict` OK, `gjs 1.90.2 -m` ES-module suite PASS (`modes=split,right`, `default=split`), 5/5 files byte-identical with `fedora-aurora#796`, `0` failed units, `Enforcing` |
| `mesa#2609` (`be8df6d2b95c`) | `J615` (`G15G C0`), `J700` (`G17P B1`) | PASS | Zero-reboot 2-family Borealis Vulkan CTS row: `378/496` Pass (`0` Fail, `0` Warn, `118` NotSupported — 100% of supported cases PASS on both Macs; verified `driverInfo` `git-96233e92b4` vs `git-be8df6d2b9`) |
