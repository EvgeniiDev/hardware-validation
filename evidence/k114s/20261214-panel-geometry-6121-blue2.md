# K114s (MacBook Pro 14" M5 Pro PROLED) — Full Panel Geometry & Visual Corner Calibration (`linux#6121`)

- **Date**: 2026-12-14
- **Board**: `k114s` (`T6050`, 14" PROLED `3024x1986`, 254 ppi, floating pill + 4x 62-px rounded corners)
- **Merged Kernel PR**: https://github.com/aurora-silicon/linux/pull/6121 (`0739ec41a73b`, tested exact head `6fb03c5bc0758d11071d2f4ae8d652750818f2d7`)
- **Saved EDGE Kernel (zero-reboot visual checks)**: `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`735485e60c8c`), Aura `dev-048369eb64c8`

## Exact Panel Geometry Verified (`corner_radius 62 62 62 62`, `0` inset)

Live `/sys/class/drm/card1-eDP-1/panel_geometry` readback at exact head `6fb03c5bc075` (ramoops registered, restored cleanly to saved EDGE `735485e60c8c`):

```text
panel_width 3024
panel_height 1986
width_mm 302
height_mm 199
adj_height_mm 189
ppi 254
corner_radius 62 62 62 62
notch_rows 96
safe_area 0 96 3024 1828
cutout 1453 16 118 64 32 32 0 0
camera_above_active_area 0
scanout_offset_y 0
```

## Live Scanout & Physical Eye-Check Progression

1. **Exact-head `6fb03c5bc075` unattended matched-DTB scanout PASS (13:44 AEDT):**
   - Direct DRM/KMS native `3024x1986` (`crtc=47 fb=219 mod=0x0`), `panel_outline_demo` (`SHA256 3849b25f4b8fcf5b39884b91f03b9734bd2181e7ad918f81526cd8fb079ca654`): `20,468 / 20,468` rendered blue pixels verified in scanout, `0` stray, `bbox=(0,0)..(3023,1985)`.
   - Companion exact-head matched-DTB scanouts also PASS on `j713` (`2560x1664`, `corner_radius 34 34 0 0`, notch `1125 0 310 58 0 20 9 9`, `17,004/17,004` rendered px) and `j700` Neo (`2408x1506`, `corner_radius 34 34 0 0`, `camera_above_active_area 1`, `15,582/15,582` rendered px).
2. **BLUE1 visual check on saved `735485e60c8c` (16:01–16:04 AEDT, `--geometry k114s.txt` `2ea82642`):**
   - Native direct scanout `3024x1986` (`fb=225`, `20,468` rendered lit px), no reboot.
   - Ryan visual report: **PASS overall** on straight edges and pill outline, with corners appearing slightly thin (local private photo `k114s-outline-1604.jpg`).
3. **Single-frame macro calibration on saved `735485e60c8c` (16:17–16:20 AEDT, `42,420` rendered lit px, CRTC 53 `fb=222` SHA256 `54b4a144496b`):**
   - 12 private local photos (`k114s-calib-1620/01..12`) read against fixed-centre `(62, 62)` concentric rings (`50..80` in 2-px steps), `0–8` straight-edge inset rulers, and signed-distance pill contours:
     - `TL` (`03/07/11`), `TR` (`04/06`), `BR` (`09`): yellow ring `60` clearly continuous across the bend; parts of outer orange ring `62` visible near the mid-arc, complete `62` unconfirmed; no complete cyan `64`.
     - `BL` (`02/08`): yellow band consistent with `60`, with stronger glare/band merging preventing exact stroke separation.
     - Straight edges (`12` + corner close-ups): white `0` stroke visible on all four straight sides, supporting `0` whole-pixel straight-edge inset.
     - Pill (`05`): innermost bright contour aligns with white `d = 0` reference; five outward contours (`0, 2, 4, 6, 8`) visible on sides; no separately resolved complete pink `-2` inside the cutout -> keep `1453 16 118 64 32 32`.
4. **BLUE2 visual recheck & flashlight macro on saved `735485e60c8c` (16:37–16:45 AEDT, `--geometry k114s.txt` `2ea82642`, unchanged `corner_radius 62 62 62 62` & `0` inset):**
   - Native Wayland `3024x1986` scanout (`20,812` rendered lit px; +1 px inward on the 4 circular corner arcs covering radii `59–62`, +86 px per corner, straight edges and pill unchanged at 2 px; no reboot; no DT change).
   - Ryan visual report (16:37, private local photos `k114s-blue2-{full,topright}-1640.jpg`): **PASS on corner thickness** ("radius much better visually", corners now appear as thick as the straight edges; pill unchanged).
   - Ryan flashlight macro video & frames (16:42–16:45, private local `k114s-blue2-flashlight-closeup.mov`, `k114s-flash-frames/f01,f02.jpg`, `k114s-blue2-45deg-gap-ryan.jpg`): blue arc follows the visible upper-right bend continuously with normal pixel stair-stepping; dark margin between the blue line and physical mask edge is even on the straight runs and arc ends, and slightly wider around the mid-arc (~45 degrees) — consistent with a proposed non-circular continuous/superellipse physical corner shape (unconfirmed pending 1-px 45-degree diagonal ruler macro measurement).
   - DT remains unchanged at `apple,panel-corner-radius = <62 62 62 62>`, `0` edge inset, pill `1453 16 118 64 32 32`.
