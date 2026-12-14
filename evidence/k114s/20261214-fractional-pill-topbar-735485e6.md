# K114s (MacBook Pro 14" M5 Pro) — Fractional Scaling PROLED Pill Visual Check

- **Date**: 2026-12-14
- **Board**: `k114s` (`T6050`, PROLED pill cutout `3024x1986`)
- **Kernel**: `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`735485e60c8c`)
- **Aura**: `dev-048369eb64c8`
- **Desktop**: Fedora 44, `gnome-shell-50.6-1.fc44.aurora13`, `aurora-gnome-topbar-44-72`

## Result

- **Visual check (Ryan, 2026-12-14 11:44 AEDT)**: **PASS** — fractional-scale PROLED pill placement and split topbar alignment confirmed clean on the live panel ("looks fine on M5 Pro"; video kept private in lab archive).
- **Earlier DisplayConfig / DRM readback on the same display session (`735485e60c8c`)**:
  - `supported_scales` reported by Mutter on native `3024x1986`: `[1.0, 1.5, 2.0, 3.0]` (`actual_scale` observed: `1.0`, `1.5`, `2.0`; logical sizes `3024x1986`, `2016x1324`, `1512x993`).
  - `/sys/class/drm/card1-eDP-1/cutout_geometry`: invariant at native physical panel coordinates `3024 1986 1453 16 118 64 32 32 96` across all tested scales (`1.0`, `1.5`, `2.0`).
  - `/sys/class/drm/card1-eDP-1/capture_privacy_indicator`: `kernel`.
  - `aurora-topbar@aurorasilicon.org`: `state=1.0`, `error=""` across all tested scales.
- **Note**: Ryan's visual check confirms fractional pill placement by eye on the earlier display session; it does not assert five distinct DisplayConfig scales (Mutter exposed `1.0`, `1.5`, `2.0` on native `3024x1986`).
