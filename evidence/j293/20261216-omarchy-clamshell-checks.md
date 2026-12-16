# J293 (M1 MacBook Pro 13-inch, os-fw 13.5): non-disruptive clamshell checks

Two independent clamshell test passes ran on 2026-12-16 between 19:32 and 19:54 CET in the same boot as the read-only checks from `20261215-omarchy-maclab.md`, with the lid closed on AC power. No reboot, suspend, service restart, package install, or cable swap occurred. "Passive" below marks results read from journal, UPower, or sysfs records rather than triggered during the session.

## Platform

| Board | Model | OS / System FW | Running kernel | Stage 1 | Stage 2 | U-Boot | Failed units |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `j293` | Apple MacBook Pro (13-inch, M1, 2020), SoC `t8103` | `13.5` / `unknown` | `7.3.0-14-1-ARCH` | `v1.6.1-dirty` | `1.0.0b20-g28a8bc29` | `2026.07-g84382f65f672-dirty` | `0` |

Running kernel: `7.3.0-14-1-ARCH` (`#1 SMP PREEMPT_DYNAMIC Sat, 12 Dec 2026 06:08:36 +0000`), built from `linux-aurora 7.3.0.aurora14-1` (`omacom/linux-aurora` tag `aurora-7.3.0-14`, commit `508e6329d3ba`, which is `aurora-silicon/linux` `main` `c0f2c875bcdd` plus 9 carries).

The installed kernel differs from the running kernel: `linux-aurora 7.3.0.aurora18-1` and `mesa-aurora 1:27.0.0_devel.20261215.243611.3373905f2dc-1` were installed on disk at 19:18 CET after this boot started at 00:59 CET, without rebooting. Every kernel driver tested here is from `7.3.0-14-1-ARCH` (`aurora14`). GPU userspace tests pair that `aurora14` kernel with Mesa `3373905f2d` (newer than Mesa `b55088aa4e` in `20261215-omarchy-maclab.md`).

Userspace packages during these checks: `mesa-aurora 1:27.0.0_devel.20261215.243611.3373905f2dc-1`, `vulkan-aurora` (same), `libva 2.24.1-1`, `libva-v4l2_request-avd 1.3.r11.r169.gc653eaa-2`, `ffmpeg 2:9.1-3`, `gstreamer 1.28.10-2`, `v4l-utils 1.32.0-2`, `omarchy-power-profiles-daemon 0.30-11`, `omarchy-mac 0.2.14-1`, `omarchy-mac-boot 20261213-1`, `uboot-aurora 2026.07.aurora12-1`. Additional test tools (`gst-plugins-base`, `gst-plugins-good`, `gst-plugins-bad`, `omarchy-ane 0.5.14-1`, `vkmark`, `vulkan-tools`, `assimp`) were unpacked into a temporary directory from signed Arch Linux ARM / Omarchy packages and local package cache without changing the system install.

## Local changes (not the default install)

- `module_blacklist=adpdrm,adpdrm_mipi,apple_z2` on the kernel command line keeps the Touch Bar off.
- Bluetooth, `avahi`, `omarchy-asahi-mic`, sleep, and suspend targets are masked.
- Custom lid handling (`HandleLidSwitch=ignore`) is set for clamshell operation.
- Root filesystem is btrfs over dm-crypt unlocked with a LUKS keyfile.

## video

`avd 269080000.avd` (`/dev/video11`, `/dev/media0`, `using open-queue transport (7 frames in flight)`) tested through both VA-API (`LIBVA_DRIVER_NAME=v4l2_request`, `libva-v4l2_request-avd 1.3.r11.r169.gc653eaa-2`, `ffmpeg -hwaccel vaapi`) and GStreamer stateless V4L2 (`v4l2slh264dec`, `v4l2slh265dec`, `v4l2slvp9dec` with `videoconvert ! video/x-raw,format=I420` to strip stride padding):

```
VA-API 640x480@30 (30 frames, 13824000 B yuv420p):
h264: /dev/video11 [avd], 30/30 frames, 0 errors, sw=hw (68159c292752d844) exact=True
hevc: /dev/video11 [avd], 30/30 frames, 0 errors, sw=hw (24b838af745fabef) exact=True
vp9:  /dev/video11 [avd], 30/30 frames, 0 errors, sw=hw (8331ba34859390f7) exact=True

GStreamer stateless V4L2 + VA-API 1080p:
| Codec | 640x480        | 1280x720       | 1920x1080      | 1080p VA-API vs sw MD5 |
| H.264 | 30/30 bit-exact| 30/30 bit-exact| 60/60 bit-exact| 24409d697532a6271ad834146195a456 (match) |
| HEVC  | 30/30 bit-exact| 30/30 bit-exact| 60/60 bit-exact| 184c7befaff29b8e6164c4bea141579c (match) |
| VP9   | 30/30 bit-exact| 30/30 bit-exact| 60/60 bit-exact| 76adda48856b4a623b46c5d3bf88e5b3 (match) |
```

