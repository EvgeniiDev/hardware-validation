# Desktop frame pacing and hardware cursor on the 16-inch M4 Pro MacBook Pro (J616s)

18 December 2026, Fedora 45, OS and system firmware 27.2. Both runs used the [saved EDGE kernel and Stage 2](20261215-promote-07adaadd.md) with default arguments (`boot_id` prefix `05465f90`). Linux `7.3.0+` at `07adaadd88ab` had image SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`. Aura `dev-8785b07e4bf4` had Stage 2 (`boot-ctxr.bin`) SHA-256 `a8729cf9c99b82f691a28d6b259abc8dfd7b0ab3b3ed28a0a88c4ab7934a4bb0`.

## What ran

Native GNOME 51.1 (`mutter 51.1-31.fc45.aurora`) on the internal 120.0 Hz panel (`eDP-1`, GDK integer scale 2) via `work/desktop-smooth/v2` (`7dd78156`), running `control`, `pointer` (Mutter RemoteDesktop relative horizontal motion over a static full-screen window, 1000 requests over 7.991 s), and `gpu` (`glmark2-wayland --size 800x600 --benchmark build:use-vbo=true`).

Live device tree and DRM plane enumeration (`/dev/dri/card2`):

- `dcp@402e00000` (internal): `apple,iomfb-surfaces = [1, 1, 0, 0]`, `apple,camera-indicator-surface = [3]`
- `dcp@3a2e00000` and `dcp@602e00000` (external): `apple,iomfb-surfaces = [1, 1, 0, 0]`, camera indicator absent
- DRM planes: 3 primary (`type=1`), 3 overlay (`type=0`), **0 cursor planes (`type=2`)** (`0/231` active samples in control, `0/495` in pointer, `0/174` during pointer motion). Because `appledrm` exposes no `DRM_PLANE_TYPE_CURSOR`, Mutter falls back to software cursor compositing on the primary plane.

## Measurements

Successive `iomfb_swap_complete` intervals from monotonic kernel tracefs (`>1.5` refresh periods = `>12.5 ms` at 120 Hz):

| Run / Phase | Intervals | Hz | p50 (ms) | p99 (ms) | max (ms) | Gaps >1.5p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Control `overview0` | 30 | 110.77 | 8.333 | 25.030 | 25.030 | 2 |
| Control `overview1` | 30 | 114.29 | 8.333 | 20.875 | 20.875 | 1 |
| Control `overview2` | 30 | 120.04 | 8.333 | 8.338 | 8.338 | 0 |
| Control `overview3` | 30 | 120.03 | 8.332 | 8.347 | 8.347 | 0 |
| Control `app_open` | 37 | 120.01 | 8.333 | 8.357 | 8.357 | 0 |
| Control `animation` DCP | 840 | 120.00 | 8.333 | 8.358 | 8.370 | 0 |
| Control GTK presented | 841 | 120.00 | 8.333 | 8.358 | 8.370 | 0 |
| Pointer `overview0..3` | 30 each | 118.05–120.03 | 8.333 | 8.345–12.506 | 12.506 | 1, 0, 0, 0 |
| Pointer `app_open` | 42 | 120.03 | 8.332 | 8.350 | 8.350 | 0 |
| Pointer `animation` DCP | 838 | 119.79 | 8.333 | 8.391 | 20.857 | 1 |
| Pointer GTK presented | 838 | 119.79 | 8.333 | 8.394 | 20.858 | 1 |
| Pointer motion DCP | 838 | 119.93 | 8.333 | 8.368 | 12.529 | 1 |
| GPU `overview0..3` | 30 each | 118.06–120.03 | 8.332–8.333 | 8.341–12.600 | 12.600 | 1, 0, 0, 0 |
| GPU `app_open` | 37 | 120.02 | 8.333 | 8.400 | 8.400 | 0 |
| GPU `animation` DCP | 838 | 119.71 | 8.334 | 8.837 | 24.463 | 1 |
| GPU GTK presented | 838 | 119.71 | 8.333 | 8.837 | 24.463 | 1 |

GPU baseline (`glmark2-wayland --size 800x600 --benchmark build:use-vbo=true`, `GL_RENDERER: Apple M4 Pro (G16S B1)`): **5621 FPS** (`FrameTime: 0.178 ms`), `0/483` hardware cursor active samples.

All three runs recorded zero kernel warnings or errors in streamed `dmesg`, zero failed systemd units, and unchanged saved baseline images before and after.

## Open checks

- Hardware cursor plane is currently unexposed (`0` `DRM_PLANE_TYPE_CURSOR` planes; software cursor drives primary swaps at 119.93 Hz). Enabling hardware cursor scanout on capable DCP engines (`aurora-silicon/linux#5668` + `#5663`) is required to eliminate Mutter's HW-cursor fallback.
- Native KDE Plasma / KWin session measurements and window-drag pacing remain open.
