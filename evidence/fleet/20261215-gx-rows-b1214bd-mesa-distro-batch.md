# 2026-12-15 Fleet Hardware Validation — `b1214bd` Kernel Batch + Mesa, Speakerguardd & Distro Rows

Published by `REVIEW10` from verified `GX-ROWS` fleet test comments (kernel-only BLS `b1214bd` with 0 ESP writes and byte-identical Stage 2 readbacks, 2-family native Borealis builds + CTS, silent `sgv2-core`, and 2-family native `aarch64` distro checks).

| Row | Repo / PR | Exact Head | Machines / Families | Result Summary | PR Evidence Comment |
| --- | --- | --- | --- | --- | --- |
| mesa | `aurora-silicon/mesa#2773` | `76be30bede61` | `J316s` + `J615` | 2-family Borealis PASS (321 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2773#issuecomment-7716843692 |
| audio | `aurora-silicon/speakerguardd#404` | `232f2449f251` | `J700` + `K114s` | 2-family silent Rust `sgv2-core` 501/501 PASS (`DMESG_DELTA=0`) | https://github.com/aurora-silicon/speakerguardd/pull/404#issuecomment-7716888369 |
| mesa | `aurora-silicon/mesa#2605` | `c2f5a00bb051` | `J316s` + `J615` | 2-family Borealis PASS (317 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2605#issuecomment-7716913578 |
| mesa | `aurora-silicon/mesa#2774` | `37967a4ab55e` | `J700` (AGX3B) + `J473` | 2-family Borealis PASS (321 unit, 458/496 + 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2774#issuecomment-7717045702 |
| mesa | `aurora-silicon/mesa#2768` | `718245563e37` | `J316s` + `J473` | 2-family Borealis PASS (321 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2768#issuecomment-7717116579 |
| b1214bd | `aurora-silicon/linux#5146` | `ac56581c2431` | `J700` (Neo) + `J615` (M4) | 2-family kernel-only BLS PASS (`7.3.0-gxb1214bd+`, 0 ESP writes, `s2_unchanged=True`, `OOPS=0`, `DART=0`, `se=Enforcing`, `failed=0`) | https://github.com/aurora-silicon/linux/pull/5146#issuecomment-7717138199 |
| b1214bd | `aurora-silicon/linux#6063` | `8fb83725698a` | `J700` (Neo) + `J615` (M4) | 2-family kernel-only BLS PASS (`7.3.0-gxb1214bd+`, 0 ESP writes, `s2_unchanged=True`, `OOPS=0`, `DART=0`, `se=Enforcing`, `failed=0`) | https://github.com/aurora-silicon/linux/pull/6063#issuecomment-7717138773 |
| b1214bd | `aurora-silicon/linux#6254` | `64d409991ca7` | `J700` (Neo) + `J615` (M4) | 2-family kernel-only BLS PASS (`7.3.0-gxb1214bd+`, 0 ESP writes, `s2_unchanged=True`, `OOPS=0`, `DART=0`, `se=Enforcing`, `failed=0`) | https://github.com/aurora-silicon/linux/pull/6254#issuecomment-7717139606 |
| distro | `aurora-silicon/nixos-aurora#358` | `047588a7aa51` | `K114s` + `J413` | 2-family native `aarch64` PASS (902/902, `DMESG_DELTA=0`) | https://github.com/aurora-silicon/nixos-aurora/pull/358#issuecomment-7717146654 |
| #593 | `aurora-silicon/alarm-aurora#550` | `806cb2fa5715` | `K114s` + `J413` | 2-family native `aarch64` 1177/1178 (1 inherited `main` `#713` `sources.json` mismatch flagged) | https://github.com/aurora-silicon/alarm-aurora/pull/550#issuecomment-7717158874 |
| mesa | `aurora-silicon/mesa#2688` | `04d6d9733f86` | `J316s` + `J615` | 2-family Borealis PASS (322 unit, 458/496 CTS, 0 regressions) | https://github.com/aurora-silicon/mesa/pull/2688#issuecomment-7717203577 |
