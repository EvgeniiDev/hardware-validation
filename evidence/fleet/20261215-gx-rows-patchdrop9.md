# Fleet Hardware Evidence — 2026-12-15 (patchdrop#9)

Exact-head 2-family native `aarch64` hardware verification row logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (20:44 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/patchdrop#9` | `623ef5770d8d` | `J316s` (T6000) + `J700` (T8140) | 2-family native `aarch64` `cargo test --locked -p patchdrop-core` PASS (`J316s` 33/33 + `J700` 33/33, `DMESG_DELTA=0/0`, Enforcing 0 failed) | https://github.com/aurora-silicon/patchdrop/pull/9#issuecomment-7730494276 |
