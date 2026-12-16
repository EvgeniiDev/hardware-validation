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
| 3700f0768836 | saved DTB | 1 x 60 s, netconsole; Ethernet and xHCI at defaults, the USB4 controller driver (`thunderbolt-apple-acio` on the CIO carrying the peer) unbound before the sleep and read back | no completed sleep: netconsole stops right after the freezer and the console switch; next boot's journal starts ~74 s after the sleep write |
| 1cc5e411b65a (3700f076 + a debug-only commit giving each sleep stage a distinct watchdog timeout: 150/110/97/43 s) | saved DTB | 1 x 60 s, no netconsole, default log level, nothing unbound | no completed sleep: sleep written 19:34:59.7 UTC, next kernel boot stamped 19:36:13.8 UTC (74 s), same as before |
| 3700f0768836 | saved DTB | 1 x 60 s, no netconsole, default log level, `pm_async=0` for that boot only (read back) | no completed sleep: sleep written 20:15:32.3 UTC, next kernel boot stamped 20:16:46.8 UTC (74.6 s) |
| a3fa2580af75 (bisect first-parent #116) | saved DTB | 1 x 60 s, uninstrumented, default log level; config = 3700f076 control with only `KUNIT_ALL_TESTS`, `DRM_APPLE_DISPLAY_KUNIT_TEST` (and promptless `IWLWIFI_KUNIT_TESTS`) off, needed to link this midpoint | no completed sleep: sleep written 21:10:16 UTC, next kernel boot stamped 21:11:30.8 UTC (about 74 s) |
| f47ec91ae4f8 (bisect first-parent #58) | saved DTB | same as #116 (same config delta) | **completed sleep**: `PM: suspend entry (deep)` 21:49:18 UTC, `back from sleep` and `PM: suspend exit` 21:50:20 UTC on the same boot, success 0 to 1, fail 0, entry to exit 62.05 s. The Bluetooth keyboard was not connected at the first post-wake read and its event node came back about 24 s later; recorded only |
| c6fde246dcb2 (bisect first-parent #87) | saved DTB | same as #116 | no completed sleep: sleep written 23:28:47.8 UTC, next kernel boot stamped 23:30:01.8 UTC (74.0 s) |
| bc551eeef646 (bisect first-parent #73) | saved DTB | same as #116 | no completed sleep: sleep written 00:08:25.0 UTC, next kernel boot stamped 00:09:39.8 UTC (74.8 s) |
| f4c0bd099764 (bisect first-parent #66, the #6255 merge) | saved DTB | same as #116 | no completed sleep: sleep written 00:48:03.1 UTC, next kernel boot stamped 00:49:16.8 UTC (73.8 s) |
| 8537edfad77b (main with linux#6515 and #6516) | saved DTB | fleet config, three cycles planned | no completed sleep on cycle 1: sleep written 01:58:17.7 UTC, next kernel boot stamped 01:59:32.8 UTC (75.2 s); awake GPU, compute and boot checks passed before it |

The reset comes ~73 s after the write to `/sys/power/state` with both a 15 s and a 60 s RTC alarm. So the kernel stops while entering deep sleep, not on resume. Even with `journalctl --flush` and `sync` right before the sleep, the trial boot's journal never shows `PM: suspend entry (deep)`. pstore is empty.

The A/B rules out the device-tree change (`#6328`, `wakeup-source` on the J473 Wi-Fi node) as the cause: the kernel hangs with the saved DTB as well. The regression is in the kernel side of 07adaadd..43398ada.

Before the sleep, both trial boots passed every awake row: boot completes, udev settle 2.3-4.5 s, no D-state threads, no stuck start jobs, no hung tasks, GPU smoke 3/3, compute 4/4, Wi-Fi and Bluetooth up.

## Split (main without #6313)

Main 3700f076 on its own hangs the same way, so the regression is in main between 07adaadd and 3700f076, not in #6313 (Touch ID). With netconsole streaming to the lab host, the last received lines are `PM: suspend entry (deep)`, the filesystem sync, a console switch, then the freezer finishing (`Freezing user space processes completed`, `Freezing remaining freezable tasks completed`). No device prepare/suspend callback line arrives. The planned `pm_async=0` run was dropped: on a J274 (M1 Mac mini) main hangs the same way with `pm_async` 0 or 1, while J413 and J316s laptops pass deep sleep on a main that contains 3700f076. That points at something only the desktops have.

## Desktop-only devices disabled

The fourth run removed both desktop-only devices before the sleep: the tg3 Ethernet wake path (Wake-on-LAN off, wakeup disabled on the NIC and its PCIe root port) and the ASMedia xHCI PCI function (driver unbound). The flash drive on that controller was idle and unmounted first. Main still did not complete the sleep: netconsole again stops at freezer completion, and the next boot's journal starts ~74 s after the sleep write. So disabling the Ethernet wake path and unbinding the ASMedia controller together did not restore the sleep. tg3 itself stayed bound (it carries the netconsole), so this does not rule out every interaction with those devices. Where the stop happens and what restarts the Mac are still unconfirmed.

Both hanging minis have a live USB4 host-to-host peer on a Thunderbolt port. On J473 that peer is a J616s used as the lab tether. The passing laptops have none. The peer link drops ~25-40 ms after `PM: suspend entry (deep)` on both the failing main kernel and the passing saved kernel. So the drop happens in both cases; what follows it may not. A fifth run unbound the USB4 controller driver from the CIO that carries the peer, with everything else at defaults. The sleep still did not complete, so removing the peer did not restore it either. Stop point and restart source remain unconfirmed.

The netconsole runs also showed the display controller (DCP) doing an HDMI modeset during the suspend console switch. The passing saved kernel shows no console takeover at deep entry, and the netconsole runs raised the console log level, which makes fbcon take over. That modeset is most likely a side effect of the instrumentation, not part of the failure.

## Stage probe

A debug-only build of 3700f076 gave each Apple sleep stage its own watchdog timeout (150 s at `.begin`, 110 s at `.prepare`, 97 s at the commit, 43 s on resume). Run at the default log level with no instrumentation, it reset at the same 74 s after the sleep write as every earlier run. None of the stage timeouts matches that; the everyday 60 s hardware watchdog plus ~14 s of firmware boot does. The everyday watchdog uses the same timer that `.begin` reprograms, so the stop most likely comes before the platform `.begin` writes its timeout. With `pm_async=0` the hang is the same, so the asynchronous suspend changes are not the trigger on J473 either. Next: a bisect of 2a26332f..3700f076 (07adaadd is 2a26332f plus one GPU commit).

## Method

- Trial 1 (run `c43398v2-12160208`): guarded one-shot Stage 2 (aura-try) carrying the kit DTB, plus a grub one-shot of the kit kernel. The saved default was untouched.
- Trial 2 (run `ab43398-12160251`): kernel-only grub one-shot on the saved Stage 2. The composed Stage 2 with the saved-equivalent DTB was byte-identical to the live one.
- Guards: fleet dead-man, systemd hardware watchdog (60 s), a USB-C tether VDM recovery watcher, and a witness lane (HANDSON-DRIVER) gating every step.
- Both trials returned to the saved default on their own after the watchdog reset. No VDM recovery was needed.
- Baseline: the saved default, same Mac, same tether, same procedure.

## Status

- The `deep-sleep` cell stays working for the saved default 07adaadd (re-verified 2026-12-16 02:29).
- The main candidate stays held until J473 deep sleep passes on it.
- Bisect: a3fa2580 (first-parent #116 of 232) is bad, so the change is in first-parent #1..#115 (#116 itself only adds the disabled drm/aurora driver and a clpc probe-defer tweak). f47ec91a (#58) is good; c6fde246 (#87) and bc551eee (#73) are bad, so it is in #59..#73. #71 to #73 change only device trees and every row boots the saved device tree, so in code terms it is in #59..#70. f4c0bd09 (#66, the linux#6255 merge) is also bad, so it is in #59..#66, and linux#6255 (b5b8070a, first present at #66) matches the J274 bisect behind linux#6515. Main 8537edfa, which has linux#6515 and #6516, still fails the same way, so linux#6515 does not fix J473; the bisect continues inside #59..#66. d7cf5f55 (#62) is good: deep entry 02:37:53 UTC, wake 02:38:55 UTC, same boot. So the first bad merge is in #63..#66. #63 changes MAINTAINERS plus the sleep KUnit test and its kunitconfig (KUnit tests are off in the bisect config). #64 changes the DCP parser and the display-gate driver; #65 changes the display crossbar driver and a T6021 device tree. 413a163d (#65) is good: one deep cycle at the default log level (printk 3 4 1 7, console_suspend Y, pm_async 1, no netconsole), rtcwake 60 s, entry 03:26:50 UTC, exit 03:27:53 UTC (62.85 s), committed=1, failed=0, same boot; devices suspended in 0.577 s; the wake shows the same PCIe L2 timeout mask 0x7 as the good #62 wake; Bluetooth connections dropped from 2 to 0 at wake (also seen on #62) and the keyboard was back after the return to the saved default. With #65 good and f4c0bd09 (#66) bad, the first bad first-parent merge is #66, the linux#6255 merge. Which commit inside linux#6255 causes it has not been tested on hardware here. Tracked in linux#6455.


## Fix candidate linux#6550

First row, at the exact head ca4a576d (one commit on main a10276778e8a), with the same config as the failing main 8537edfa kit and the same kernel-only one-shot method. The trial reboot at 04:24:03 UTC did not come back: no SSH for 300 s, no self-reset, and no journal for any boot between the previous saved boot and the recovery boot. The USB-C tether watcher sent its one VDM reboot at 04:29:23 UTC and the Mac came back on the saved default; the return checks passed (same selectors, Stage 2 and device tree hashes, no trial paths, SELinux enforcing, no failed units). No sleep was attempted, so this row gives no result on the fix. The data does not separate an early boot hang of this kernel from a firmware-side restart stall during the reboot. The next row uses 8537edfa plus only the #6550 commit, since 8537edfa itself boots on this Mac.


Second row, 8537edfa plus only the #6550 commit (local cherry-pick 4e6131dd, same config as the failing 8537edfa kit, same 5948 modules and device tree): the kernel booted and completed **3 of 3 deep cycles** on the same boot at the default log level (rtcwake 60 s each; 63.09, 62.56 and 62.54 s in deep; committed=1 and failed=0 every cycle; devices suspended in 0.66 to 0.73 s; Ethernet back at 1 Gb/s within 2.4 s each time). The PCIe L2 timeout (mask 0x7) was logged on the first wake only. Bluetooth stayed powered; its connection count dropped from 2 at wake, as it did on the good #62 and #65 kernels. The return to the saved default passed. On the same config, main 8537edfa without the commit resets 75 s into the first cycle, so the #6550 change fixes the J473 deep-entry hang on that base. This is a result for 8537edfa plus the commit only. It does not cover the exact PR head on a10276778e8a, which did not boot in the first row, or current main.


## Current main d2bfecf5 (with #6550 merged)

Same config and method, kernel-only one-shot of main d2bfecf5. Three results, recorded separately:

- **Boot: PASS.** The Mac came back on the trial kernel 60 s after the reboot; root, udev and boot checks passed with no stuck tasks. udev settle took 23.8 s on this boot, against about 4.5 s on the 413a163d and 8537edfa-plus-#6550 boots.
- **Deep sleep: PASS, 3 of 3** on the same boot at the default log level (rtcwake 60 s each; 62.30, 62.33 and 62.30 s in deep; committed=1 and failed=0 every cycle; Ethernet back at 1 Gb/s within 3 s each time; PCIe L2 timeout on the first wake only).
- **Display: FAIL.** The HDMI display coprocessor (DCP at 0x231c00000) crashed during driver bind, about 20 s into the boot and before any sleep. Its firmware asserted right after the kernel logged that it could not match the DCPDPDevice service on endpoint 0x27, and HDMI stayed down for the rest of that boot (DPTX connect -5, a remote-port command timeout, and a failed warm restart, -62, after each wake). The 8537edfa-plus-#6550 boot logged the same unmatched-service line without a crash, and the saved kernel shows neither. One occurrence so far; cause not established. The 8537edfa..d2bfecf5 range adds asynchronous probing for tipd, the ATC PHY, rtkit-helper, the PMP report and the display subsystem (linux#6525 to #6529); those are the first things to test.

The return to the saved default passed and HDMI was back with no DCP crash on the saved boot.


## Release candidate 90175092

Main 90175092 (d2bfecf5 plus 16 merged PRs), same config and method, plain boot first. **Boot: FAIL.** After the one-shot reboot the Mac stayed silent for about six minutes. With the tether Mac in macOS, the recovery was a manual VDM reboot from the macOS side, which brought it back on the saved default (return checks passed, HDMI enabled with 31 modes). No journal exists for the trial boot and pstore is empty. No sleep was attempted. So far on this Mac, kernels on the 8537edfa base booted every time, while the later a10276 base has failed to boot twice (ca4a576d, 90175092) and booted once with an HDMI DCP crash (d2bfecf5). The asynchronous-probe changes (linux#6525 to #6529) entered between those bases and are being tested first, one at a time, starting with the display subsystem (#6529).


90175092 with only the #6528 merge reverted (pmp-report asynchronous probing, local 96c2ca0d) also **did not boot**: silent for 300 s, then the tether VDM reboot returned it to the saved default and the return checks passed. A USB4 peer monitor on the tether Mac never saw this Mac's Linux USB4 peer come back during the trial; on good boots it returns 20 to 40 s after the reboot. So this stop comes before Linux brings up the USB4 controller, or before Linux runs at all. Image size is ruled out (the padded kernel image is the same size on the good and failing kits). Next: 90175092 with all five asynchronous-probe merges reverted, two plain boots.


90175092 with all five asynchronous-probe merges reverted (#6525 to #6529, local 38c84916): **boot 1 PASS.** The Mac was back on the trial kernel 27 s after going down, the USB4 peer returned, and root/udev checks passed (udev settle 4.6 s). HDMI was connected and enabled with 31 modes, with no DCP crash. A second boot is pending.

To split the five, the next kernels were built on c7eccabb, the current main (which includes 90175092), with the same config. c7eccabb with only #6525 (tipd I2C asynchronous probing) and #6526 (ATC PHY asynchronous probing) reverted (local 6464beb9): **boot PASS.** It was back on the trial kernel 41 s after the reboot, root and udev checks passed, the GPU and compute smoke passed, and HDMI was connected with 31 modes and no DCP crash. Together with the #6528-only result, this places the boot failure in #6525 or #6526. Single reverts settled it. c7eccabb with only #6525 reverted (local 90b600df, which keeps #6526) **booted twice**, 40 s and 56 s after the reboot, with the USB4 peer back, HDMI connected with 31 modes and no DCP crash either time. c7eccabb with only #6526 reverted (local 4bcde258, which keeps #6525) **did not boot**: silent for 300 s, then the tether VDM reboot returned it to the saved default. **The J473 boot failure is caused by linux#6525 (asynchronous probing for the tipd I2C controllers).** Every kernel that failed to boot on this Mac contains it; every kernel on the a10276 base that booted lacks it. The release fix reverts only #6525 (linux#6602, whose tree is identical to the 90b600df kernel tested here).

### Why #6525 stops the boot (diagnostic rows on the failing kernel 4bcde258, which keeps #6525)

| Row | Change on the trial boot only | Result |
|---|---|---|
| snt | tps6598x.ko removed from the kit | **Booted** without tipd (no USB4 peer). A later manual insmod of the same asynchronous module (t = 104 s) worked: both controllers ready in about 20 ms, USB4 trained. |
| shung | `hung_task_panic=1` (`hung_task_timeout_secs=20` is not a boot parameter and was ignored) | **Booted slowly**: no kernel output from 11.7 s to 61.2 s, display bound only at 61.2 s, root mounted at 86 s. systemd-udevd in the initramfs used 76.8 s of CPU over 85.7 s, peak memory 229 MB (good boots: about 1.6 s over 6 s, 48 MB). Not a clean boot. |
| sdbg | tipd dynamic debug plus udev debug logging in the initramfs | **Did not boot**; the tether VDM reboot returned it at 300 s. Nothing persisted. |
| sbl | `rd.driver.blacklist=tps6598x` | **Booted without tipd.** The blacklist also applies after switch-root, so this is not a late load. |
| sinit | initramfs built without tps6598x.ko; the module stays in /lib/modules | **Booted cleanly** (down 26 s). tipd loaded asynchronously from the real root at 6.2 s, after both DCPs bound (1.56 s); udev normal; USB4 peer back; HDMI 31 modes. |

So the failure needs the asynchronous tipd probe to run inside the initramfs, before the display coprocessors bind. Every boot logs a firmware-node dependency cycle between the external DCP's Type-C routes and the two tipd connectors. The code reading that fits all rows: the two tipd controllers now probe concurrently, and both defer on the DCP route mux, which the external DCP registers late in its probe. Each deferral re-triggers deferred probing, so the two keep re-triggering each other, and every attempt registers and removes a power supply device. Meanwhile every module load waits for the asynchronous probes to finish, so the display and storage drivers loaded later stall. This explanation is not yet confirmed by a counter on a failing boot. Reverting #6525 (linux#6602) avoids it; a real fix would look up the muxes before registering any device and stop deferring on the DCP route.

## Fix candidate linux#6610

linux#6610 keeps the asynchronous probe. Before touching the controller or registering anything, each tipd probe looks up its role switch and connector mux and defers if either is missing. The i2c controllers also run their setup one at a time. Tested with the same diff on c7eccabb (b228f245). That base keeps #6525 and does not boot without the fix. tipd was in the initramfs on all three boots.

| Row | Result |
|---|---|
| sfix1 | **Booted** (down 42 s). Both tipd devices bound. DCPs bound at 1.67 s. initrd udevd 1.72 s CPU over 5.6 s, 46 MB peak. |
| sfix2 | **Booted**. DCPs bound at 1.65 s. initrd udevd 1.68 s CPU over 5.7 s. |
| sfix3 | **Booted** (down 26 s). DCPs bound at 1.55 s. initrd udevd 1.67 s CPU over 5.7 s, 51 MB peak. |

Each boot returned to the saved kernel and passed the return check. HDMI could not be checked because the sink was disconnected for all three rows. J413 and J313 rows are still to do.

**Separate item: the HDMI DCP crash also occurs on the saved kernel.** The saved 7.3.0+ boot that followed this trial crashed the HDMI DCP at driver bind (DCP crash, DPTX command timeouts, HDMI connect -5; the connector stayed disconnected with 0 modes). So the DCP crash seen on the d2bfecf5 boot is not specific to main or to the asynchronous-probe changes. It is an intermittent crash at bind that needs its own investigation, and it is tracked separately from the boot failure.

Traces (lab store): `traces/boot/20261216-j473-43398ada/` (runs `j473-c43398v2-12160208`, `j473-ab43398-12160251`, `j473-m3700-12160334`, `j473-m3700x-12160422`, `j473-m3700c-12160512`, `j473-wdst-12160626`, `j473-masy-12160706`, `j473-b116-12160753`, `j473-b58-12160841`, `j473-b87b-12161017`, `j473-b73-12161100` `j473-b66-12161140`, `j473-m8537-12161248`, `j473-b62-12161329`, `j473-b65-12161410`, `j473-p6550-12161521`, `j473-q6550-12161604`, `j473-pm2bf-12161649`, `j473-r9017a-12161734`, `j473-r6528a-12161914` and `j473-rser-12161953`, `j473-rh12-12162032`, `j473-s6525-12162046`, `j473-s6526-12162057`, `j473-s6525b-12162108`, `j473-snt-12162124`, `j473-shung-12162138`, `j473-sdbg-12162150`, `j473-sbl-12162201`, `j473-sinit-12162213`, `j473-sfix1-12170101`, `j473-sfix2-12170111`, `j473-sfix3-12170122` with `netconsole.log`, `saved-deep-baseline-0230` with the saved kernel's peer lines).
