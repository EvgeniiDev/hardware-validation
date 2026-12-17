# J615 desktop GPU baseline, 18 December 2026

On Fedora 45 with firmware 27.2, kernel 07adaadd88ab (7.3.0+) and Aura dev-8785b07e4bf4, the running Wayland session had an active 2880 × 1864 mode at 60 Hz. The panel reported brightness 20. GNOME Shell had Aurora DRM file descriptors with nonzero vertex engine time. Animations were enabled.

The read-only inventory queried DRM state, process counters, RPM versions and GNOME settings. The first attempt stopped at an unavailable devfreq tracepoint format. The second skipped missing format files and completed. Both boot image hashes matched the saved baseline before and after the completed inventory. No input, screenshot or window contents were collected.

| Installed component | J615 | J713 comparison |
| --- | --- | --- |
| GNOME Shell | 51.1-1.fc45.aurora13 | 51.1-1.fc45.aurora13 |
| Mutter | 51.1-31.fc45.aurora | 51.1-31.fc45.aurora |
| Mesa Aurora DRI | 26.3.0-46.fc45.aurora | 27.0.0-8.fc45.aurora |
| Active panel mode | 2880 × 1864 at 60 Hz | 2560 × 1664 at 60 Hz |

These snapshots do not measure frame delivery, cursor latency or KWin behavior. The [earlier headless rendering and readback results](20261217-signed-alarm.md) remain the basis for GPU functionality on this kernel.
