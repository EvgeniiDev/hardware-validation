# J413 (MacBook Air 13" M2) Live `panel_geometry` Verification (`07adaadd88ab`)

- **Date:** 2026-12-16 00:51 AEDT
- **Kernel:** `7.3.0+` (`07adaadd88ab`, `#1 SMP PREEMPT_DYNAMIC Tue, 15 Dec 2026 10:03:53 +1100`, carrying merged `aurora-silicon/linux#6121` + `aurora-silicon/linux#6141`)
- **Aura:** `dev-8785b07e4bf4` (`asahi,show-notch=1`)
- **Host state:** `apple,j413`, `apple,t8112`, `boot_id=038848d7`, `Enforcing`, `0` failed units
- **Method:** Zero-reboot read-only sysfs readback on promoted saved default (completes 6/6 built-in display lab Mac families alongside `j616s`, `k114s`, `j713`, `j615`, `j700`).

## `/sys/class/drm/card1-eDP-1/panel_geometry`

```text
panel_width 2560
panel_height 1664
width_mm 290
height_mm 189
adj_height_mm 181
ppi 224
corner_radius 34 34 0 0
corner_exponent 2000
notch_rows 64
safe_area 0 64 2560 1600
safe_area_top_insets 34 34
safe_area_bottom_insets 0 0
safe_area_top_left 34 0 1082 64
safe_area_top_right 1444 0 1082 64
cutout 1125 0 310 58 0 20 9 9
camera_above_active_area 0
scanout_offset_y 0
```

- `/sys/class/drm/card1-eDP-1/corner_radius`: `34 34 0 0`
- `/sys/class/drm/card1-eDP-1/cutout_geometry`: `2560 1664 1125 0 310 58 0 20 64`
- Top-bar safe spans check out exactly: `34 + 1082 = 1116 = 1125 - 9` (left concave join) and `1125 + 310 + 9 = 1444`, `1444 + 1082 = 2526 = 2560 - 34`.
