# J700 (MacBook Neo 13" A18 Pro) — Full Panel Geometry, v2 Macro Calibration & BLUE2 Visual Check (`linux#6121`)

- **Date**: 2026-12-14
- **Board**: `j700` (`T8140`, 13.0" LCD `2408x1506`, 219 ppi, unbroken top bezel camera above active area, 2x 34-px top corners + sharp 90-degree bottom corners)
- **Merged Kernel PR**: https://github.com/aurora-silicon/linux/pull/6121 (`0739ec41a73b`, tested exact head `6fb03c5bc0758d11071d2f4ae8d652750818f2d7`)
- **Saved EDGE Kernel (zero-reboot visual checks)**: `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`735485e60c8c`), Aura `dev-048369eb64c8`

## Exact Panel Geometry Verified (`corner_radius 34 34 0 0`, `0` inset)

Live `/sys/class/drm/card1-eDP-1/panel_geometry` readback at exact head `6fb03c5bc075` (restored cleanly to saved EDGE `735485e60c8c`):

```text
panel_width 2408
panel_height 1506
width_mm 279
height_mm 175
adj_height_mm 0
ppi 219
corner_radius 34 34 0 0
notch_rows 0
safe_area 0 34 2408 1472
cutout 0 0 0 0 0 0 0 0
camera_above_active_area 1
scanout_offset_y 0
```

## Live Scanout, v2 Macro Calibration & BLUE2 Visual Check

1. **Exact-head `6fb03c5bc075` unattended matched-DTB scanout PASS (13:55 AEDT):**
   - GNOME Wayland 1:1 `wp-viewporter` native `2408x1506` (`crtc=41 fb=74`, hardware-detiled scanout capture): `15,582 / 15,582` rendered blue pixels verified in scanout, `0` stray, `bbox=(0,0)..(2407,1505)`.
   - Confirmed default `safe_area` clears the 34-px top rounded corners on a non-notched panel (`1506 - 34 = 1472`).
2. **Single-frame v2 macro calibration on saved `735485e60c8c` (17:45:22–17:46:05 AEDT, boot `b39f569a`, native `2408x1506`, `--geometry neo.txt`):**
   - Live SSH scanout binary mask matched all `24,174 / 24,174` rendered lit pixel positions (`SHA256 ddf04640b8379bb43de1b7492942cd8864d42e0b9e1a46556202aa02e7bfaa4a`; rendered positions only).
   - 4 private local photos (`neo-calib-v2-1746/01..04`) read against fixed-centre `(34, 34)` concentric shoulder rings (`20..46` in 2-px steps), `0–8` straight-edge inset rulers, and the 1-px staggered 45-degree corner diagonal ruler (`k = 5..15`, white crossbars at `5, 10, 15`, cyan even, orange odd):
     - Top corners (`03` TL, `04` TR): inner white crossbar `k = 15`, ticks `14` (cyan), `13` (orange), `12` (cyan), `11` (orange), and outer white crossbar `k = 10` are all clearly resolved on both corners; `k = 9` (orange) and `k = 8` (cyan) outside `k = 10` are masked by the bezel. That bounds the 45-degree boundary to `9.5 < k_45 <= 10.5 px`, consistent with a circular `R = 34` arc (`34 * (1 - 1/sqrt(2)) = 9.96 px`, `p = 2.0`). Shoulder rings `20..32` are complete and cyan `34` is visible along both top and vertical outer rims (continuity across `x = y` unconfirmed because the diagonal ruler corridor interrupts the arcs there); orange `36` is absent. Straight-edge inset is `0 px`.
     - Bottom-left corner (`01` BL): sharp 90-degree square corner (`0`), white `0` lines visible on both left and bottom edges.
     - Full view (`02`): straight unbroken top edge, square bottom corners, `0` straight-edge inset (no separate lower-right macro).
     - Findings support retaining `34 34 0 0` and default circular curvature (`p = 2.0`); no non-circular corner exponent is confirmed on J700.
3. **BLUE2 visual check on saved `735485e60c8c` (17:46:07–17:48:37 AEDT, boot `b39f569a`, unchanged `34 34 0 0` & `0` inset, 2-px straight + 3-px inward circular curves, no camera cutout, 3 x 50 s native `2408x1506`):**
   - Live SSH scanout binary blue mask at `17:46:11`, `17:47:09`, and `17:47:45` matched all `15,684` rendered blue pixel positions (`SHA256 a8036124312353f41a2f7c86e248af3c2f57bc20ebb7fb8414968cb905a93133`; rendered positions only). Post-run SSH (`17:50:31`) verified unit inactive, desktop restored, saved `735485e60c8c` unchanged, empty `next`, Enforcing, `0` failed units, no pending trial.
   - Ryan visual verdict (17:50 AEDT, private local photos `neo-blue2-1747/01..04`): **PASS** (`01` full unbroken top edge and square bottom corners; `02` TL macro and `04` TR macro resolve individual LCD pixels showing the 3-px circular `R = 34` arc hugging the bezel edge cleanly with no dark gap; `03` square BL flush on edge).
