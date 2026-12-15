# 2026-12-15 Fleet Hardware Validation — Fedora, Aurora Platform, APFS #147 & Mesa #2802

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments.

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| fedora-aurora | `aurora-silicon/fedora-aurora#824` | `041c937e8cce` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/824#issuecomment-7723039371 |
| fedora-aurora | `aurora-silicon/fedora-aurora#825` | `9048a59a15e3` | `K114s` + `J473` | 2-family native `aarch64` unittest PASS (`105` tests OK on both, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/fedora-aurora/pull/825#issuecomment-7723039893 |
| aurora-platform | `aurora-silicon/aurora-platform#81` | `ea675664e85c` | `J316s` + `J615` | 2-family native `aarch64` unittest PASS (`452` tests OK on both) | https://github.com/aurora-silicon/aurora-platform/pull/81#issuecomment-7724843831 |
| apfs | `aurora-silicon/apfs#147` | `029182b8aab3` | `J700` + `J316s` | `J700` repeat with test-PATH `openssl` PASS (`aurora-stub` 1/1, workspace 804/804, 0 fail), complements `J316s` 250/250 | https://github.com/aurora-silicon/apfs/pull/147#issuecomment-7724884081 |
| mesa | `aurora-silicon/mesa#2802` | `35bf223902b6` | `J316s` + `J615` | 2-family Borealis zero-reboot PASS (`J316s` 323 PASS + `J615` 458/496, 0 reg) | https://github.com/aurora-silicon/mesa/pull/2802#issuecomment-7724889388 |
