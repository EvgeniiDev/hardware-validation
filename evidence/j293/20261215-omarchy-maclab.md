# J293 (M1 MacBook Pro 13-inch, os-fw 13.5): Omarchy Mac Lab run and read-only checks

Omarchy Mac Lab `lab test` 0.2.29, run interactively on 2026-12-15 between 23:40 and 23:52 CET, plus read-only checks on 2026-12-16 between 02:05 and 02:10 CET in the next boot of the same kernel. Lines in code blocks are quoted from the lab report or from command output. Some blocks are excerpts, and the text above each one says so. Lab answers marked "asked / answer" are the owner's answers at the Mac.

## Platform

| Board | Model | OS / System FW | Kernel | Stage 1 | Stage 2 | U-Boot |
| --- | --- | --- | --- | --- | --- | --- |
| `j293` | Apple MacBook Pro (13-inch, M1, 2020), SoC `t8103` | `13.5` / `unknown` | `7.3.0-14-1-ARCH` | `v1.6.1-dirty` | `1.0.0b20-g28a8bc29` | `2026.07-g84382f65f672-dirty` |

Packages from the report: `linux-aurora 7.3.0.aurora14-1`, `mesa-aurora 1:27.0.0_devel.20261211.242281.b55088aa4ee-2`, `vulkan-aurora` (same), `aurora-audio 4.1.aurora5-1`, `alsa-ucm-conf-aurora 10.aurora5-1`, `speakersafetyd 3.0.0-1`, `omarchy-mac 0.2.14-1`, `omarchy-mac-boot 20261213-1`, `uboot-aurora 2026.07.aurora12-1`. Omarchy image `v4.6.1` (stable lane), root on btrfs over dm-crypt.

## Kernel

`linux-aurora 7.3.0.aurora14-1` is built from omacom/linux-aurora tag `aurora-7.3.0-14`. That tag points at `508e6329d3ba`, which is aurora-silicon/linux `main` `c0f2c875bcdd` plus 9 carries, so `508e6329d3ba` itself is not in aurora-silicon/linux. The lab run's boot and the boot of the read-only checks both logged `Linux version 7.3.0-14-1-ARCH`. The package was installed on 2026-12-15 at 02:34, before both boots.

## Local changes (not the default install)

- `module_blacklist=adpdrm,adpdrm_mipi,apple_z2` on the kernel command line keeps the Touch Bar off, because it flickers. No row here covers the Touch Bar or its touch input.
- Bluetooth is masked on purpose, together with avahi. No `bluetooth` row.
- `omarchy-asahi-mic` is masked. No `mics` row.
- The lid switch has custom handling (`HandleLidSwitch=ignore` and a Hyprland lid bind). No `mic-lid-disconnect`, `s2idle` or other lid-dependent row.
- The root disk unlocks with a LUKS keyfile, and sudo and login are passwordless. No Touch ID or secure-boot row.
- `vulkan-tools`, `mesa-utils`, `mpv`, `smartmontools`, `fio`, `glmark2` and `vkmark` were installed by the lab run for its checks and removed at their end.

## display

```
display.outputs: PASS  displays         1 active: eDP-1 2560x1600@60
display.backlight: ok - the panel backlight is apple-panel-bl
display.brightness-steps: backlight apple-panel-bl: 140/509 at the start
  stepped to 216 (read back 216), 292 (read back 292), 369 (read back 369)
  put back to 140
  answer: skip
display.cursor: asked: Move the pointer all over the built-in screen, over the top bar too: is it visible everywhere, without trails or flicker?
  answer: yes
```

The brightness question was skipped, so nobody confirmed the brightness change by eye. Hence partial.

## ext-display

```
ports.external-displays: USB-C display connectors: 2 (DP-1, DP-2)
  DP-1: in use, 3440x1440 preferred
ports.external-display-picture: display on USB-C: DP-1 at 3440x1440
  asked: Look at the display on USB-C: is the picture sharp and steady at its full resolution, and does the pointer move onto it?
  answer: yes
```

