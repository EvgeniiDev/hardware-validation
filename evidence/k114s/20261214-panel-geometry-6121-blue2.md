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
   - Direct DRM/KMS native `3024x1986` (`crtc=47 fb=219 mod=0x0`), `panel_outline_demo` (`SHA256 3849b25f4b8fcf5b39884b91f03b9734bd2181e7ad918f81526cd8fb079ca654`): `20,468 / 20,468` blue pixels, `0` stray, `bbox=(0,0)..(3023,1985)`.
   - Companion exact-head matched-DTB scanouts also PASS on `j713` (`2560x1664`, `corner_radius 34 34 0 0`, notch `1125 0 310 58 0 20 9 9`, `17,004/17,004` px) and `j700` Neo (`2408x1506`, `corner_radius 34 34 0 0`, `camera_above_active_area 1`, `15,582/15,582` px).
2. **BLUE1 visual check on saved `735485e60c8c` (16:01–16:04 AEDT, `--geometry k114s.txt` `2ea82642`):**
   - Native direct scanout `3024x1986` (`fb=225`, `20,468` lit px), no reboot.
   - Ryan visual report: **PASS overall** on straight edges and pill outline, with corners appearing slightly thin.
3. **Single-frame macro calibration on saved `735485e60c8c` (16:17–16:20 AEDT, `42,420` lit px, CRTC 53 `fb=222` SHA256 `54b4a144496b`):**
   - 12 straight-on + corner macro photos read against fixed-centre `(62, 62)` concentric rings (`50..80` in 2-px steps), `0–8` straight-edge inset rulers, and signed-distance pill contours:
     - All 4 corners (`TL`, `TR`, `BL`, `BR`): rings `50–60` (ending in yellow `60`) 100% continuous `0°–90°`; ring `62` (orange) visible at the 45-degree diagonal (`~25°–65°`) and clipped in the shoulders (`0°–20°`, `70°–90°`); ring `64` (cyan) 100% invisible.
     - All 4 straight edges: `0 px` whole-pixel inset; white `0` line tapers across `64..78 px` adjacent to the corner gap.
     - Pill cutout: white `d = 0` reference hugs the physical cutout edge; 5 outward contours (`0, 2, 4, 6, 8`) visible; no pink `-2` visible inside -> `1453 16 118 64 32 32` exact (< 1 px).
   - Root cause: `corner_radius = 62 62 62 62` is exact at the 45-degree diagonal; the physical display glass uses a continuous (G2 / squircle) corner that curves inward earlier than a pure circular arc (`p = 2.0`), clipping ~1.0–1.5 px off the shoulders of a 2-px circular arc.
4. **BLUE2 visual recheck on saved `735485e60c8c` (16:37 AEDT, `--geometry k114s.txt` `2ea82642`, unchanged `corner_radius 62 62 62 62` & `0` inset):**
   - Native Wayland `3024x1986` scanout (`20,812` lit px; +1 px inward on the 4 corner arcs covering radii `59–62`, +86 px per corner, straight edges and pill unchanged at 2 px; no reboot; no DT change).
   - Ryan visual report: **PASS** ("radius much better visually", corners match straight-edge thickness with no gaps and pill unchanged).
   - DT remains unchanged at `apple,panel-corner-radius = <62 62 62 62>`, `0` edge inset, pill `1453 16 118 64 32 32`.
