# 2026-12-15 Fleet Hardware Validation — Mesa #2761/#2804, Fedora #829/#830, NixOS #558/#559, Speakerguardd #406 & Installer #256/#505

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments.

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| mesa | `aurora-silicon/mesa#2761` | `31e82ee8199a` | `J316s` + `J615` | 2-family Borealis zero-reboot PASS (`J316s` 324 PASS + `J615` 458/496, 0 reg) | https://github.com/aurora-silicon/mesa/pull/2761#issuecomment-7725000304 |
| mesa | `aurora-silicon/mesa#2804` | `552524b39012` | `J316s` + `J615` | 2-family Borealis zero-reboot PASS (`J316s` 323 PASS + `J615` 458/496, 0 reg) | https://github.com/aurora-silicon/mesa/pull/2804#issuecomment-7725039144 |
| fedora-aurora | `aurora-silicon/fedora-aurora#829` | `54d264aa1e87` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/fedora-aurora/pull/829#issuecomment-7725079592 |
| speakerguardd | `aurora-silicon/speakerguardd#406` | `46d1598ab4a6` | `J700` + `J316s` | 2-family silent native `aarch64` PASS (`503/503` on both, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/speakerguardd/pull/406#issuecomment-7725080104 |
| fedora-aurora | `aurora-silicon/fedora-aurora#830` | `fe26d76fe0ff` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`106` tests OK on both, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/fedora-aurora/pull/830#issuecomment-7725080149 |
| nixos-aurora | `aurora-silicon/nixos-aurora#558` | `f5c85cebc0f9` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`K114s` 913 OK + `J413` 918 OK, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/nixos-aurora/pull/558#issuecomment-7725081048 |
| nixos-aurora | `aurora-silicon/nixos-aurora#559` | `c64374b314d6` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`K114s` 913 OK + `J413` 918 OK, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/nixos-aurora/pull/559#issuecomment-7725081563 |
| aurora-installer | `aurora-silicon/aurora-installer#256` | `78360478b7df` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`616` tests OK on both, `DMESG_DELTA=0/?`) | https://github.com/aurora-silicon/aurora-installer/pull/256#issuecomment-7725082380 |
| aurora-installer | `aurora-silicon/aurora-installer#505` | `bea583cfe085` | `K114s` + `J413` | 2-family native `aarch64` unittest PASS (`616` tests OK on both, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/aurora-installer/pull/505#issuecomment-7725100836 |
