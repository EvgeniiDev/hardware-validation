# Fleet Panel Geometry Safe-Area ABI (`aurora-silicon/linux#6141`) — 3-Family Exact-Head Hardware Verification (2026-12-14)

- **Merged PR:** https://github.com/aurora-silicon/linux/pull/6141 (head `11637f61557b69934c6225112d7c139b346596f0`, merged into `aurora-silicon/linux@main` at `818206a56f794cc248151f2efa2ae6f1f4899e24`)
- **Receipt:** https://github.com/aurora-silicon/linux/pull/6141#issuecomment-7690614281
- **Test kernel:** Matched-DTB guarded `aura-try` one-shot `7.3.0-gxb1214ac+` (`99e9b1e038e4`, `vmlinuz` SHA-256 prefix `c4af88e48c69440e`, carrying exact head `11637f61557b` cleanly atop `aurora/main` `72f1b517f2bb`)

## Scope Verified
Verifies `/sys/class/drm/cardN-eDP-M/panel_geometry` safe-area inset and top-bar rectangle fields (`safe_area_top_insets`, `safe_area_bottom_insets`, `safe_area_top_left`, `safe_area_top_right`) plus optional inscribed `[0, R] x [0, R]` `corner_exponent` default (`2000`) on three Apple Silicon SoC families with built-in displays, with Wayland GPU render smoke and clean return to untouched saved EDGE (`7.3.0-735485e60c8c`).

## Bare-Metal Results

| Board | SoC | Matched DTB (`sha256[0:12]`) | Trial -> Restore `boot_id` | Live `panel_geometry` (`safe_area_*` / `corner_exponent`) | Result |
|---|---|---|---|---|---|
| `J615` (M3 Air 15") | `T8122` | `apple/t8122-j615.dtb` (`138b6c9ceb12`) | `73cd47ec` -> `52768b57` | `corner_radius 34 34 0 0`, `corner_exponent 2000`, `safe_area 0 64 2880 1800`, `safe_area_top_insets 34 34`, `safe_area_bottom_insets 0 0`, `safe_area_top_left 34 0 1243 64`, `safe_area_top_right 1603 0 1243 64`, `cutout 1286 0 308 55 0 17 9 9` | **PASS** (`glmark2 10794`, `oops=0`, `dart_faults=0`, `failed=0`, `Enforcing`) |
| `J713` (M4 Air 13") | `T8132` | `apple/t8132-j713.dtb` (`9e7057b1d293`) | `54b91423` -> `c756b469` | `corner_radius 34 34 0 0`, `corner_exponent 2000`, `safe_area 0 64 2560 1600`, `safe_area_top_insets 34 34`, `safe_area_bottom_insets 0 0`, `safe_area_top_left 34 0 1082 64`, `safe_area_top_right 1444 0 1082 64`, `cutout 1125 0 310 58 0 20 9 9` | **PASS** (`vkcube 300f rc=0`, `oops=0`, `dart_faults=0`, `failed=0`, `Enforcing`) |
| `J700` (MacBook Neo) | `T8140` | `apple/t8140-j700.dtb` (`5b70b3b61fc7`) | `0c4f17d0` -> `21362e70` | `corner_radius 34 34 0 0`, `corner_exponent 2000`, `safe_area 0 34 2408 1472`, `safe_area_top_insets 34 34`, `safe_area_bottom_insets 0 0`, `safe_area_top_left 34 0 2340 34`, `safe_area_top_right 0 0 0 0`, `camera_above_active_area 1` | **PASS** (`glmark2 17311`, `oops=0`, `dart_faults=0`, `failed=0`, `Enforcing`) |

## Restore Verification
All three Macs returned byte-identically to their untouched saved default (`7.3.0-735485e60c8c`, `Enforcing`, `failed=0`, `next_entry` empty, trial kernel/DTB removed; Stage 1 untouched).
