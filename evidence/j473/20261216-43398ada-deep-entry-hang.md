# J473 (Mac mini M2): deep sleep hangs on entry with 43398ada (main 3700f076 + #6313)

Date: 2026-12-16 (AEDT). Board: j473. Firmware 27.2. Stage 2: aura dev-8785b07e4bf4.

## Summary

| Kernel | DTB | Deep sleep (rtcwake, PMU RTC rtc1) | Result |
|---|---|---|---|
| 07adaadd88ab (saved default, `7.3.0+`) | saved | 1 x 60 s, journal flushed first | PASS: suspend entry +1, exit +1, success +1, fail 0, same boot, Ethernet back at 1000 Mb/s |
| 43398ada4fb7 (`#6313` merged with main `3700f076`) | kit DTB (adds `wakeup-source` on wifi0) | 1 x 15 s | HANG: no wake, hardware watchdog reset after ~73 s |
| 43398ada4fb7 | saved DTB (byte-identical to saved Stage 2) | 1 x 60 s, journal flushed first | HANG: no wake, hardware watchdog reset after ~74 s |

The reset comes ~73 s after the write to `/sys/power/state` with both a 15 s and a 60 s RTC alarm. So the kernel stops while entering deep sleep, not on resume. Even with `journalctl --flush` and `sync` right before the sleep, the trial boot's journal never shows `PM: suspend entry (deep)`. pstore is empty.

The A/B rules out the device-tree change (`#6328`, `wakeup-source` on the J473 Wi-Fi node) as the cause: the kernel hangs with the saved DTB as well. The regression is in the kernel side of 07adaadd..43398ada.

Before the sleep, both trial boots passed every awake row: boot completes, udev settle 2.3-4.5 s, no D-state threads, no stuck start jobs, no hung tasks, GPU smoke 3/3, compute 4/4, Wi-Fi and Bluetooth up.

## Method

- Trial 1 (run `c43398v2-12160208`): guarded one-shot Stage 2 (aura-try) carrying the kit DTB, plus a grub one-shot of the kit kernel. The saved default was untouched.
- Trial 2 (run `ab43398-12160251`): kernel-only grub one-shot on the saved Stage 2. The composed Stage 2 with the saved-equivalent DTB was byte-identical to the live one.
- Guards: fleet dead-man, systemd hardware watchdog (60 s), a USB-C tether VDM recovery watcher, and a witness lane (HANDSON-DRIVER) gating every step.
- Both trials returned to the saved default on their own after the watchdog reset. No VDM recovery was needed.
- Baseline: the saved default, same Mac, same tether, same procedure.

## Status

- The `deep-sleep` cell stays working for the saved default 07adaadd (re-verified 2026-12-16 02:29).
- The main candidate stays held until J473 deep sleep passes on it.
- Next: split main `3700f076` alone vs main + `#6313`, with netconsole and `pm_debug_messages` / `pm_print_times` instrumentation, to find the last device or step reached.

Traces (lab store): `traces/boot/20261216-j473-43398ada/` (runs `j473-c43398v2-12160208`, `j473-ab43398-12160251`, `saved-deep-baseline-0230`).
