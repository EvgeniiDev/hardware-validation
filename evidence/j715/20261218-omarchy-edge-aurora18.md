# J715: owner baseline on Omarchy edge, linux-aurora 7.3.0.aurora18-2

MacBook Air 15-inch, M4 (Mac16,13, `J715`, T8132). macOS stub 26.6.2.

Software under test, installed 2026-12-17:
- Omarchy edge (`omarchy-dev` 4.6.0.r9354), Hyprland 0.57.2 on Wayland.
- `linux-aurora` 7.3.0.aurora18-2 (kernel `7.3.0-18-2-ARCH`), built from omacom/linux-aurora
  `18caeca80831`: aurora-silicon/linux main `1ade2939537b` plus Omarchy's carries.
  The J715 parity changes (#6282, #6293) are not in it.
- Aura `1.0.0b21-69-g8785b07e` (package `aura` 1.0.0b21.r69.g8785b07e-1), the kernel's own
  `t8132-j715.dtb`. Its `/chosen` carries the MTP halted handoff (#2745); no overlay.
- Default Omarchy kernel command line, with no local additions.

This covers what was checked on 2026-12-17 and 2026-12-18 (the row checks: 2026-12-18 00:01Z and 00:19Z, on AC). It is not a full checklist pass;
the other rows stay untested.

## Working rows

- **Boot to desktop:** boots to the Hyprland desktop, entering the LUKS passphrase on the
  built-in keyboard. `systemctl --failed` is empty for the system and the user manager.
  - One local change: an mkinitcpio drop-in adds the USB host modules (dwc3, dwc3-apple,
    xhci, usbhid) to the initramfs, so that a USB keyboard also works at the LUKS prompt
    (omacom/omarchy-mac-pkgs#127). It does not change the kernel, its command line or the
    DTB.
- **Keyboard, trackpad, Force Touch:** `/proc/bus/input/devices` lists `Apple MTP keyboard`,
  `Apple MTP multi-touch` and `Apple MTP multi-touch Force Click`. The built-in keyboard
  and trackpad were used for the passphrase, the login and the whole session.
  - A userspace issue, not a board one: libinput 1.33.0 aborts the compositor on a
    palm-to-hover touch while tap-to-click is on (libinput#1389, fixed in 1.33.1). With
    tap-to-click off it does not occur.
- **Internal display + brightness:** eDP-1 `2880x1864@60`. Through `apple-panel-bl`
  (max 500), `brightnessctl` set 10 / 50 / 100 % and read back 50 / 250 / 500, with
  `actual_brightness` matching; the owner saw the panel dim and brighten; restored after.
  The idle blank and the wake back to the desktop worked (2026-12-17).
- **Wi-Fi:** `brcmfmac`, associated on 5 GHz (channel 44, 80 MHz), VHT-MCS 9, NSS 2,
  tx 866.7 / rx 866.6 Mbit/s; 10/10 pings to the gateway, 0.56 ms average; a 10.8 MB
  download completed (1.0 MB/s in this one sample, which looks limited by the mirror:
  an hour earlier the same network gave 6.7 MB/s). The phy lists bands 1, 2 and 4.
  6 GHz was not tested.
- **CPU idle states:** `apple_idle`, governor `menu`. Each CPU exposes two states, both
  named `WFI` (1 us latency and residency); counters advance, and on cpu0 only state1 is
  used (1954 s, state0 0 s).
- **SMC battery + charging:** `macsmc-battery` 100 %, fully charged, 63.5 of 65.7 Wh design
  (96.7 %), 32 cycles, 13.3 V; `charge_control_end_threshold` 100 (read only); `macsmc-ac`
  online; three `tps6598x` sources, one online. Charging from a low level and changing
  the charge limit were not exercised.
- **CPU frequency scaling:** `apple-cpufreq`, governor `schedutil`, `balanced` power profile
  (00:19Z run). policy0 (P-cores, cpus 0,7-9) 912-4464 MHz; policy1 (E-cores, cpus 1-6)
  900-2892 MHz. Requested frequency (`scaling_cur_freq`), sampled every 0.25 s:
  - one busy thread on cpu0: policy0 held 4464 MHz; one busy thread on cpu1: policy1 held 2892 MHz;
  - unloaded: policy0 back to 912 MHz at once; policy1 1080-1860 MHz (the sampling loop itself
    keeps the E-cores lightly busy);
  - all 10 cores busy: P 3468-3984 MHz, E 2172-2892 MHz.
  The actual (not requested) frequency needs root and was not read.

## Partial rows

- **GPU (`gpu`, partial):** `aurora-g16` drives `card0` and `renderD128`, `apple-drm` drives
  `card1`; Hyprland composites on `card1` + `renderD128`. Vulkan lists `Apple M4 (G16G B0)`
  (Vulkan 1.4.370, mesa-aurora 27.0.0-devel 20261215). A compute shader (an integer-mix loop
  over 1,048,576 invocations) ran for 8.1 s of GPU time in 43 submits of 187-193 ms, with
  no slowdown from first to last, and 32 sampled results matched a CPU computation both
  after calibration and at the end. No GPU fault or timeout in the kernel log.
  Not shown: the GPU clock (no frequency entry is exposed under the device in sysfs), and
  GL (no GL test was run).

## Seen, not recorded as rows

- **Thermal and power:** `macsmc_soc_die`, `macsmc_hwmon`, `apple_pmp`, `macsmc_battery`
  and `macsmc_ac` are present. Nothing was exercised.
- **Speakers:** the six amps probe, but the speakers stay disabled: Omarchy ships no J715
  speakersafetyd profile yet (omacom/omarchy-pkgs#5460, aurora-silicon/speakerguardd#360,
  aurora-silicon/asahi-audio#67). Nothing was played.

## Not tested

Everything else on the board, including Wi-Fi 6 GHz, Bluetooth, sleep, camera, microphones,
the headphone jack, USB-C data and external displays.
