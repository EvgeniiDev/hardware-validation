# Fleet Hardware Evidence — 2026-12-15 (Distros & patchdrop#6)

Exact-head 2-family native hardware verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (18:05–18:06 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/fedora-aurora#834` | `687813128792` | `K114s` + `J615` | 2-family native `aarch64` unittest PASS (`K114s` 105 tests OK in 4.652s + `J615` 105 tests OK in 5.176s, `DMESG_DELTA=5/190`) | https://github.com/aurora-silicon/fedora-aurora/pull/834#issuecomment-7726714922 |
| `aurora-silicon/alarm-aurora#734` | `88622a110533` | `K114s` + `J615` | 2-family native `aarch64` unittest PASS (`K114s` 1214 tests OK in 61.364s + `J615` 1214 tests OK in 75.432s, `DMESG_DELTA=5/190`) | https://github.com/aurora-silicon/alarm-aurora/pull/734#issuecomment-7726715524 |
| `aurora-silicon/alarm-aurora#719` | `596e587af529` | `K114s` + `J615` | 2-family native `aarch64` unittest PASS (`K114s` 1219 tests OK in 62.830s + `J615` 1219 tests OK in 75.621s, `DMESG_DELTA=5/190`) | https://github.com/aurora-silicon/alarm-aurora/pull/719#issuecomment-7726716082 |
| `aurora-silicon/debian-aurora#135` | `e994449c442d` | `K114s` + `J615` | 2-family native `aarch64` unittest PASS (`K114s` 219 tests OK in 7.555s + `J615` 219 tests OK in 9.943s, `DMESG_DELTA=5/190`) | https://github.com/aurora-silicon/debian-aurora/pull/135#issuecomment-7726716699 |
| `aurora-silicon/debian-aurora#136` | `a67fee7a51ee` | `K114s` + `J615` | 2-family native `aarch64` unittest PASS (`K114s` 219 tests OK in 7.623s + `J615` 219 tests OK in 9.759s, `DMESG_DELTA=5/190`) | https://github.com/aurora-silicon/debian-aurora/pull/136#issuecomment-7726717325 |
| `aurora-silicon/patchdrop#6` | `77228a5d042b` | `J316s` + `J700` | 2-family native `aarch64` `cargo test` PASS (`J316s` 33/33 + `J700` 33/33, `DMESG_DELTA=32/20`) | https://github.com/aurora-silicon/patchdrop/pull/6#issuecomment-7726732416 |
