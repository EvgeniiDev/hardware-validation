# 2026-12-15 Fleet Hardware Validation — Distro Unittests + Mesa #2793

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments (2-family native `aarch64` unittest suites on `K114s`+`J473` and 2-family native `aarch64` Borealis build + unit + CTS on `J316s`+`J615`).

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| fedora-aurora | `aurora-silicon/fedora-aurora#820` | `d19e24e36d40` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/820#issuecomment-7722311485 |
| debian-aurora | `aurora-silicon/debian-aurora#120` | `3e1b0e61429b` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`211` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/debian-aurora/pull/120#issuecomment-7722314644 |
| nixos-aurora | `aurora-silicon/nixos-aurora#551` | `4e3ee20988ab` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`913` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/nixos-aurora/pull/551#issuecomment-7722318091 |
| alarm-aurora | `aurora-silicon/alarm-aurora#722` | `4ea60283d8ed` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`0` fail on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/alarm-aurora/pull/722#issuecomment-7722322933 |
| fedora-aurora | `aurora-silicon/fedora-aurora#821` | `aaf55394fd60` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/821#issuecomment-7722328611 |
| mesa | `aurora-silicon/mesa#2793` | `6587e6efdd64` | `J316s` + `J615` | 2-family Borealis PASS (323 unit PASS, `458/496` CTS PASS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2793#issuecomment-7722381768 |
| fedora-aurora | `aurora-silicon/fedora-aurora#822` | `3237931510e2` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/822#issuecomment-7722432092 |
| nixos-aurora | `aurora-silicon/nixos-aurora#552` | `5a71936ed5c9` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`917` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/nixos-aurora/pull/552#issuecomment-7722439446 |
