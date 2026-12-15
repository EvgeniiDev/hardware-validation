# Fleet Hardware Evidence — 2026-12-15 (EAC-SHIP P0 & Mesa #2805)

Exact-head 2-family native hardware verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (17:36–17:38 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/mesa#2805` | `1ea60ba72a7e` | `J316s` + `J615` | 2-family Borealis zero-reboot PASS (`J316s` 323 PASS + `J615` 458/496, 0 reg) | https://github.com/aurora-silicon/mesa/pull/2805#issuecomment-7726103224 |
| `aurora-silicon/aurora-platform#72` | `cc8ca0a89411` | `J615` + `J700` | P0 EAC-SHIP 2-family native `aarch64` unittest PASS (`J615` 432 tests OK in 38.629s + `J700` 432 tests OK in 44.577s, `DMESG_DELTA=0/38`) | https://github.com/aurora-silicon/aurora-platform/pull/72#issuecomment-7726113468 |
| `aurora-silicon/aurora-platform#73` | `4d7812a5e2f9` | `J615` + `J700` | P0 EAC-SHIP 2-family native `aarch64` unittest PASS (`J615` 434 tests OK in 39.114s + `J700` 434 tests OK in 45.357s, `DMESG_DELTA=0/38`) | https://github.com/aurora-silicon/aurora-platform/pull/73#issuecomment-7726113996 |
| `aurora-silicon/aurora-platform#74` | `1f8deff999cb` | `J615` + `J700` | P0 EAC-SHIP 2-family native `aarch64` unittest PASS (`J615` 439 tests OK in 40.920s + `J700` 439 tests OK in 47.367s, `DMESG_DELTA=0/38`) | https://github.com/aurora-silicon/aurora-platform/pull/74#issuecomment-7726114615 |
| `aurora-silicon/alarm-aurora#706` | `bfa2ad43a1b5` | `J615` + `K114s` | P0 EAC-SHIP 2-family native `aarch64` unittest PASS (`J615` 1215 tests OK in 67.358s + `K114s` 1215 tests OK in 55.706s, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/alarm-aurora/pull/706#issuecomment-7726146519 |
