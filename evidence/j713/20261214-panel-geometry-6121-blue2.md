# J713 (MacBook Air 13" M4) — Full Panel Geometry, Macro Calibration & BLUE2 Visual Check (`linux#6121`)

- **Date**: 2026-12-14
- **Board**: `j713` (`T8132`, 13.6" LCD `2560x1664`, 224 ppi, top-edge notch + 2x 34-px top corners + sharp 90-degree bottom corners)
- **Merged Kernel PR**: https://github.com/aurora-silicon/linux/pull/6121 (`0739ec41a73b`, tested exact head `6fb03c5bc0758d11071d2f4ae8d652750818f2d7`)
- **Saved EDGE Kernel (zero-reboot visual checks)**: `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`735485e60c8c`), Aura `dev-048369eb64c8`

## Exact Panel Geometry Verified (`corner_radius 34 34 0 0`, `0` inset)

Live `/sys/class/drm/card1-eDP-1/panel_geometry` readback at exact head `6fb03c5bc075` (restored cleanly to saved EDGE `735485e60c8c`):

```text
panel_width 2560
panel_height 1664
width_mm 290
height_mm 189
adj_height_mm 181
ppi 224
corner_radius 34 34 0 0
notch_rows 64
safe_area 0 64 2560 1600
cutout 1125 0 310 58 0 20 9 9
camera_above_active_area 0
scanout_offset_y 0
```

## Live Scanout, Macro Calibration & BLUE2 Visual Check

1. **Exact-head `6fb03c5bc075` unattended matched-DTB scanout PASS (13:46 AEDT):**
   - GNOME Wayland 1:1 `wp-viewporter` native `2560x1664` (`crtc=47 fb=118 mod=0xc00000000000003`, hardware-detiled scanout capture): `17,004 / 17,004` rendered blue pixels verified in scanout, `0` stray, `bbox=(0,0)..(2559,1663)`.
2. **Single-frame macro calibration on saved `735485e60c8c` (16:38–16:41 AEDT, boot `2a72a878`, `28,824` rendered lit px, `--geometry j713.txt` `b96e2546f151`):**
   - 6 private local photos (`j713-calib-1640/01..06`) read against fixed-centre `(34, 34)` concentric rings (`20..46` in 2-px steps), `0–8` straight-edge inset rulers, and signed-distance notch contours:
     - Top corners (`04` TL, `05` TR): yellow `30` and orange `32` continuous across the bend; parts of cyan `34` visible; no `36` orange visible -> keep `34 34`.
     - Bottom corners (`02` BL, `03` BR): sharp 90-degree square corners (`0 0`), `0` straight-edge inset ticks clearly visible on both edges.
     - Notch (`01`): both concave top joins (`9 9`) and vertical side walls align with white `d = 0`; along the lower horizontal notch edge, a pink inner contour (`d = -2`) is visible above white `0`, indicating modelled cutout height `58 px` may exceed the physical notch bottom by a small margin (exact width unconfirmed pending 1-px notch-bottom ruler measurement).
     - Full view (`06`): straight edges consistent with `0` inset.
3. **BLUE2 visual recheck on saved `735485e60c8c` (16:43–16:46 AEDT, boot `2a72a878`, unchanged `34 34 0 0` & `0` inset, 3 x 50 s native `2560x1664`):**
   - Live SSH scanout binary blue mask matched all `17,106` rendered blue pixel positions (`SHA256 4f3a086a165423b8b0c5e4485d0b9b70a5d3f0393c1a2284766059b7189763e6`; verifies rendered positions only). Post-run SSH verified desktop restored, Enforcing, `0` failed, no pending trial.
   - Ryan visual report (16:46, private local photos `j713-blue2-1645/01..05`): **PASS overall** ("looks good here too" — top-right corner arc hugs edge with even gap, square bottom-left corner flush on edge, notch vertical walls and concave joins fit tightly), **qualified by `05-notch-bottom-gap-ryan.jpg`**: a visible dark strip sits between the physical lower notch edge and the blue line along the bottom of the notch (exact pixel width pending 1-px notch-bottom ruler calibration; no DT change yet).
