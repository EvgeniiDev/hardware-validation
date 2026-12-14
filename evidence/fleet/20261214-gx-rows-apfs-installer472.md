# Fleet Trials: `apfs#109`, `apfs#110` + `aurora-installer#472`

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/apfs#109` (`2cabcfa256bd`; `#issuecomment-7685410549`)
  - `aurora-silicon/apfs#110` (`41a4ceb6fea7`; `#issuecomment-7685445528`)
  - `aurora-silicon/aurora-installer#472` (`d5995aee53dc`; `#issuecomment-7685451840`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `apfs#109` (`2cabcfa256bd`) | `J615` (`T8122`), `J473` (`T8112`), `K114s` (`T6050`) | PASS | Zero-reboot 3-family native `aarch64` check: `J615` 138/138 full suite + `J473` 5/5 `source::tests` + `K114s` 5/5 `source::tests`, `curl 8.21.0` hardened flags OK, `dmesg +0` |
| `apfs#110` (`41a4ceb6fea7`) | `J615` (`T8122`), `J473` (`T8112`), `K114s` (`T6050`) | PASS | Zero-reboot 3-family native `aarch64` check: `J615` 135/135 full suite + `J473` 12/12 `sysfw::tests` + `K114s` 12/12 `sysfw::tests`, `dmesg +0` |
| `aurora-installer#472` (`d5995aee53dc`) | `J615` (`T8122`), `J473` (`T8112`), `K114s` (`T6050`) | PASS | Zero-reboot 3-family native `aarch64` check: 66/66 portable + conformance tests OK on all 3 Macs, `dmesg +0` |
