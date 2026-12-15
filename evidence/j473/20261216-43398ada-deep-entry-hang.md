# J473 (Mac mini M2): deep sleep hangs on entry with 43398ada (main 3700f076 + #6313)

Date: 2026-12-16 (AEDT). Board: j473. Firmware 27.2. Stage 2: aura dev-8785b07e4bf4.

## Summary

| Kernel | DTB | Deep sleep (rtcwake, PMU RTC rtc1) | Result |
|---|---|---|---|
| 07adaadd88ab (saved default, `7.3.0+`) | saved | 1 x 60 s, journal flushed first | PASS: suspend entry +1, exit +1, success +1, fail 0, same boot, Ethernet back at 1000 Mb/s |
| 43398ada4fb7 (`#6313` merged with main `3700f076`) | kit DTB (adds `wakeup-source` on wifi0) | 1 x 15 s | HANG: no wake, hardware watchdog reset after ~73 s |
| 43398ada4fb7 | saved DTB (byte-identical to saved Stage 2) | 1 x 60 s, journal flushed first | HANG: no wake, hardware watchdog reset after ~74 s |
| 3700f0768836 (main alone, without #6313; same config) | saved DTB | 1 x 60 s, journal flushed, netconsole + pm_debug_messages + pm_print_times | HANG: same; netconsole's last line is `Freezing remaining freezable tasks completed` |
| 3700f0768836 | saved DTB | 1 x 60 s, netconsole; before the sleep: Ethernet wake off (`wol d`, tg3 and its root port `power/wakeup` disabled) AND the ASMedia xHCI (USB-A and front USB-C) unbound, both read back | no completed sleep: netconsole again stops at `Freezing remaining freezable tasks completed`; next boot's journal starts ~74 s after the sleep write |

The reset comes ~73 s after the write to `/sys/power/state` with both a 15 s and a 60 s RTC alarm. So the kernel stops while entering deep sleep, not on resume. Even with `journalctl --flush` and `sync` right before the sleep, the trial boot's journal never shows `PM: suspend entry (deep)`. pstore is empty.

The A/B rules out the device-tree change (`#6328`, `wakeup-source` on the J473 Wi-Fi node) as the cause: the kernel hangs with the saved DTB as well. The regression is in the kernel side of 07adaadd..43398ada.

Before the sleep, both trial boots passed every awake row: boot completes, udev settle 2.3-4.5 s, no D-state threads, no stuck start jobs, no hung tasks, GPU smoke 3/3, compute 4/4, Wi-Fi and Bluetooth up.

## Split (main without #6313)

Main 3700f076 on its own hangs the same way, so the regression is in main between 07adaadd and 3700f076, not in #6313 (Touch ID). With netconsole streaming to the lab host, the last received lines are `PM: suspend entry (deep)`, the filesystem sync, a console switch, then the freezer finishing (`Freezing user space processes completed`, `Freezing remaining freezable tasks completed`). No device prepare/suspend callback line arrives. The planned `pm_async=0` run was dropped: on a J274 (M1 Mac mini) main hangs the same way with `pm_async` 0 or 1, while J413 and J316s laptops pass deep sleep on a main that contains 3700f076. That points at something only the desktops have.

## Desktop-only devices disabled

The fourth run removed both desktop-only devices before the sleep: the tg3 Ethernet wake path (Wake-on-LAN off, wakeup disabled on the NIC and its PCIe root port) and the ASMedia xHCI PCI function (driver unbound). The flash drive on that controller was idle and unmounted first. Main still did not complete the sleep: netconsole again stops at freezer completion, and the next boot's journal starts ~74 s after the sleep write. So disabling the Ethernet wake path and unbinding the ASMedia controller together did not restore the sleep. tg3 itself stayed bound (it carries the netconsole), so this does not rule out every interaction with those devices. Where the stop happens and what restarts the Mac are still unconfirmed.

Both hanging minis have a live USB4 host-to-host peer on a Thunderbolt port. On J473 that peer is a J616s used as the lab tether. The passing laptops have none. The peer link drops ~25-40 ms after `PM: suspend entry (deep)` on both the failing main kernel and the passing saved kernel. So the drop happens in both cases; what follows it may not. Next: one run with the USB4 controller (CIO) driver unbound before the sleep. If that passes, revert-test the Thunderbolt suspend changes in 07adaadd..3700f076; if it still hangs, bisect.

## Method

- Trial 1 (run `c43398v2-12160208`): guarded one-shot Stage 2 (aura-try) carrying the kit DTB, plus a grub one-shot of the kit kernel. The saved default was untouched.
- Trial 2 (run `ab43398-12160251`): kernel-only grub one-shot on the saved Stage 2. The composed Stage 2 with the saved-equivalent DTB was byte-identical to the live one.
- Guards: fleet dead-man, systemd hardware watchdog (60 s), a USB-C tether VDM recovery watcher, and a witness lane (HANDSON-DRIVER) gating every step.
- Both trials returned to the saved default on their own after the watchdog reset. No VDM recovery was needed.
- Baseline: the saved default, same Mac, same tether, same procedure.

## Status

- The `deep-sleep` cell stays working for the saved default 07adaadd (re-verified 2026-12-16 02:29).
- The main candidate stays held until J473 deep sleep passes on it.
- Next: main 3700f076 with the USB4 controller unbound before the sleep, then a revert test or a bisect. Tracked in linux#6455.

Traces (lab store): `traces/boot/20261216-j473-43398ada/` (runs `j473-c43398v2-12160208`, `j473-ab43398-12160251`, `j473-m3700-12160334` and `j473-m3700x-12160422` with `netconsole.log`, `saved-deep-baseline-0230` with the saved kernel's peer lines).
