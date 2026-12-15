# 2026-12-15 Fleet Hardware Validation — b1214bg Kernel Batch + Libinput Distros + Mesa #2784

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments (2-family bare-metal kernel-only BLS `b1214bg` on `J316s`+`J473`, 2-family native Borealis build + CTS on `J316s`+`J615`, and 2-family native `aarch64` distro unittest runs on `K114s`+`J413`).

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| distro | `aurora-silicon/fedora-aurora#818` | `9dde6f6ac494` | `K114s` + `J413` | 2-family native `aarch64` PASS (`105` tests OK, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/818#issuecomment-7718630238 |
| distro | `aurora-silicon/debian-aurora#118` | `1a9aacbad0b4` | `K114s` + `J413` | 2-family native `aarch64` PASS (`211` tests OK, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/debian-aurora/pull/118#issuecomment-7718630818 |
| distro | `aurora-silicon/nixos-aurora#548` | `ada5e10bd8ad` | `K114s` + `J413` | 2-family native `aarch64` PASS (`902/902` PASS, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/nixos-aurora/pull/548#issuecomment-7718631352 |
| mesa | `aurora-silicon/mesa#2784` | `1a98c9e56d66` | `J316s` + `J615` | 2-family Borealis PASS (323 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2784#issuecomment-7718643514 |
| b1214bg | `aurora-silicon/linux#5930` | `b3c2ecbd805e` | `J316s` + `J473` | 2-family kernel-only BLS PASS (`7.3.0-gxb1214bg+`, `OOPS=0`, `DART=0`, saved default restored, `s2_unchanged=True`, `apple-clpc` balanced) | https://github.com/aurora-silicon/linux/pull/5930#issuecomment-7718772701 |
| b1214bg | `aurora-silicon/linux#6241` | `8b543d1beea1` | `J316s` + `J473` | 2-family kernel-only BLS PASS (`7.3.0-gxb1214bg+`, `OOPS=0`, `DART=0`, saved default restored, `s2_unchanged=True`) | https://github.com/aurora-silicon/linux/pull/6241#issuecomment-7718773303 |
