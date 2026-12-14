# Installation integrity checks

[Back to the board](README.md) · [How to update](CONTRIBUTING.md)

This page tracks checks that verify how Aurora was installed, staged, or provisioned on a Mac rather than hardware bring-up features. Keeping them here instead of `features.yml` keeps the per-board hardware tables focused on hardware support.

## Boot ESP Hardware FactoryData cache

Moved off the per-board hardware feature tables on 2026-12-14 (previously tracked as `factory-data`).

- **What it checks:** the active boot ESP fallback archive (`all_firmware.tar.gz`) contains an exact SHA-256 copy of the Mac's internal `iBootSystemContainer` Hardware APFS `FactoryData` cache, separate from extracted ISP setfiles and camera streaming.
- **Tooling / tests:** [`tools/check-firmware-inventory.py`](https://github.com/aurora-silicon/aurora-installer/blob/main/tools/check-firmware-inventory.py) in `aurora-silicon/aurora-installer` (complete `FactoryData` and ISP comparison added in [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399)).

### Recorded lab checks

| Board | State | Date | Kernel | Aura | Receipt | Notes |
|---|---|---|---|---|---|---|
| `j413` | ✅ | 2026-12-12 | `38bfb6b2bd37` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 25 raw records matched this Mac's Hardware cache, including 0 iCCl. Separate ISP check against 26B123 matched 10/10. |
| `j473` | ✅ | 2026-12-14 | `735485e60c8c` | `dev-048369eb64c8` | [evidence/j473/20261214-edge-735485e6-sweep.md](evidence/j473/20261214-edge-735485e6-sweep.md) | 27.2 stub, saved boot. Read-only comparison of active ESP `all_firmware.tar.gz` against internal `iBootSystemContainer` Hardware APFS volume (slot 2): 12/12 raw FactoryData files matched SHA-256 (0 missing, 0 extra, 0 differing, 0 invalid, 0 iCCl). |
| `j615` | ✅ | 2026-12-12 | `923daa93ee74` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 27 raw records matched this Mac's Hardware cache, including 0 iCCl. Separate ISP check against 26B123 matched 6/10 (4 ISP files missing from that existing installation). |
| `j616s` | ✅ | 2026-12-12 | `876e1144deec` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 25 raw records matched this Mac's Hardware cache, including 1 iCCl. Separate ISP check against 26B123 matched 8/10 (2 ISP files missing from that existing installation). |
| `j713` | ✅ | 2026-12-14 | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | `dev-048369eb64c8` | [evidence/j713/20261214-edge-735485e6-full.md](evidence/j713/20261214-edge-735485e6-full.md) | Promoted EDGE `735485e60c8c`: 27.2 stub, 661-entry vendorfw manifest (10 ISP cal, `aop-als-cal`, `prores-t8132-init`), `mesacal`/`msrk-j713` and ESP archives intact. |
| `k114s` | ✅ | 2026-12-12 | `3d1b89eef820` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 37 raw records matched this Mac's Hardware cache, including 0 iCCl. Separate ISP check against 26B8125 matched 10/10. |
| `j316s` | ⬜ | 2026-12-13 | — | — | — | Pending saved-ESP FactoryData comparison ([aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399)). |
| `j700` | ⬜ | 2026-12-13 | — | — | — | Existing pre-#399 ESP lacked fallback archive on 2026-12-13 read-only check (`raw_archive=absent`, 0/28 local, 0/10 vendor vs 26B123); pending fresh [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399) ESP check. |
