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

## GNOME frame timing

On the same J615 boot we toggled the overview five times, ran a GTK progress animation for nine seconds and restored the overview. The client exited successfully with 486 frames and zero pending. The trace retained all 568 submit and 568 completion events. Both saved boot image hashes still matched.

We excluded one second at each end of the GTK run, selected frame records by tick time and counted distinct positive presentation timestamps. Rate is the number of intervals divided by the time from first to last timestamp. We also counted display controller swap completions inside that window.

| Measurement | J615 | J713 control |
| --- | ---: | ---: |
| Window (ms) | 7004.429 | 7015.277 |
| Unique presentation timestamps | 419 | 419 |
| Presentation rate (Hz) | 59.86 | 59.86 |
| Presentation gaps over 25 ms | 1 | 1 |
| Longest presentation gap (ms) | 33.360 | 33.212 |
| Swap completions | 419 | 420 |
| Swap completion rate (Hz) | 59.86 | 59.86 |

Within the first 400 ms of each overview toggle, the longest gap between consecutive completions on J615 was 50.015, 33.300, 16.686, 16.677 and 16.680 ms respectively. J713 also had a roughly 50 ms gap on the first toggle. Neither GNOME run showed sustained 30–40 Hz delivery. The two machines differ in panel resolution and Mesa version. This comparison cannot establish KWin performance or optical latency.