0 new AVD or DART kernel errors. The decoder exposes NV12 output only (10-bit decode not covered); AV1 has its own row and does not apply to M1. Combined with the on-screen H.264/HEVC colour-bar check and 1080p decode rates in `20261215-omarchy-maclab.md`, all three AVD codecs (H.264, HEVC, VP9) are verified.

## gpu

`aurora 206400000.gpu` (`Apple M1 (G13G B1)`, 8 cores) over `/dev/dri/renderD128` on `mesa-aurora` / `vulkan-aurora` `1:27.0.0_devel.20261215.243611.3373905f2dc-1`:

```
Vulkan GPU0: name="Apple M1 (G13G B1)" api=1.4.370 vendor=0x10005 device=0x8103 type=1
vkCreateDevice + vkQueueWaitIdle: rc=0 (PASS)
GL Renderer: Apple M1 (G13G B1)
GL Version:  4.6 (Core Profile) Mesa 27.0.0-devel (git-3373905f2d)
GLES Version: OpenGL ES 3.2 Mesa 27.0.0-devel (git-3373905f2d)
```

Device-tree GPU OPP table (`/proc/device-tree/opp-table-gpu`): `396`, `528`, `720`, `924`, `1128`, `1278` MHz (pstates 1–6). Sampling `/sys/devices/platform/soc/206400000.gpu/agx_stats` under offscreen GLES, 5-second surfaceless GL 4.6 / GLES 3.2 shaders, and 4-second headless `vkmark` scenes (`shading`, `effect2d`):

```
idle (before):  pstate=1 requested_frequency_hz=396000000  power_mw=0
GLES 60-pass:   pstate=6 requested_frequency_hz=1278000000 power_mw=6621
idle (after):   pstate=1 requested_frequency_hz=396000000  power_mw=115
OpenGL 4.6 5s:  pstate=6 requested_frequency_hz=1278000000 peak_power=7.236 W  1219 frames, pixel 64 128 191 255, GL error 0
GLES 3.2 5s:    pstate=6 requested_frequency_hz=1278000000 peak_power=7.169 W  1210 frames, pixel 64 128 191 255, GL error 0
Vulkan vkmark:  pstate=6 requested_frequency_hz=1278000000 peak_power=8.981 W  both scenes completed
```

A 20-frame FFmpeg Vulkan flip matched the CPU filter MD5. 0 GPU faults in the kernel log. `requested_frequency_hz` is the OPP table entry for the firmware-reported pstate (this firmware has no measured GPU clock). Combined with the glmark2 1213, vkmark 6997, and Vulkan 1.4.370 spec check in `20261215-omarchy-maclab.md`, full GPU clocks and GL/Vulkan are verified.

## battery

Active AC charging test on `macsmc-battery` (`macsmc-ac online=1`, `input_power_limit=60000000` uW) by raising `charge_control_end_threshold` from `80` to `100` and restoring `80`:

```
before:   status=Not charging cap=80% start=75 end=80  cur=0uA      pwr=0uW       ac_online=1 ac_pwr=3738190uW
t=2s:     status=Charging     cap=80%          end=100 cur=527000uA pwr=6460000uW v=12259000uV ac_pwr=10467062uW
restored: status=Not charging cap=80% start=75 end=80  cur=0uA
```

Passive UPower history from earlier in the same boot also recorded a full AC charge session held by the 80% limit:

```
04:03  14.837%  charging
05:11  79.005%  pending-charge   (135 charging samples: mean 32.9 W, peak 48.9 W)
```

Combined with the discharge telemetry, charge-limit read-back, and boot persistence in `20261215-omarchy-maclab.md`, battery monitoring, AC charging, and charge limits are verified.

## jpeg

Both `apple-jpeg` engines probed with encoder and decoder V4L2 M2M nodes:

```
apple-jpeg 265000000.jpeg: JPEG encoder, HWREV 0xd2013   (/dev/video12 encode, /dev/video13 decode)
apple-jpeg 265008000.jpeg: JPEG encoder, HWREV 0xd2013   (/dev/video14 encode, /dev/video15 decode)
```

1920x1080 NV12 hardware encode + hardware decode round-trip on both engines (active 1920x1080 Y and 1920x540 UV inside MCU-aligned 1920x1088 NV12 output):

