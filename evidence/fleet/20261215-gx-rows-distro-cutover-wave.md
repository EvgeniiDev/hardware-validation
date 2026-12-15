# 2026-12-15 Fleet Hardware Validation — Distro Post-Cutover & Userland Pin Wave

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments.

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| fedora-aurora | `aurora-silicon/fedora-aurora#831` | `392008a5b10d` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/fedora-aurora/pull/831#issuecomment-7725158098 |
| nixos-aurora | `aurora-silicon/nixos-aurora#560` | `08d88daf92fc` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`K114s` 913 OK + `J413` 918 OK, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/nixos-aurora/pull/560#issuecomment-7725158671 |
| nixos-aurora | `aurora-silicon/nixos-aurora#557` | `58c64be27875` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`K114s` 914 OK + `J413` 919 OK, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/nixos-aurora/pull/557#issuecomment-7725159108 |
| fedora-aurora | `aurora-silicon/fedora-aurora#832` | `8702daf51a8e` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/fedora-aurora/pull/832#issuecomment-7725263583 |
| alarm-aurora | `aurora-silicon/alarm-aurora#732` | `9408f4236fab` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`0` fail on both, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/alarm-aurora/pull/732#issuecomment-7725264116 |
| debian-aurora | `aurora-silicon/debian-aurora#132` | `e31c34d929ce` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`219` tests OK on both, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/debian-aurora/pull/132#issuecomment-7725264580 |
| debian-aurora | `aurora-silicon/debian-aurora#131` | `527400c80286` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`219` tests OK on both, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/debian-aurora/pull/131#issuecomment-7725265091 |
| nixos-aurora | `aurora-silicon/nixos-aurora#562` | `714e3e74b767` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`K114s` 913 OK + `J413` 918 OK, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/nixos-aurora/pull/562#issuecomment-7725265551 |
| nixos-aurora | `aurora-silicon/nixos-aurora#561` | `24b9ce6d4477` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`K114s` 913 OK + `J413` 918 OK, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/nixos-aurora/pull/561#issuecomment-7725265994 |
| fedora-aurora | `aurora-silicon/fedora-aurora#833` | `0b2d4ff773b7` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/fedora-aurora/pull/833#issuecomment-7725302724 |
