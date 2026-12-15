# Fleet Hardware Evidence — 2026-12-15 (aurora-installer#483 & fedora-aurora#835/#836)

Exact-head 2-family native hardware verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (18:08–18:09 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/aurora-installer#483` | `5ed4004e2b50` | `J316s` + `J413` | 2-family native `aarch64` unittest PASS (`J316s` 617 tests OK in 76.400s + `J413` 617 tests OK in 58.856s, `DMESG_DELTA=75/0`) | https://github.com/aurora-silicon/aurora-installer/pull/483#issuecomment-7726789277 |
| `aurora-silicon/fedora-aurora#835` | `ce4eec799c0b` | `J316s` + `J413` | P0 EAC-SHIP 2-family native `aarch64` unittest PASS (`J316s` 105 tests OK in 6.710s + `J413` 105 tests OK in 5.516s, `DMESG_DELTA=75/0`) | https://github.com/aurora-silicon/fedora-aurora/pull/835#issuecomment-7726789863 |
| `aurora-silicon/fedora-aurora#836` | `dd4cdfa4a880` | `J316s` + `J413` | 2-family native `aarch64` unittest PASS (`J316s` 105 tests OK in 6.641s + `J413` 105 tests OK in 5.520s, `DMESG_DELTA=75/0`) | https://github.com/aurora-silicon/fedora-aurora/pull/836#issuecomment-7726790390 |
