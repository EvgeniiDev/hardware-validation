# Fleet Trials: `aurora-installer#472` (`bb339d764551`), `#475`, and `aurora-silicon.github.io#105`

- **Date**: 2026-12-14
- **PRs covered**:
  - `aurora-silicon/aurora-installer#472` (`bb339d764551`; `#issuecomment-7685716135`)
  - `aurora-silicon/aurora-installer#475` (`afac848b3899`; `#issuecomment-7685733098`)
  - `aurora-silicon/aurora-silicon.github.io#105` (`fc520505e837`; `#issuecomment-7685780037`)

## Hardware Results

| PR | Machines Tested | Result | Key Observations |
|---|---|---|---|
| `aurora-installer#472` (`bb339d764551`) | `J615` (`T8122`), `J473` (`T8112`), `K114s` (`T6050`) | PASS | Zero-reboot 3-family native `aarch64` check on updated head: 66/66 portable + conformance tests OK on all 3 Macs, `dmesg +0` |
| `aurora-installer#475` (`afac848b3899`) | `J615` (`T8122`), `J473` (`T8112`), `K114s` (`T6050`) | PASS | Zero-reboot 3-family live command + link verification: `aurora-wifi-firmware.service` enabled, 27.2 radio firmware verified |
| `aurora-silicon.github.io#105` (`fc520505e837`) | `J615` (`T8122`), `J473` (`T8112`) | PASS | Zero-reboot 2-family native `aarch64` verification: 65 boards, `factory-data=0` |
