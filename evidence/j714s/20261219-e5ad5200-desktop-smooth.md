# J714s desktop frame pacing and cursor (GNOME Wayland)

19 December 2026. Kernel `e5ad5200035c3c17ee2f90e7a7be6af5b41b91c0` (linux-aurora 7.3.0.aurora1-73), Aura stage2 1.0.0b21.3, OS FW 27.2, default cmdline.
GNOME 51.1, `mutter-aurora 51.1.aurora10-1`, Mesa 27.0.0-devel (`GL_RENDERER: Apple M5 Pro (G17S B1)`).

Displays (Mutter DisplayConfig):
- `eDP-1` internal Apple panel, 3024x1964 @ 120.000 Hz, refresh-rate-mode variable (VRR), scale 2
- `DP-2` Dell U2723QE over USB-C DisplayPort, 3840x2160 @ 59.997 Hz, scale 1.5, primary

## Method

No root, so no tracefs. `20261219-e5ad5200-framepace.py` opens a fullscreen GTK4 window on one monitor (`fullscreen_on_monitor`), animates a moving bar every frame for 10 s and records `GdkFrameTimings` presentation times (the compositor's presentation feedback). The table shows successive intervals. A gap is an interval over 1.5 times the median.

Pointer runs: the owner moved the pointer continuously over the measured screen (trackpad on eDP-1, mouse on DP-2).

## Results

| Run | Intervals | Hz | p50 (ms) | p99 (ms) | max (ms) | Gaps >1.5p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Internal eDP-1, 120 Hz VRR, pointer still | 1193 | 119.65 | 8.335 | 8.722 | 24.959 | 2 |
| Internal eDP-1, pointer moving | 1177 | 118.2 | 8.335 | 12.505 | 33.06 | 13 |
| External DP-2, 60 Hz, pointer still | 595 | 59.79 | 16.667 | 17.074 | 33.304 | 2 |
| External DP-2, pointer moving (run 1) | 548 | 54.89 | 16.673 | 33.469 | 66.696 | 48 |
| External DP-2, pointer moving (controlled run) | 506 | 50.94 | 16.675 | 33.516 | 33.714 | 90 |

- Internal panel: steady 120 Hz. Pointer motion adds a few 12.5 ms steps (80 Hz VRR ticks), as J616s reported with the software cursor.
- **External 60 Hz monitor: pointer motion drops the animation to 51-55 Hz, with 9-18 % of frames shown twice (33 ms).** With the pointer still, the same monitor holds 59.8 Hz. The likely cause is the software cursor: with no VRR to absorb cursor-only commits, they push application frames to the next vblank.
- Hardware cursor: not in use. GNOME Shell journal at login: `Couldn't find suitable cursor plane format for /dev/dri/card1, disabling HW cursor`. The `aurora-silicon/linux#5668` cursor-plane work is not in this kernel.
- GPU baseline `glmark2-wayland --size 800x600 --benchmark build:use-vbo=true`: **12483 FPS** (0.080 ms).
- By eye (owner): overview open/close x5, workspace switching and window dragging on both screens showed no visible stutter.

## Open

- Hardware cursor plane (`#5668`); re-run the external pointer case once it lands.
- KDE Plasma / KWin not tested.