```
265000000.jpeg (/dev/video12 -> /dev/video13) 1920x1080 NV12: PASS (jpeg=77578 B, PSNR_Y=43.36 dB, PSNR_UV=39.10 dB, PSNR_all=41.44 dB)
265008000.jpeg (/dev/video14 -> /dev/video15) 1920x1080 NV12: PASS (jpeg=77578 B, PSNR_Y=43.36 dB, PSNR_UV=39.10 dB, PSNR_all=41.44 dB)
```

Both engines produced byte-identical baseline JFIF JPEGs matching `ffmpeg` software decode (`41.44 dB`). Additional GStreamer encode + direct V4L2 decode checks on both engines:

- Encode 1920x1080 (`v4l2jpegenc`, `v4l2video14jpegenc`): NV12 4:2:0 (`82195 B`, Y `42.91 dB` / C `38.91 dB`), NV16 4:2:2 (`96666 B`, Y `42.91 dB` / C `42.17 dB`); both engines also completed 640x480 and 3840x2160 encode + 4:2:0 decode.
- Direct V4L2 decode (`video13`, `video15`) vs `libjpeg` at 1920x1080: `cjpeg` 4:2:0 -> NV12 (Y `77.17 dB`, C `75.29 dB`, max diff 1), `cjpeg` 4:2:2 -> NV16 (Y `77.17 dB`, C `76.81 dB`, max diff 1), `cjpeg` 4:4:4 -> NV24 (Y `77.17 dB`, C `77.12 dB`, max diff 1), hardware-encoded 4:2:2 -> NV16 (Y `77.45 dB`, C `58.96 dB`, max diff 1).
- Interrupt counters rose on both `265000000.jpeg` and `265008000.jpeg`; 0 JPEG or DART kernel errors.
- Limit: FFmpeg-generated 4:2:2 and 4:4:4 JPEGs with non-standard SOF0 sampling factors (`2x2 1x2 1x2` and `1x2 1x2 1x2`) raise no V4L2 source-change event and time out; standard sampling factors (`2x1 1x1 1x1` and `1x1 1x1 1x1`) decode cleanly.

## ane

`ane 26bc04000.ane` (`/dev/accel/accel0`, DART containment armed) tested with `omarchy-ane-smoke` from `omarchy-ane 0.5.14-1`:

```
ane 26bc04000.ane: DART containment armed: 3
[drm] Initialized ane 1.0.0 for 26bc04000.ane on minor 0
omarchy-ane-smoke: add-fixture on t8103: 20/20 calls bit-exact, min 0.047 ms, median 0.065 ms
golden_sha256: 5ad7eccd2977a88a375f123fe42c6780855953a1e9df4ac442cae383bc240dd6
ane_stats before: busy_ns 0 jobs 0
ane_stats after:  busy_ns 514755 jobs 20
wedged=0 performance_error=0
```

This matches the `omarchy-ane-smoke` `add-fixture` check used for `working` on `j313` and `j274`. No full neural network model ran.

## scaler

`apple-scaler 263000000.scaler` probed as `/dev/video10` (V4L2 M2M multiplanar, formats `BA24`, `BX24`, `NM12`, `NV12`, `P010`, `AL8V`):

```
apple-scaler 263000000.scaler: MSR hardware-version 10, id 0xb001c, stale status 0x0
```

Direct V4L2 M2M scaling and colour-conversion checks from a 1920x1080 source against BT.709 numpy reference (0 DART or kernel faults):

