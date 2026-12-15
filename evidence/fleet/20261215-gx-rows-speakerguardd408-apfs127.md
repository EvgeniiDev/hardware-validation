# Fleet Hardware Evidence — 2026-12-15 (speakerguardd#408 & apfs#127)

Exact-head 2-family native hardware verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (17:49–17:53 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/speakerguardd#408` | `c24ddc36bf65` | `J316s` + `J700` | 2-family silent native `aarch64` PASS (`J316s` `sgv2-lv2` 66/66 + 226 tests OK in 1.493s; `J700` 66/66 + 226 tests OK in 1.076s, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/speakerguardd/pull/408#issuecomment-7726382721 |
| `aurora-silicon/apfs#127` | `a0b6ae5ca88f` | `J316s` + `J700` | 2-family native `aarch64` `cargo test` PASS (`J316s` 561/561 + `J700` 561/561, 0 fail) | https://github.com/aurora-silicon/apfs/pull/127#issuecomment-7726452466 |