No USB device or hub was attached (`USB devices: none`). Between 23:45:33 and 23:52:03 the kernel logged 464 lines of `apple-dcp 271c00000.dcp: AFK[ep:27]: expected announce but got 0xc0 on channel N` and one `unable to match service DCPDPDevice` per channel, plus 3 EPIC `0xe0000001` retcodes with `[AFK]Fixed payload verification failed!`. Channel 1 is the first connect at 23:45:32, already with 48 of the errors before any lid event. Channels 5 and 9 are reconnects after the two lid-close cycles of the clamshell check (this Mac has custom lid handling). The next boot, without the display, logged none. The picture stayed correct, but the error storm keeps this row at partial. Not tested: hotplug, HDMI adapters. J293 supports one external display.

## gpu

```
gpu.driver: aurora driver bound to 206400000.gpu
gpu.opengl: renderer: Apple M1 (G13G B1)
  OpenGL core profile version: 4.6 (Core Profile) Mesa 27.0.0-devel (git-b55088aa4e)
  OpenGL ES profile version: OpenGL ES 3.2 Mesa 27.0.0-devel (git-b55088aa4e)
graphics.vulkan-spec: Apple M1 (G13G B1): Vulkan 1.4.370, no conformant submission claimed, 53 mandatory features checked, 0 missing
benchmark.opengl: glmark2-wayland --off-screen at 1920x1080, 8 scenes of 3 s (suite 1)
  glmark2 score: 1213
benchmark.vulkan: vkmark --winsys headless at 1920x1080, 7 scenes of 3 s (suite 1)
  vkmark score: 6997
```

The maximum GPU clock was not checked, hence partial.

## speakers

```
audio.default-sink: PASS  default-sink     MacBook Speakers (audio_effect.j293-convolver)
audio.speaker-protection: PASS  speakersafetyd   speakersafetyd is active
audio.speaker-amps-unlocked: PASS speaker amps unlocked this boot
audio.speaker-tone: played a 2 s 440 Hz tone at 30% volume on audio_effect.j293-convolver
  asked: Did you hear a short tone from the built-in speakers, without crackling or a pop?
  answer: yes
```

Partial, because the speaker protection on this install is `speakersafetyd 3.0.0`, not speakerguardd v2. The `speakerguardd` package is installed, but its unit is disabled and is set up only for the J700 (`-C AppleJ700`).

## wifi

```
network.wifi: PASS  wifi             wlan0 is connected
network.wifi-backend: PASS  wifi-backend     NetworkManager uses iwd
network.wifi-first-join: reloaded the Wi-Fi driver (brcmfmac); watched the rejoin for 45 s
  first join: associated 2.70 s after the driver loaded
  first join: an address (traffic) arrived 2.90 s after the driver loaded, 0.20 s after associating
  band: 5 GHz (5500 MHz)
```

Read-only, next boot:

```
brcmfmac: brcmf_c_preinit_dcmds: Firmware: BCM4378/3 wl0: May 13 2023 07:20:48 version 18.20.383.15.7.8.150 FWID 01-b37727a5
channel 100 (5500 MHz), width: 80 MHz
rx bitrate: 576.4 MBit/s
tx bitrate: 720.5 MBit/s
```

## sep

```
sep.attach: SEP attach: attached
  SEP endpoints: 12
  SEP keystore: open
  SEP xart: disabled
```

Read-only, next boot:

```
apple_sep 242400000.sep: ready in 3535 ms: 12 endpoints (cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac), key store open
apple_sep 242400000.sep: hwrng: registered after ready-phase survey (attempt 1)
/sys/class/misc/hw_random/rng_current: apple-sep
64 KiB from /dev/hwrng: 256 distinct bytes, entropy 7.9973 bits/byte, zlib ratio 1.0004
```

