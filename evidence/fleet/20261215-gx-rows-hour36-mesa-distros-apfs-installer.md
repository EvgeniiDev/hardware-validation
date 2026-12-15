# 2026-12-15 Fleet Hardware Validation — Hour 36 Mesa, Distro, Installer & APFS Batch

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments (2-family native `aarch64` Borealis builds + unit suites + Vulkan CTS A/B runs and 2-family native `aarch64` distro/installer/apfs unittest runs).

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| mesa | `aurora-silicon/mesa#2779` | `0726dbf26777` | `J316s` + `J615` | 2-family Borealis PASS (323 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2779#issuecomment-7718236722 |
| mesa | `aurora-silicon/mesa#2781` | `f35809e3fed0` | `J316s` + `J615` | 2-family Borealis PASS (323 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2781#issuecomment-7718287282 |
| mesa | `aurora-silicon/mesa#2782` | `577e0e89800f` | `J700` (AGX3B) + `J473` | 2-family Borealis PASS (323 unit, 458/496 + 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2782#issuecomment-7718296892 |
| mesa | `aurora-silicon/mesa#2753` | `7eda38a923ed` | `J316s` + `J615` | 2-family Borealis PASS (323 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2753#issuecomment-7718350247 |
| distro | `aurora-silicon/fedora-aurora#817` | `20db6526bfe4` | `K114s` + `J413` | 2-family native `aarch64` PASS (`105` tests OK, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/817#issuecomment-7718387309 |
| distro | `aurora-silicon/debian-aurora#117` | `5117e3fe9bb3` | `K114s` + `J413` | 2-family native `aarch64` PASS (`208` tests OK, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/debian-aurora/pull/117#issuecomment-7718387857 |
| distro | `aurora-silicon/nixos-aurora#547` | `29cc36efe802` | `K114s` + `J413` | 2-family native `aarch64` PASS (`901/901` PASS, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/nixos-aurora/pull/547#issuecomment-7718388518 |
| installer | `aurora-silicon/aurora-installer#483` | `1f2b88e4bdd8` | `K114s` + `J413` | 2-family native `aarch64` PASS (`614` tests OK, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/aurora-installer/pull/483#issuecomment-7718389111 |
| installer | `aurora-silicon/aurora-installer#256` | `a4f7f9f9fdda` | `K114s` + `J413` | 2-family native `aarch64` PASS (`575` tests OK, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/aurora-installer/pull/256#issuecomment-7718389729 |
| mesa | `aurora-silicon/mesa#2727` | `ed0c69893375` | `J316s` + `J615` | 2-family Borealis PASS (323 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2727#issuecomment-7718406074 |
| mesa | `aurora-silicon/mesa#2776` | `eaaad420b4a4` | `J700` (AGX3B) + `J473` | 2-family Borealis PASS (323 unit, 458/496 + 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2776#issuecomment-7718435210 |
| apfs | `aurora-silicon/apfs#144` | `33f756eb28e2` | `K114s` + `J413` | 2-family native `aarch64` PASS (`test-relocate-install.sh` rc=0, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/apfs/pull/144#issuecomment-7718452610 |
| mesa | `aurora-silicon/mesa#2783` | `e6e18568cd89` | `J316s` + `J615` | 2-family Borealis PASS (323 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2783#issuecomment-7718463931 |
| distro | `aurora-silicon/alarm-aurora#718` | `9c01410e1031` | `K114s` + `J413` | 2-family native `aarch64` PASS (`test_mesa_driver_option` 3/3, 1180/1182, 2 unrelated base/main fails) | https://github.com/aurora-silicon/alarm-aurora/pull/718#issuecomment-7718467255 |
