# Fleet Trials: `aurora-installer#464` + `alarm-aurora#696`

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/aurora-installer#464` (`f5c6fb4accc4`; `#issuecomment-7682870623`, `traces/installer/20261214-gx-rows-installer464/`)
  - `aurora-silicon/alarm-aurora#696` (`82de5399965c`; `#issuecomment-7682880052`, `traces/display/20261214-gx-rows-alarm696/`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `aurora-installer#464` (`f5c6fb4accc4`) | `J615` (`T8122`), `J700` (`T8140`) | PASS | Zero-reboot native aarch64 check: `9/9` OK (`0.003s`/`0.004s`) under both default and 140-byte (>108-byte `AF_UNIX` `sun_path` limit) `TMPDIR`, `0` failed units, `Enforcing` |
| `alarm-aurora#696` (`82de5399965c`) | `J473` (`T8112`), `J700` (`T8140`) | PASS | Zero-reboot native aarch64 check: `bash -n PKGBUILD`, `glib-compile-schemas --strict` OK, `gjs 1.90.2 -m` ES-module suite PASS (`modes=split,right default=split`), `0` failed units, `Enforcing` |