Secure storage writes were not exercised, and xART writes are disabled on this install. Hence partial.

## crypto-aes

Read-only, `/proc/crypto`:

```
ctr(aes) ctr-aes-apple-sio apple_aes priority=150 selftest=passed
cbc(aes) cbc-aes-apple-sio apple_aes priority=150 selftest=passed
ecb(aes) ecb-aes-apple-sio apple_aes priority=150 selftest=passed
```

## battery

```
power.battery: macsmc-battery: Discharging, 77% charged, charge limit 80%
power.charge-limit: charge limit before: 80% (charging restarts at 75%)
  set 80%: the SMC reads back 80% (charging restarts at 75%)
  cleared to 100%: the SMC reads back 100% (charging restarts at 100%)
  put back to 80% afterwards
power.charge-limit-kept: `omarchy battery charge limit 80`: the SMC reads back 80% (charging restarts at 75%), 80% saved for the next boot
power.idle-draw: idle on battery for 30 s: 5.2 W average (lowest 4.0 W, highest 9.7 W), from power_now
```

Read-only, next boot: `cycle_count=270`, `energy_full=47663400`, `energy_full_design=58174200` (µWh), `charge_control_end_threshold=80`, `charge_control_start_threshold=75`, `charge_behaviour=[auto] inhibit-charge force-discharge auto-discharge`. The Mac ran on battery, so charging on AC was not observed. Hence partial.

## cpufreq

Read-only, next boot, `/sys/devices/system/cpu/cpufreq/policy*/stats/time_in_state` (units of 10 ms). Excerpt: only the lowest and highest frequency of each policy are shown.

```
policy0 cpus=0 1 2 3 min=600000 max=2064000 gov=schedutil drv=apple-cpufreq
600000 284273
2064000 93181
policy4 cpus=4 5 6 7 min=600000 max=3204000 gov=schedutil drv=apple-cpufreq
600000 332367
3204000 38801
```

## cpuidle

Read-only, next boot. Driver `apple_idle`, governor `menu`. Excerpt: cpu1, cpu2, cpu5 and cpu6 are left out.

```
cpu0 state0 WFI usage=652988 time_us=51548234 | state1 CPU PD usage=1363768 time_us=3782074064
cpu3 state0 WFI usage=344194 time_us=43969226 | state1 CPU PD usage=593393 time_us=3842668387
cpu4 state0 WFI usage=282625 time_us=19670298 | state1 CPU PD usage=421249 time_us=3837140486
cpu7 state0 WFI usage=283303 time_us=19103597 | state1 CPU PD usage=264125 time_us=3964110160
```

All 8 cores show non-zero usage and residency in both states.

## perf-pmu

Read-only, next boot. A small Python `perf_event_open` program pinned itself to cpu0 and then cpu4, with `exclude_kernel=1`, at `perf_event_paranoid=2`, and counted one 2,000,000-iteration loop per event:

```
apple_icestorm_pmu type 10 cpu 0 cycles 336947719 instructions 1099760729
apple_firestorm_pmu type 11 cpu 4 cycles 165619187 instructions 1099759735
```

## cpu-info

CPU-X is not installed. Read-only, next boot, `lscpu`:

```
CPU(s): 8   (online 0-7)
Model name: Icestorm-M1   Core(s) per socket: 4   CPU max MHz: 2064.0000   CPU min MHz: 600.0000
Model name: Firestorm-M1  Core(s) per socket: 4   CPU max MHz: 3204.0000   CPU min MHz: 600.0000
```

Both clusters reached their max clock (see cpufreq).

## nvme

```
storage.health: APPLE SSD AP0256Q, firmware 591.40.3, live, 3 namespaces
  available spare: 100%
  percentage used: 10%
  media errors: 0
  critical warning flags: 0
benchmark.storage: root filesystem encryption: on
  filesystem: btrfs
  sequential write: 2246 MB/s
  sequential read: 2753 MB/s
  4K random read, queue depth 1: 12669 IOPS
  4K random read, queue depth 32: 156708 IOPS
  1 GiB file with direct I/O (suite 1)
```

