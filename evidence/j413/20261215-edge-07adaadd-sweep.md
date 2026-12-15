# J413 (MacBook Air 13" M2, T8112): promoted EDGE `07adaadd88ab` re-verification sweep

- **Date:** 2026-12-15 (AEDT), one boot (`d95d7714`), zero reboots, silent (no built-in speaker playback), default cmdline.
- **Kernel:** saved default `7.3.0+` = `07adaadd88ab` (vmlinuz sha256 `8797f741980601da`, aurora.ko `f91c8d40a39fbdb0`).
- **Aura:** Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-8785b07e4bf4` (`boot.bin` sha256 `96639195b2caa569`), OS and system firmware `27.2`.
- **Packages:** Mesa `26.3.0-46.fc45.aurora` (`git-e186063e44`), speakerguardd-v2 `0.75`, aurora-platform `44-67`, aurora-power-budget `0.1.13-12`, aurora-gnome-topbar `44-72`, mutter `51.1-31.aurora`, gnome-shell `51.1-1.aurora13`. `rpm -V` clean apart from the stock fwupd config files.
- **Health after every turn:** SELinux `Enforcing`, `0` failed units, `next_entry` empty, `0` new GPU faults.

## Working

| Cell | Result |
|---|---|
| boot / stub-272 | `saved_entry` 7.3.0+, `boot_success=1`, firmware 27.2/27.2, Stage 1/2 as above |
| display / notch | eDP-1 2560x1664@60, backlight 0..10000, `asahi,show-notch` + notch height 64 px, 0 DCP BAD warnings |
| gpu | Borealis Vulkan 1.4.363 (`VK_KHR_ray_query`, acceleration structure, cooperative matrix); gpubench VK render.light + compute ok, GL render.light 425.6 us, rt.rays 67.35 Mray/s; after 3 deep sleeps render.light 240 us |
| Wayland (installed Mesa) | isolated headless Sway: `xdg_wm_base` roundtrip OK, `glmark2-es2-wayland` 6197 / 6394, Wayland `vkcube` rc=0 (twice) |
| camera | `/dev/video0` V4L2 254,361,600 B + GStreamer 84,787,200 B, rc=0, frames discarded |
| mics / mic-lid-disconnect / touchid-lid-disable | active-seat capture RMS -40.4 dBFS (WAV deleted); emulated SW_LID: source falls back to `sgv2.voicing.j413.monitor` and fprintd hides the device in 3.0 s, both restore on open (two runs) |
| video / video-enc / jpeg / prores / scaler | AVD H.264/HEVC/VP9 60/60 bit-exact; AVE H.264 669,617 B / H.265 790,194 B (60 frames); JPEG enc + dec (PSNR 27.96 dB); ProRes dec PSNR 64.02 dB, ffmpeg HQ 1080p and GStreamer `v4l2proresenc` (NV16) 1080p 30/30 |
| wifi / bluetooth | wld0 5785 MHz, -60 dBm, 3/3 pings; BT powered, 32 devices in 6 s, 0 HCI errors; 31 devices after 3 deep sleeps |
| s2idle / deep-sleep | s2idle pass (success 6->7); 3/3 committed deep (`rtcwake -d rtc1 -m mem -s 12`), same boot, fail 0, boot object resumes 3->6 |
| wake-on-lan | WoWLAN magic packet woke deep sleep 3 s after the packet (23 s total vs 65 s RTC backstop), `wifibt` wake record, brcmfmac firmware kept + hot resume |
| sep | `/dev/sep-{bio,bio-rearm,key,pnon}`, `apple-sep` hwrng 64 B / 256 distinct in 4 KiB, kernel trusted key sealed (226 B) |
| crypto-aes | `apple-sio` cbc/ctr/ecb selftests passed; cbc and ctr 128/256-bit 8 MiB bit-exact vs aes-ce (two runs) |
| smc / battery / usb-pd | macsmc hwmon/battery/ac live; battery 100 %, 97 cycles; `charge_control_end_threshold` 100->80->100; 3 tps6598x ports, Left-back PD sink partner active |
| cpu-info / cpufreq / cpuidle / perf-pmu / power-profiles | 8/8 CPUs; E 1284->2424 MHz, P 660->3504 MHz under load; CPU PD 96-99 % on all 8 CPUs; PMU cycles/instructions on cpu0 and cpu4; balanced/power-saver (2004/1968 MHz)/performance/balanced restored |
| sensors-aop / kbd-backlight / nfc | 6 AOP IIO devices, |g| = 9.79 m/s^2, buffered accel/gyro 1 s each; kbd backlight 0->255->0; `apple-stockholm` bound |
| nvram / nvme | 33 vars, write/read/delete round trip; AP0256Z 256 MiB write 1314 MB/s, cold read 1241 MB/s, sha match, fstrim, Btrfs 0 errors before and after 3 deep sleeps |

## Not working

- **ane (partial):** ANE passed early in the boot (add, mul, relu: 50/50 runs, 0 ulp). After the engine had been used and parked, a later round of deep sleeps left `PS ane_base` at `0x30f`. The next ANE request failed with `H16 quarantine error -110`, and the engine stays held until reboot. Kernel log and sequence are in [linux#4532](https://github.com/aurora-silicon/linux/issues/4532#issuecomment-7730147412) (reopened).
- **Overlay Mesa `1f64fff6` (not a default-install cell):** Wayland Vulkan works (vkcube rc=0, Vulkan 1.4.370), but Wayland GL fails at `eglGetDisplay`. Still under investigation.

Raw logs (store): `traces/ci/20261215-j413-edge-07adaadd/` (turn-1, turn-2, turn-a, turn-b).
