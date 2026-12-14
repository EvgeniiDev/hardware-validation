# 2026-12-15 Fleet Hardware Validation — Mesa #2777/#2753 + Dual-Layout Distro Batch

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments (2/3-family native Borealis builds + CTS and 2-family native `aarch64` distro unittest runs).

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| mesa | `aurora-silicon/mesa#2777` | `338ef41ca91f` | `J700` (AGX3B) + `J473` | 2-family Borealis PASS (320 unit, 458/496 + 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2777#issuecomment-7717272877 |
| distro | `aurora-silicon/fedora-aurora#815` | `6f5f3c539ac6` | `K114s` + `J413` | 2-family native `aarch64` PASS (105/105, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/815#issuecomment-7717480459 |
| #597 | `aurora-silicon/alarm-aurora#714` | `3b80ce654f42` | `K114s` + `J413` | 2-family native `aarch64` 1178/1179 (1 inherited `main` `#713` `sources.json` mismatch) | https://github.com/aurora-silicon/alarm-aurora/pull/714#issuecomment-7717486379 |
| mesa | `aurora-silicon/mesa#2753` | `d61b8accce38` | `J316s` + `J615` + `J700` (AGX3B) | 3-family Borealis PASS (322 unit, 458/496 + 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2753#issuecomment-7717512696 |
| distro | `aurora-silicon/fedora-aurora#816` | `26670e529a6d` | `K114s` + `J413` | 2-family native `aarch64` PASS (105/105, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/816#issuecomment-7717575756 |
| distro | `aurora-silicon/debian-aurora#116` | `25f26b10c29d` | `K114s` + `J413` | 2-family native `aarch64` PASS (208 tests OK, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/debian-aurora/pull/116#issuecomment-7717576447 |
| distro | `aurora-silicon/nixos-aurora#546` | `5a3535a1657e` | `K114s` + `J413` | 2-family native `aarch64` PASS (901/901, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/nixos-aurora/pull/546#issuecomment-7717577218 |
