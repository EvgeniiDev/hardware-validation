# Desktop frame pacing and hardware cursor on the MacBook Neo (J700, T8140)

18 December 2026, Fedora 45, OS and system firmware 27.2. All three runs used the saved EDGE kernel and Stage 2 with default kernel arguments (`boot_id` prefix `1519095f`). Linux `7.3.0+` at `07adaadd88ab` had image SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`. Aura `dev-8785b07e4bf4` had Stage 2 (`boot-ctxr.bin`) SHA-256 `b54decfbe057b65d5fb747fcb3c7fe46fefbfa4ace641703abc21ae4698213fa` and `boot.bin` SHA-256 `f14a0332dbf6654d1f1bac3a975bf0bba1cc79fbe26a9a975762f85925eadf18`.

## What ran

Native GNOME Wayland on the internal 59.981 Hz panel (`eDP-1`, 2408x1506, GDK integer scale 2) via `work/desktop-smooth/v2` (`SHA256SUMS` `7dd78156`), running `control`, `pointer` (Mutter RemoteDesktop relative horizontal motion over a static full-screen window, 1000 requests over 7.991 s, largest request gap 31.209 ms), and `gpu` (`glmark2-wayland --size 800x600 --benchmark build:use-vbo=true`).

Live device tree and DRM plane enumeration:

- `dcp@412e00000` (internal): `apple,iomfb-surfaces = [0]`, `apple,camera-indicator-surface = [1]`
- `dcp@416e00000` (external): `apple,iomfb-surfaces` absent, `apple,camera-indicator-surface` absent
- DRM cursor planes: **0 cursor planes** (`0/232` active samples in `control`, `0/497` in `pointer`, `0/174` during pointer motion, `0/482` in `gpu`). Mutter falls back to software cursor compositing on the primary plane.

## Measurements

Successive `iomfb_swap_complete` intervals from monotonic kernel tracefs (`>1.5` refresh periods = `>25.0 ms` at 60 Hz):

| Run / Phase | Intervals | Hz | p50 (ms) | p90 (ms) | p99 (ms) | max (ms) | Gaps >1.5p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Control `overview0` | 15 | 52.92 | 16.670 | 16.698 | 50.037 | 50.037 | 1 |
| Control `overview1` | 15 | 56.23 | 16.675 | 16.932 | 33.359 | 33.359 | 1 |
| Control `overview2` | 15 | 59.99 | 16.669 | 16.708 | 16.725 | 16.725 | 0 |
| Control `overview3` | 15 | 59.99 | 16.675 | 16.691 | 16.693 | 16.693 | 0 |
| Control `animation` DCP | 419 | 59.84 | 16.672 | 16.677 | 16.687 | 33.344 | 1 |
| Control GTK presented | 416 | 59.55 | 16.671 | 16.678 | 16.715 | 33.359 | 3 |
| Pointer `overview0..3` | 15 each | 59.96–59.97 | 16.669–16.676 | 16.686–16.712 | 16.725–16.742 | 16.742 | 0, 0, 0, 0 |
| Pointer `app_open` | 20 | 59.99 | 16.673 | 16.683 | 16.695 | 16.695 | 0 |
| Pointer `animation` DCP | 417 | 59.70 | 16.671 | 16.677 | 16.695 | 50.007 | 1 |
| Pointer GTK presented | 415 | 59.41 | 16.671 | 16.677 | 16.701 | 50.006 | 3 |
| Pointer motion DCP | 418 | 59.84 | 16.672 | 16.677 | 16.819 | 33.347 | 1 |
| GPU `overview0..3` | 15 each | 59.96–59.98 | 16.670–16.674 | 16.686–16.710 | 16.701–16.770 | 16.770 | 0, 0, 0, 0 |
| GPU `app_open` | 20 | 59.99 | 16.670 | 16.683 | 17.738 | 17.738 | 0 |
| GPU `animation` DCP | 418 | 59.84 | 16.672 | 16.676 | 16.780 | 33.366 | 1 |
| GPU GTK presented | 419 | 59.84 | 16.672 | 16.676 | 16.780 | 33.367 | 1 |

GPU baseline (`glmark2-wayland --size 800x600 --benchmark build:use-vbo=true`, `GL_RENDERER: zink Vulkan 1.4(Apple A18 Pro (G17P B1) (AURORA_BOREALIS))`): **10397 FPS** (`FrameTime: 0.096 ms`), `0/482` hardware cursor active samples.

All three runs produced byte-identical `dmesg` buffers (0 new kernel/DCP/GPU faults during capture), `SELinux=Enforcing`, 0 failed systemd units, and unchanged saved baseline images before and after.

## Open checks

- Hardware cursor plane exposure on J700 (`dcp@412e00000` currently exposes `[0]` primary + `[1]` camera indicator and 0 DRM cursor planes; tracked with `aurora-silicon/linux#5668`).
- Native KDE Plasma / KWin session measurements and window-drag pacing remain open.