Read-only, next boot, `lsblk -D`: the NVMe namespaces and partitions show `DISC-GRAN 4K, DISC-MAX 2T`, and the dm-crypt root shows `0B 0B`, so TRIM from the root filesystem does not reach the SSD. Flush across sleep was not tested. Hence partial.

## video

```
video.h264-on-screen: hardware decode as mpv is configured: hwdec=vaapi-copy (/etc/mpv/mpv.conf)
  screen: eDP-1 (built-in), H.264 test card full screen, paused
  mode (from mpv's log): hardware decode vaapi-copy (copy-back to memory), video output gpu-next, GPU context wayland
  on screen: every bar in its colour
video.hevc-on-screen: screen: eDP-1 (built-in), HEVC test card full screen, paused
  on screen: every bar in its colour
benchmark.h264-decode: software decode: 600 frames in 0.50 s, 1190.5 fps
  hardware decode (VA-API): 600 frames in 1.21 s, 496.7 fps
benchmark.hevc-decode: software decode: 600 frames in 0.47 s, 1268.5 fps
  hardware decode (VA-API): 600 frames in 1.21 s, 495.0 fps
```

The colour check compares each bar's median colour in a 640x400 screenshot. VP9 was not tested, hence partial.

## sensors-aop

```
sensors.light: ambient light sensor aop-sensors-als: 4.2 lux, colour temperature 2320.9 K
sensors.lid-angle: no lid-angle sensor among this Mac's 1 IIO devices; its always-on processor (AOP) is in the device tree
sensors.motion: no accelerometer among this Mac's 1 IIO devices; its always-on processor (AOP) is in the device tree
inventory: apple,t8103-aop-las status okay, driver none
```

The ambient light sensor works, and the lid-angle node has no driver. Hence partial.

## smc

```
thermal.sensors: 19 hwmon temperature channels on 8 devices, 2 readable thermal zones
  SoC die Tp2b (macsmc_hwmon): 39.5 °C
  SoC die Te3b (macsmc_hwmon): 34.3 °C
  WiFi/BT Module Temp (macsmc_hwmon): 30.9 °C
  NAND Flash Temperature (macsmc_hwmon): 28.7 °C
  Battery Hotspot (macsmc_hwmon): 25.2 °C
thermal.fans: 1 fans read
  Fan: 0 rpm, target 0, limits 1199 to 7199
```

Excerpt. 12 of the 19 channels are on `macsmc_hwmon`. The other 7 are `macsmc_soc_die` (1), `macsmc_battery` (1), `nvme` (1) and 4 `tas2770` amplifiers. Read-only, next boot: `/sys/class/power_supply/macsmc-ac` present (`online=0` on battery). Lid, power button and RTC wake were not tested, hence partial.

## Not set from this run

- `video-enc`: `apple-ave` fails to probe in both boots: `apple-ave 267100000.video-codec: error -EINVAL: unexpected firmware segment sizes (TEXT 0xcc000 DATA 0x128000)`, then `probe with driver apple-ave failed with error -22`. No V4L2 encoder device exists. Open PR aurora-silicon/linux#5945 admits this exact T8103 macOS 13.5 encoder build (`TEXT 0xcc000`, `DATA 0x128000`).
- `camera`: `/dev/video0` (apple-isp) delivered 30 of 30 1280x720 NV12 frames, but the picture check was skipped, so no row.
- `ane`: the driver is bound (H13, `/dev/accel/accel0`), but no compute job ran.
- `input`: two-finger click and scroll were confirmed, single click and the function keys were skipped.
- `headphones`, `usb`, `jpeg`, `scaler`, `kbd-backlight`, `reboot`, benchmarks and the rows under "Local changes": not tested in this run or affected by those changes.