```
NV12 1920x1080 -> NV12 1920x1080: luma inf dB, max diff 0 | chroma inf dB, max diff 0 (bit-exact)
NV12 1920x1080 -> NV12 1280x720:  luma 59.88 dB (max diff 1) | chroma 54.01 dB (max diff 1)
NV12 1920x1080 -> NV12 960x540:   luma 57.85 dB (max diff 1) | chroma 53.03 dB (max diff 1)
NV12 1920x1080 -> NV12 640x360:   luma 77.62 dB (max diff 1) | chroma 51.18 dB (max diff 2)
NV12 1920x1080 -> NV12 2560x1440: luma 58.90 dB (max diff 1) | chroma 54.46 dB (max diff 1)
NV12 1920x1080 -> NV12 3840x2160: luma 58.42 dB (max diff 1) | chroma 54.93 dB (max diff 2)
NV12 1920x1080 -> P010 1920x1080: average inf dB (bit-exact, GStreamer v4l2convert)

RGB jobs using BA24, interpreted as B, G, R, A in memory:
NV12 1920x1080 -> BA24 1920x1080: alpha [255], colour 47.52 dB, max diff 5
NV12 1920x1080 -> BA24 1280x720:  alpha [255], colour 48.50 dB, max diff 4
NV12 1920x1080 -> BA24 3840x2160: alpha [255], colour 48.01 dB, max diff 5
BA24 1920x1080 -> NV12 1920x1080: luma 56.14 dB (max diff 1) | chroma 53.33 dB (max diff 2)
BA24 1920x1080 -> NV12 1280x720:  luma 58.86 dB (max diff 1) | chroma 52.24 dB (max diff 2)

Same BA24 jobs, interpreted as advertised V4L2_PIX_FMT_ARGB32 (bytes A, R, G, B):
NV12 1920x1080 -> BA24 1920x1080: first pixel bytes [226, 127, 127, 255] vs reference RGB [127, 127, 227]; RGB 7.95 dB, max diff 228
NV12 1920x1080 -> BA24 1280x720:  RGB 7.95 dB, max diff 228
NV12 1920x1080 -> BA24 3840x2160: RGB 7.95 dB, max diff 228
BA24 1920x1080 -> NV12 1920x1080: luma 18.07 dB (max diff 90) | chroma 12.11 dB (max diff 163)
BA24 1920x1080 -> NV12 1280x720:  luma 18.07 dB (max diff 90) | chroma 12.11 dB (max diff 163)
```

Gap keeping this row at `partial`: the driver advertises `BA24` (`V4L2_PIX_FMT_ARGB32`, which V4L2 defines as memory bytes `A, R, G, B`), while the hardware reads and writes `B, G, R, A` (`V4L2_PIX_FMT_ABGR32` / `AR24`). Standard userspace trusts the fourcc label: GStreamer `v4l2convert` NV12 -> ARGB produced wrong colours (`2.46 dB` PSNR against FFmpeg at 1080p, 720p, and 2160p), and `v4l2convert` ARGB -> NV12 failed preroll (`Device '/dev/video10' does not support bt709 colorimetry; Device wants 2:3:7:1 colorimetry`). In `drivers/media/platform/apple/scaler/apple-scaler-hw.c` (both at tag `aurora-7.3.0-14` and `aurora-silicon/linux` `main` `4311813b233c`), `asc_formats` pairs `V4L2_PIX_FMT_ARGB32` with the comment `"Bytes B, G, R, A in memory"`, while the `V4L2_PIX_FMT_ABGR32` entry is limited to M5 (`msr23_only`). P010 input and AL8V were not tested.

## nfc

Read-only kernel log, sysfs, and interrupt check for `apple-stockholm 1-0c` (`/soc/spmi@24a829300/nfc@c`, `apple,t8103-stockholm-spmi`):

```
apple-stockholm 1-0c: NCI 1.0 controller, manufacturer 0x04, firmware ba0102b2, 5 RF interfaces; parked off
151: 2 0 0 0 0 0 0 0  apple_spmi 166 Edge 1-0c
152: 0 0 0 0 0 0 0 0  apple_spmi 163 Edge 1-0c
```

The controller answers over SPMI and parks cleanly with 0 error interrupts. RF polling, tag reads, suspend/resume, and driver unbind/rebind were not tested, hence partial.

## usb-pd

Both `tps6598x` (`apple,cd321x`) controllers are bound (`2-0038` on `port0`, `2-003f` on `port1`), `usb_power_delivery_revision=2.0`, `usb_typec_revision=1.2`:

```
tps6598x-source-psy-2-0038: online=1 usb_type=C [PD]
port0: power_role=source [sink] data_role=host [device] power_operation_mode=usb_power_delivery
macsmc-ac: online=1 input_power_limit=60000000 power_now=3630626..10467062

tps6598x-source-psy-2-003f: online=0 usb_type=C [PD]
port1: power_role=[source] sink data_role=[host] device vconn_source=yes power_operation_mode=usb_power_delivery
```

Charging over USB-PD on `port0` works (60 W SMC input limit, up to 48.9 W into the battery in UPower history, and active charging verified under `battery`). Earlier in the same boot, during a Thunderbolt peer reconnect on `port1`, the kernel logged:

```
tps6598x 2-003f: failed to configure Type-C connection: -67
```

Not tested: charging from `port1` (cable swap), fast-charge peak wattage, or measured downstream power delivery to a bus-powered device. Hence partial.

## power-profiles

`omarchy-power-profiles-daemon 0.30-11` (`powerprofilesctl list`) exposes `performance`, `balanced` (default), and `power-saver` with `CpuDriver: cpufreq` and `PlatformDriver: placeholder`. `/sys/class/platform-profile` is empty (`apple-clpc` has no bound device) and `aurora-power-budget` is not installed.

