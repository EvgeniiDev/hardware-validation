# 2026-12-15 Fleet Hardware Validation — b1214be Kernel Batch + Mesa #2779/#2781 + Installer/ALARM Rows

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments (2-family bare-metal kernel-only BLS `b1214be` on `J700`+`J615`, 2-family native Borealis builds + CTS on `J316s`+`J473`, and 2-family native `aarch64` unittest runs on `K114s`+`J413`/`J473`).

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| mesa | `aurora-silicon/mesa#2779` | `f4968f37545b` | `J316s` + `J473` | 2-family Borealis PASS (320 unit, 458/496 CTS, 0 regressions, `dmesg delta=0`) | https://github.com/aurora-silicon/mesa/pull/2779#issuecomment-7717739292 |
| mesa | `aurora-silicon/mesa#2781` | `3b162db5c93b` | `J316s` + `J473` | 2-family Borealis PASS (323 unit, 458/496 CTS, 0 regressions, `dmesg delta=0`) | https://github.com/aurora-silicon/mesa/pull/2781#issuecomment-7717795295 |
| installer | `aurora-silicon/aurora-installer#524` | `7eb19e726880` | `K114s` + `J413` | 2-family native `aarch64` PASS (634 tests OK, `DMESG_DELTA=0`, `Enforcing`) | https://github.com/aurora-silicon/aurora-installer/pull/524#issuecomment-7717814472 |
| #605 | `aurora-silicon/alarm-aurora#692` | `e6f68066b6ec` | `K114s` + `J413` | 2-family native `aarch64` 1178/1179 (1 inherited `main` `#713` `sources.json` mismatch, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/alarm-aurora/pull/692#issuecomment-7717822030 |
| b1214be | `aurora-silicon/linux#6257` | `82952275b700` | `J700` + `J615` | 2-family kernel-only BLS PASS (`7.3.0-gxb1214be+`, `OOPS=0`, `DART=0`, saved default restored, `s2_unchanged=True`) | https://github.com/aurora-silicon/linux/pull/6257#issuecomment-7717848487 |
| b1214be | `aurora-silicon/linux#6258` | `36cf83c32620` | `J700` + `J615` | 2-family kernel-only BLS PASS (`7.3.0-gxb1214be+`, `OOPS=0`, `DART=0`, saved default restored, `s2_unchanged=True`) | https://github.com/aurora-silicon/linux/pull/6258#issuecomment-7717849152 |
| b1214be | `aurora-silicon/linux#6060` | `32287bd0c412` | `J700` + `J615` | 2-family kernel-only BLS PASS (`7.3.0-gxb1214be+`, `OOPS=0`, `DART=0`, saved default restored, `s2_unchanged=True`) | https://github.com/aurora-silicon/linux/pull/6060#issuecomment-7717849685 |
| b1214be | `aurora-silicon/linux#4574` | `aab2e1135767` | `J700` + `J615` | 2-family kernel-only BLS PASS (`7.3.0-gxb1214be+`, `OOPS=0`, `DART=0`, saved default restored, `s2_unchanged=True`) | https://github.com/aurora-silicon/linux/pull/4574#issuecomment-7717850303 |
| distro | `aurora-silicon/alarm-aurora#716` | `ad1b396a0393` | `K114s` + `J473` | 2-family native `aarch64` 1207/1208 (1 inherited `main` `#713` `sources.json` mismatch, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/alarm-aurora/pull/716#issuecomment-7717866476 |
