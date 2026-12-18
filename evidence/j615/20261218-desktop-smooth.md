# Desktop frame pacing and hardware cursor on the 15-inch M3 MacBook Air (J615)

18 December 2026, Fedora 45, OS and system firmware 27.2. One run used the saved EDGE kernel and Stage 2 with default arguments (`boot_id` prefix `5673a0f1`). Linux `7.3.0+` at `07adaadd88ab` had image SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`. Aura `dev-8785b07e4bf4` had `stage2.bin` SHA-256 `35147ed8e0be835526fdd43d934f39d06563f68efbac2e94e5ba31f20fc7af1d`.

## What ran

Native GNOME 51.1 (`mutter 51.1-31.fc45.aurora`) on the internal 60.0 Hz panel (`eDP-1`, GDK integer scale 2) via `work/desktop-smooth/v2` (`7dd78156`), running `control` once (HANDSON-ROLL GO 13:02, wrapper manifest `d6fe2de9`). The pointer and GPU modes were not run. A first attempt at 13:00 stopped before any probe because the wrapper passed an unresolvable ssh alias; it changed nothing on the Mac.

Live device tree and DRM enumeration: `dcp@28ec00000` has `apple,camera-indicator-surface = [3]`; `dcp@31ac00000` has `apple,iomfb-surfaces = [1, 1, 0, 1]` with no camera indicator. **No `DRM_PLANE_TYPE_CURSOR` plane is exposed** (`0/233` active cursor samples), so Mutter composites the cursor in software on the primary plane.

## Measurements

Successive `iomfb_swap_complete` intervals from monotonic kernel tracefs (`>1.5` refresh periods = `>25 ms` at 60 Hz):

| Phase | Intervals | Hz | p50 (ms) | p99 (ms) | max (ms) | Gaps >1.5p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `overview0` | 15 | 60.03 | 16.666 | 16.679 | 16.679 | 0 |
| `overview1` | 15 | 60.01 | 16.666 | 16.682 | 16.682 | 0 |
| `overview2` | 15 | 60.01 | 16.668 | 16.677 | 16.677 | 0 |
| `overview3` | 15 | 60.00 | 16.666 | 16.687 | 16.687 | 0 |
| `app_open` | 16 | 60.01 | 16.666 | 16.684 | 16.684 | 0 |
| `animation` DCP | 419 | 60.00 | 16.667 | 16.684 | 16.705 | 0 |
| GTK presented | 419 | 60.00 | 16.667 | 16.685 | 16.700 | 0 |

The saved baseline was verified identical before and after (boot, kernel, saved entry, Stage 2 and image hashes, Enforcing, zero failed units). Raw logs stay private (`traces/perf/20261218-j615-desktop-smooth/control-130241`).

An earlier GNOME run on the same board ([20261218-gnome-baseline.md](20261218-gnome-baseline.md)) measured 59.86 Hz with one 33.36 ms gap. This run saw no gap over 1.5 periods; the difference is the timing window and tracing method, not a change in the kernel.

## Open checks

- Hardware cursor plane is not exposed (`0` cursor planes). Enabling it needs `aurora-silicon/linux#5668` + `#5663`; the row stays partial until then.
- Pointer motion, window drag, GPU baseline and a native KDE session were not measured here.
- The panel is 60 Hz; no refresh-rate claim beyond that.
