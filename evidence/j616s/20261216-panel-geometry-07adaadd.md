# J616s (MacBook Pro 16" M4 Pro) + 5-Family Promoted-Fleet `panel_geometry` Verification (`07adaadd88ab`)

- **Date:** 2026-12-16 00:38 AEDT
- **Kernel:** `7.3.0+` (`07adaadd88ab`, `#1 SMP PREEMPT_DYNAMIC Tue, 15 Dec 2026 10:03:53 +1100`, carrying merged `aurora-silicon/linux#6121` + `aurora-silicon/linux#6141`)
- **Aura:** `dev-8785b07e4bf4` (`os-fw-version=27.2`, `asahi,show-notch=1`)
- **Method:** Zero-reboot read-only sysfs verification on promoted saved default across `j616s` (`T6040`), `k114s` (`T6050`), `j713` (`T8132`), `j615` (`T8122`), and `j700` (`T8140`). No locks taken, no mutations.

## J616s (`apple,j616s`, `T6040`, `boot_id=e4b99509`, `Enforcing`, `0` failed units)

First live Linux `/sys/class/drm/card2-eDP-1/panel_geometry` readback on the 16-inch MacBook Pro Liquid Retina XDR LCD family:

```text
panel_width 3456
panel_height 2234
width_mm 345
height_mm 223
adj_height_mm 216
ppi 254
corner_radius 39 39 0 0
corner_exponent 2000
notch_rows 74
safe_area 0 74 3456 2160
safe_area_top_insets 39 39
safe_area_bottom_insets 0 0
safe_area_top_left 39 0 1495 74
safe_area_top_right 1922 0 1495 74
cutout 1544 0 368 63 0 20 10 10
camera_above_active_area 0
scanout_offset_y 0
```

- `/sys/class/drm/card2-eDP-1/corner_radius`: `39 39 0 0`
- `/sys/class/drm/card2-eDP-1/cutout_geometry`: `3456 2234 1544 0 368 63 0 20 74`
- Top-bar safe spans check out exactly: `39 + 1495 = 1534 = 1544 - 10` (left concave join) and `1544 + 368 + 10 = 1922`, `1922 + 1495 = 3417 = 3456 - 39`.

## Fleet Summary (5/5 Built-in Panel Families Live on Saved `07adaadd88ab`)

| Board | Family | `boot_id` | Panel | `corner_radius` | `safe_area` | `safe_area_top_insets` | `cutout` |
|---|---|---|---|---|---|---|---|
| `j616s` (`T6040`) | MBP 16" LCD | `e4b99509` | `3456x2234` (`254 ppi`) | `39 39 0 0` | `0 74 3456 2160` | `39 39` | `1544 0 368 63 0 20 10 10` |
| `k114s` (`T6050`) | MBP 14" PROLED | `f63f7b22` | `3024x1986` (`254 ppi`) | `62 62 62 62` | `0 96 3024 1828` | `62 62` | `1453 16 118 64 32 32 0 0` |
| `j713` (`T8132`) | MBA 13" M4 | `7ad9b146` | `2560x1664` (`224 ppi`) | `34 34 0 0` | `0 64 2560 1600` | `34 34` | `1125 0 310 58 0 20 9 9` |
| `j615` (`T8122`) | MBA 15" M3 | `d26f43eb` | `2880x1864` (`224 ppi`) | `34 34 0 0` | `0 64 2880 1800` | `34 34` | `1286 0 308 55 0 17 9 9` |
| `j700` (`T8140`) | MacBook Neo | `538e7073` | `2408x1506` (`219 ppi`) | `34 34 0 0` | `0 34 2408 1472` | `34 34` | `0 0 0 0 0 0 0 0` (`camera_above_active_area 1`) |
