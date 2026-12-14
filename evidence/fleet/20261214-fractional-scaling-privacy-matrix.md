# Fractional Scaling Topbar & Cutout Matrix (`100–200%`, `735485e60c8c`)

- **Date**: 2026-12-14
- **Kernel**: `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (`735485e60c8c`)
- **Desktop**: `gnome-shell-51.1-1.fc45.aurora13`, `aurora-gnome-topbar-44-72` (Fedora 45 on `j713`, `j615`, `j700`, `j616s`)
- **Method**: Unattended 100/125/150/175/200% Mutter DisplayConfig sweep with hardware-detiled EGL DMA-BUF top-180px scanout capture (decoding Apple AGX modifier `0xc00000000000003`) on `j713`, `j615`, `j616s`, and `kmsgrab` `x2rgb10le` on `j700` (Neo). Original mode/scale restored on exit; zero reboots.

## Results

### `j713` (M4 Air 13" — Notch, native `2560x1664`, `cutout_geometry`: `2560 1664 1125 0 310 58 0 20 64`)
| Target | DRM Mode | Mutter Scale | Effective Scale | Logical Size | `cutout_geometry` | `aurora-topbar` | Lit px in physical notch `[1125..1435]` | Date / Time Gap |
|---|---|---:|---:|---|---|---|---:|---|
| 100% | `2560x1664@60` | `1.0x` | `1.000x` | `2560x1664` | invariant | `state=1.0`, err `""` | `0` | `17.0 / 17.0` log px |
| 125% | `2048x1332@60` | `1.0x` | `1.250x` | `2048x1332` | invariant | `state=1.0`, err `""` | `0` | `17.0 / 17.0` log px |
| 150% | `3412x2216@60` | `2.0x` | `1.501x` | `1706x1108` | invariant | `state=1.0`, err `""` | `0` | `18.0 / 17.5` log px |
| 175% | `2944x1912@60` | `2.0x` | `1.739x` | `1472x956` | invariant | `state=1.0`, err `""` | `0` | `18.5 / 18.0` log px |
| 200% | `2560x1664@60` | `2.0x` | `2.000x` | `1280x832` | invariant | `state=1.0`, err `""` | `0` | `18.0 / 17.5` log px |

### `j615` (M3 Air 15" — Notch, native `2880x1864`, `cutout_geometry`: `2880 1864 1286 0 308 55 0 17 64`)
| Target | DRM Mode | Mutter Scale | Effective Scale | Logical Size | `cutout_geometry` | `aurora-topbar` | Lit px in physical notch `[1286..1594]` | Date / Time Gap |
|---|---|---:|---:|---|---|---|---:|---|
| 100% | `2880x1864@60` | `1.0x` | `1.000x` | `2880x1864` | invariant | `state=1.0`, err `""` | `0` | `17.0 / 17.0` log px |
| 125% | `2304x1492@60` | `1.0x` | `1.250x` | `2304x1492` | invariant | `state=1.0`, err `""` | `0` | `18.0 / 18.0` log px |
| 150% | `3840x2484@60` | `2.0x` | `1.500x` | `1920x1242` | invariant | `state=1.0`, err `""` | `0` | `18.0 / 17.5` log px |
| 175% | `3312x2144@60` | `2.0x` | `1.739x` | `1656x1072` | invariant | `state=1.0`, err `""` | `0` | `18.0 / 17.5` log px |
| 200% | `2880x1864@60` | `2.0x` | `2.000x` | `1440x932` | invariant | `state=1.0`, err `""` | `0` | `17.5 / 17.0` log px |

### `j700` (Neo — Cutout-less Bar, native `2408x1506`)
- All 5 effective scales (`100/125/150/175/200%`: `2408x1506@1x`, `1928x1204@1x`, `3212x2008@2x`, `2768x1732@2x`, `2408x1506@2x`): `capture_privacy_indicator=kernel`, crisp centered clock, 0 clipping.
- Follow-up fix for cutout-less `capture_indicator` scaling under DCP-scaled virtual modes: `fedora-aurora#798`, `alarm-aurora#697`, `nixos-aurora#517` + ABI doc `linux#6117`.
