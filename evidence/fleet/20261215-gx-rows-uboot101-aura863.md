# Fleet Hardware Evidence — 2026-12-15 (u-boot#101, aura#863)

Exact-head 2-family bare-metal Stage 2 (`aura-try`) one-shot boot + automatic restore verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (19:44 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/u-boot#101` | `f80d5150a2d4` | `J700` (T8140) + `J713` (T8132) | 2-family bare-metal Stage 2 (`aura-try`, combined with `aura#863`, zero Stage 1/LocalPolicy changes) one-shot PASS (`1.0.0b21-gae2192f7`, `J700` 46 feats Enforcing 0 failed/oops/DART + `J713` Enforcing 0 failed/oops/DART, both `RESTORED-IDENTICAL` with marker spent and saved ESP unchanged) | https://github.com/aurora-silicon/u-boot/pull/101#issuecomment-7728975649 |
| `aurora-silicon/aura#863` | `ae2192f78455` | `J700` (T8140) + `J713` (T8132) | 2-family bare-metal Stage 2 (`aura-try`, `ESP_STAGE2=1 PACK_LOGS=1`, combined with `u-boot#101`, zero Stage 1/LocalPolicy changes) one-shot PASS (`1.0.0b21-gae2192f7`, `J700` 46 feats Enforcing 0 failed/oops/DART + `J713` Enforcing 0 failed/oops/DART, both `RESTORED-IDENTICAL` with marker spent and saved ESP unchanged) | https://github.com/aurora-silicon/aura/pull/863#issuecomment-7728976336 |