Profile transitions (`balanced` -> `power-saver` -> `performance` -> `balanced`):

```
balanced:    policy0=schedutil:2064000   policy4=schedutil:3204000   boost=1
power-saver: policy0=schedutil:2064000   policy4=schedutil:2988000   boost=0
performance: policy0=performance:2064000 policy4=performance:3204000 boost=1
restored:    balanced (boost=1, policy4=3204000)
```

`power-saver` disables `cpufreq/boost` (dropping Firestorm from 3204 to 2988 MHz), and `performance` sets both clusters to the `performance` governor. Because no `platform_profile` or macOS-like power-budget daemon is active on this install, this row is partial.

## smc

Passive follow-up on the same kernel (`7.3.0-14-1-ARCH`) extending `20261215-omarchy-maclab.md`:

- `macsmc-ac`: `online=1`, `input_power_limit=60000000` uW, live input power reported (`3.63`–`10.47 W` across idle and charging checks; `5.8 W` snapshot).
- Lid switch: `systemd-logind` recorded `Lid opened.` and `Lid closed.` events in this boot (`04:03`, `09:34`, `09:39` CET).
- Power button: prior boots on this kernel recorded `macsmc-input: Triggering forced shutdown!` on long power-key press.
- RTC: both `/sys/class/rtc/rtc0` and `/sys/class/rtc/rtc1` match system time within 2 s.
- Untested: active fan spin under thermal load (fan read `0 rpm` throughout) and RTC wake (needs suspend). Hence partial.

## usb

- USB4 XDomain link to a peer Mac (`0-1`) is up at `20.0 Gb/s` with `2` lanes each way (`rx_speed`, `tx_speed`, `rx_lanes`, `tx_lanes`), and `thunderbolt0` (`thunderbolt-net`) carries traffic (`30` RX errors, `29` missed counted since boot).
- The kernel logged 4 `thunderbolt 0-1: host disconnected` events earlier in this boot; the peer reconnected after each.
- `lsusb` shows only the two root hubs (`1d6b:0002` USB 2.0 and `1d6b:0003` USB 3.0); no USB-C data device or Thunderbolt peripheral/dock was attached or tested. Hence partial.

## reboot

Passive check of persistent journal history across boots `-14` through `-1` (all running `7.3.0-14-1-ARCH`):

- 12 boots ended cleanly with `systemd-logind: System is rebooting.` and booted cleanly into the next boot.
- 2 boots (`-7`, `-6`) ended with `macsmc-input: Triggering forced shutdown!` after a long power-key press.
- `apple-watchdog` is registered as `/dev/watchdog0` (expiry reset was not triggered).
- No normal clean `poweroff` appears in the journal. Hence partial.

## kbd-backlight

UPower `KbdBacklight.SetBrightness` accepted `64`, `255`, and `0` in turn; both `/sys/class/leds/kbd_backlight/brightness` and UPower read back each value identically, starting and ending at `0`. Because the lid was closed, physical illumination was not verified by eye (consistent with `display: partial` on this board). Hence partial.

## Not set from this run

- `video-enc`: left untouched in `status/j293.yml`. On running kernel `7.3.0-14-1-ARCH` (`aurora14`) and stub `13.5`, `apple-ave` fails probe (`apple-ave 267100000.video-codec: error -EINVAL: unexpected firmware segment sizes (TEXT 0xcc000 DATA 0x128000)`), tracked in open `aurora-silicon/linux#5945`; `aurora18` installed on disk was not booted.
- `deep-sleep`: existing `working` row left untouched. No suspend was attempted here; on stub `13.5`, this Mac logs `apple-sleep: deep sleep: /soc/dcp@231c00000 firmware-compat 13.5.0 has no deep-sleep wake path` and `no deep-sleep GPU backend`, keeping `s2idle` as default.
- `bench-cpu` / `bench-gpu`: Geekbench 6 is not installed and the host was not idle.
- `bluetooth`: masked on purpose on this install.
- `boot`, `stub-272`, `s2idle`, `nvram`, `nvme`, `sep`, `speakers`, `display`, `ext-display`, `usb4-pcie`, `egpu`, `tb-display-tunnel`, `wake-on-lan`, `headphones`, `display-audio`, `hdcp`, `mics`, `mic-lid-disconnect`, `camera`, `capture-privacy-overlay`, `cam-privacy-led`, `input`, `touchbar`, `touchid-*`, `secure-boot`, `device-security`, `boot-attestation`, `boot-kbd-*`: require default cmdline, 27.2 stub, lid open, attached peripherals, GNOME, or disruptive sleep/reboot.
