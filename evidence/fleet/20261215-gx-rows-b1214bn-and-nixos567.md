# Fleet Hardware Evidence — 2026-12-15 (linux#2837, #3592, #6162, #6267; nixos-aurora#567)

Exact-head 2-family bare-metal hardware verification rows logged by `GX-ROWS` in `MERGETRAIN6.md` on 2026-12-15 (20:14–20:15 AEDT).

| Repo / PR | Exact Head SHA | Families / Macs | Result | Receipt |
|---|---|---|---|---|
| `aurora-silicon/linux#2837` | `7b9e05e1c940` | `J616s` (T6040 / G16S) + `J473` (T8112 / G14G) | 2-family bare-metal kernel-only BLS one-shot PASS (`7.3.0-gxb1214bn`, Enforcing 0 failed, Wi-Fi + Borealis Vulkan up, `OOPS=0`, `DART=0`, clean restore to saved default) | https://github.com/aurora-silicon/linux/pull/2837#issuecomment-7729695499 |
| `aurora-silicon/linux#3592` | `5f286ac5ba37` | `J616s` (T6040 / G16S) + `J473` (T8112 / G14G) | 2-family bare-metal kernel-only BLS one-shot PASS (`7.3.0-gxb1214bn`, Enforcing 0 failed, Wi-Fi + Borealis Vulkan up, `OOPS=0`, `DART=0`, clean restore to saved default) | https://github.com/aurora-silicon/linux/pull/3592#issuecomment-7729696640 |
| `aurora-silicon/linux#6162` | `966f813843ac` | `J616s` (T6040 / G16S) + `J473` (T8112 / G14G) | 2-family bare-metal kernel-only BLS one-shot PASS (`7.3.0-gxb1214bn`, Enforcing 0 failed, Wi-Fi + Borealis Vulkan up, `OOPS=0`, `DART=0`, clean restore to saved default) | https://github.com/aurora-silicon/linux/pull/6162#issuecomment-7729698540 |
| `aurora-silicon/linux#6267` | `fb4d20b0ef8d` | `J616s` (T6040 / G16S) + `J473` (T8112 / G14G) | 2-family bare-metal kernel-only BLS one-shot PASS (`7.3.0-gxb1214bn`, Enforcing 0 failed, Wi-Fi + Borealis Vulkan up, `OOPS=0`, `DART=0`, clean restore to saved default) | https://github.com/aurora-silicon/linux/pull/6267#issuecomment-7729700060 |
| `aurora-silicon/nixos-aurora#567` | `f3f035bcc4af` | `K114s` (T6050) + `J616s` (T6040) | 2-family native `aarch64` unittest PASS (`K114s` 937 tests OK in 39.837s + `J616s` 942 tests OK in 43.373s, `DMESG_DELTA=0/0`, Enforcing 0 failed) | https://github.com/aurora-silicon/nixos-aurora/pull/567#issuecomment-7729743981 |
