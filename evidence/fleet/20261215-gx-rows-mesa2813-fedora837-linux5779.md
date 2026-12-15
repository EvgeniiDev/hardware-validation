# Fleet Hardware Evidence — 2026-12-15 (mesa#2813, fedora-aurora#837 & linux#5779)

Exact-head 2-family native hardware verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (18:40–18:45 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/mesa#2813` | `6cbc424a517f` | `J316s` + `J615` | 2-family Borealis zero-reboot PASS (`J316s` 324 PASS + `J615` 458/496, 0 reg) | https://github.com/aurora-silicon/mesa/pull/2813#issuecomment-7727477682 |
| `aurora-silicon/fedora-aurora#837` | `01693dff7beb` | `J473` + `J615` | 2-family native `aarch64` unittest PASS (`J473` 105 tests OK in 5.657s + `J615` 105 tests OK in 5.152s, `DMESG_DELTA=0/0`) | https://github.com/aurora-silicon/fedora-aurora/pull/837#issuecomment-7727553169 |
| `aurora-silicon/linux#5779` | `9218077a2183` | `J473` + `J615` | Exact-head `t602x` DTB build + byte-identical non-`t602x` regression proof + 2-family `J473` + `J615` FDT verify PASS (no lab `T6022` hardware) | https://github.com/aurora-silicon/linux/pull/5779#issuecomment-7727593674 |
