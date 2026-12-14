# J614s default-install receipt, 2026-12-14

Sanitized local receipt for a MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU / 16-core GPU, 24 GB).
All results are from the default install with the stock kernel and its own DTBs and the default
command line. No benchmark rows are claimed.

## Identity

| Item | Value |
| --- | --- |
| System | Aurora Fedora Remix 45, KDE Wayland |
| Kernel | `kernel-aurora 7.3.0-57.fc45.aurora` = linux main `84734bd09c79`, built 2026-12-08 |
| Mesa | `mesa-aurora 26.3.0-42`; Vulkan Borealis, Mesa 26.3.0-devel `git-73256d5c5e` |
| Firmware | os-fw stub 26.6.2, system-fw 27.2, aura `1.0.0b20-gfaaeed17`, U-Boot 2026.07 |
| CPU / GPU / RAM | Apple M4 Pro, 12 cores (8P max 4512 MHz + 4E max 2592 MHz), G16S B1 16-core GPU, 24 GB |
| Display | 3024x1964 @ 120 Hz, backlight 0-600, 74 px notch shown |

Commands: `uname -a`; `cat /etc/os-release`; `rpm -q kernel-aurora mesa-aurora-vulkan-drivers
mesa-aurora-dri-drivers`; device-tree `/chosen` firmware properties; `lscpu`.

## Boot and desktop

Commands: `uname -a`; `lscpu`; desktop session check.

Result: the default install booted the stock kernel with its own DTBs and default command line
to the KDE Wayland desktop. 12 CPUs online, 24 GB visible.

## Display

Commands: `kscreen-doctor -o`; DRM connector status reads; brightness sysfs read.

Result: eDP-1 connected, 3024x1964, current mode 3024x1964@120.00 Hz. The mode list also
advertises 3024x1964 at 60.00, 59.94, 50.00, 48.00 and 47.95 Hz. Scale 1.7, geometry
0,0 1779x1156. Brightness 318/600 (53%). DP-1..3, HDMI-A-1 and USB-1 connectors disconnected;
no external display was attached.

## Refresh

Commands: `kscreen-doctor -o`; `kscreen-doctor output.eDP-1.mode.2` (3024x1964@60.00);
`kscreen-doctor output.eDP-1.mode.1` (3024x1964@120.00); `dmesg` after the switches.

Result: 120 -> 60 -> 120 Hz switched cleanly, panel active on each mode, no DCP crash or DRM
error. The dmesg tail shows normal DCP modeset/backlight messages only. Other advertised
ProMotion rates were not switched in this run.

## Notch

Commands: `kscreen-doctor -o`; display observation.

Result: 74 px notch shown on the 3024x1964 panel. `kscreen-doctor -o` reports the full-panel
geometry 0,0 1779x1156 at scale 1.7. Desktop placement/safe area below the camera housing was
not visually verified.

## GPU

Commands: `glxinfo -B`; `vulkaninfo` (summary and device features); `glmark2`.

Result: OpenGL 4.6 (Compatibility) and GLES 3.2 on `Apple M4 Pro (G16S B1)`, Mesa 26.3.0-devel
(git-73256d5c5e), accelerated yes. Vulkan instance 1.4.363, GPU0 `Apple M4 Pro (G16S B1)`,
driver Borealis, Mesa 26.3.0-devel (git-73256d5c5e); `vulkaninfo` reports rayQuery=true and
meshShader=true feature flags (no ray-tracing or mesh workload run). `glmark2` 800x600
windowed score: 5746.

## Speakers

Commands: `wpctl status`; tone playback through the built-in speakers; by-hand
`aurora-speaker-upgrade run` (user-approved); status/selfcheck readback.

Result: on the default install the built-in speakers were silent: the installed speakerguardd-v2
package (built 2026-12-07) predates the AID34 gate row from speakerguardd#386. After the by-hand
`aurora-speaker-upgrade run`, speakerguardd v2 owned the speakers, selfcheck passed, and a tone
was audible at 25% and 60% volume. This is an observation only; no tuning or calibration values
are recorded here.

## Headphones

Commands: `amixer -c 2 contents` (Headphone Jack / Headset Mic Jack controls); `wpctl status`;
tone playback; unplug recheck.

Result: the jack switch turned on when plugged, PipeWire switched the default sink to
Headphones, the tone was audible, and on unplug the speakers were unmuted and active again.

## Microphones

Commands: `wpctl status`; `arecord -l`; default-source capture via PipeWire at 48 kHz with
level analysis; `speaker-test` 440 Hz tone through the speakers during an 18 s capture.

Result: default source `sgv2.mic.j614` (AppleJ614HPAI v2 graph) captures. Background TV audio:
mean -61.7 dB, max -49.3 dB (raw array -72/-51). Voice 15 s: mean -62.1 dB, max -44.6 dB.
A 440 Hz tone played through the speakers at about 24% 6 s into an 18 s capture raised the mic
peaks from about -40 dB to -33.7/-34.6/-16.4 dB at seconds 6-8, returning to about -39 dB.
The LP microphone is not exposed in PipeWire (raw ALSA `arecord -l` still lists lpai). These
captures were taken after the by-hand speaker upgrade, on the v2 mic graph.

## Camera

Commands: `v4l2-ctl --list-devices`; capture from `/dev/video0` at 1920x1080 NV12 via
`ffmpeg`/V4L2, frame statistics and JPEG size check; `dmesg`.

Result: /dev/video0 is the MacBook Pro Camera (apple-isp). 1920x1080 NV12 capture worked. The
first frame was dark (YAVG 23.8); after 1.5 s warm-up the frame was non-blank (YAVG 132.7,
YMIN 3, YMAX 255, 78 KB JPEG). dmesg records `no apple/ispane-j614s.afpp (-2): no ANE endpoint,
no MLVNR`.

## Camera privacy LED

Commands: camera capture on /dev/video0; visual check; `dmesg`.

Result: the green LED in the notch lit during capture (seen by the user). dmesg describes it as
`best-effort software camera indicator via the DCP; not a privacy guarantee`.

## Touch ID

Commands: `fprintd-enroll` (right index); `fprintd-verify`; `sudo -k; sudo echo ok`; KDE
lock screen (Meta+L) touched with a non-enrolled finger, then the enrolled finger; audit and
journal reads for authentication results.

Result: the right index finger was enrolled across 5 stage passes. `fprintd-verify` returned
verify-match. `sudo` was authorised through `pam_fprintd` with no password typed (audit
grantors=pam_fprintd, res=success). On the KDE lock screen a non-enrolled finger was rejected
by the SEP and the enrolled finger unlocked. Polkit prompts also authenticated via
`pam_fprintd`. The only KDE-side noise was cosmetic worker timeout messages.

## Video decode

Commands: `gst-inspect-1.0` (v4l2slh264dec, v4l2slh265dec, v4l2slvp9dec, v4l2slav1dec,
v4l2convert, v4l2h264enc, v4l2h265enc); `v4l2-ctl --list-devices`; `vainfo`. Clips were
generated locally at 1920x1080 from `ffmpeg` `testsrc2` / GStreamer `videotestsrc`
(H.264, HEVC, VP9, AV1; 60-120 frames each; the H.264/HEVC decode inputs were the locally
AVE-encoded clips). Hardware decode used `gst-launch-1.0` pipelines with
`v4l2slh264dec` / `v4l2slh265dec` / `v4l2slvp9dec`; output frames were compared to
`ffmpeg` software decode (`-f rawvideo`, PSNR filter). VA-API decode used `ffmpeg
-hwaccel vaapi` with the `v4l2-request` driver on `/dev/video12` (avd).

Result: AVD stateless HW decode at 1080p was bit-exact against software decode (PSNR y/u/v
inf) for H.264, HEVC and VP9. VA-API (libva v4l2-request) decoded HEVC and VP9 via avd OK.
The H.264 VA-API refusal was on a Baseline-profile test clip, which ffmpeg does not
accelerate through VA-API by design (vainfo lists Constrained Baseline/Main/High). No kernel
errors were logged during the tests.

## AV1 decode

Commands: local 1080p AV1 clip generated from `testsrc2` with `libsvtav1`; hardware decode
via `gst-launch-1.0 ... ! v4l2slav1dec ! ...`, compared to `ffmpeg` software decode
(PSNR); VA-API decode via `ffmpeg -hwaccel vaapi` with libva v4l2-request.

Result: 1080p AV1 HW decode via `v4l2slav1dec` was bit-exact against software decode
(PSNR y/u/v inf, 0 errors). VA-API AV1 decode worked via avd (`/dev/video12`).

## Video encode

Commands: `gst-launch-1.0` `videotestsrc` 1920x1080 -> `v4l2h264enc` / `v4l2h265enc`
(AVE, `/dev/video15`/`/dev/video16`) with parser and muxer; `ffprobe` frame count; visual
comparison against the source frames.

Result: both encoders produced valid 1080p streams with 120/120 frames decoded back and
visually correct against the source. Encoder PSNR vs source (~24 dB) is dominated by the
SMPTE pattern's random-noise patch and default bitrate, not a defect. The separate MCTF
pre-filter (`apple-ave-mctf`) was not exercised.

## Scaler

Commands: `gst-launch-1.0` local 1920x1080 NV12 test source (60 frames) -> `v4l2convert`
(apple-scaler, `/dev/video19`) -> 1280x720 NV12 output; output frame dimensions and image
content checked.

Result: 1080p NV12 -> 720p NV12 ran 60 frames, exit 0. The output frame was 1280x720 and its
image content matched the scaled source.

## Bluetooth

Commands: `bluetoothctl show`; `bluetoothctl pair`, `trust`, `connect` with the headset
address redacted; `bluetoothctl info`; `wpctl status`; tone playback.

Result: controller powered (public address redacted); a Bluetooth audio headset was paired,
trusted and connected. Audio Sink / A2DP active profile a2dp-sink = AAC, 48 kHz stereo sink;
tone played. HFP/HSP profiles available.

## Battery and charging

Commands: `upower -d`; charge threshold sysfs reads/writes
(`charge_control_start_threshold`, `charge_control_end_threshold`); `upower` polling.

Result: macsmc-battery telemetry live (94.1% snapshot, 61.43 Wh / 65.28 Wh full, 71.24 Wh
design, 31.5 C) and macsmc-ac online. Charge-limit test: at 97% and Charging with thresholds
100/100, setting the end threshold to 80 stopped charging (Not charging, capacity 97%) for
10 s; restoring the end threshold to 100 resumed Charging.

## MagSafe

Commands: unplug and replug MagSafe; `macsmc-ac online` and battery state reads; visual LED check at 100%.

Result: unplug gave macsmc-ac online 0 and battery Discharging; replug gave online 1. The charge LED was green at 100% (user observed). The amber charging LED was not observed.

## Power profiles

Commands: `powerprofilesctl list`; `powerprofilesctl set performance`,
`powerprofilesctl set power-saver`, `powerprofilesctl set balanced`; platform_profile check.

Result: performance, balanced and power-saver are exposed and apply via platform_profile
(balanced active at capture). Per-profile power or clock budgets were not measured.

## CPU frequency scaling

Commands: `lscpu`; reads of
`/sys/devices/system/cpu/cpufreq/policy*/scaling_driver`, `scaling_governor`,
`scaling_max_freq`, `scaling_cur_freq`; 12-core load for 90 s with clock sampling.

Result: apple-cpufreq with schedutil on 3 policies: two 4-core P policies max 4512 MHz and one
4-core E policy max 2592 MHz. Single-core load reached 4512 MHz; all-core load burst to
4512 MHz then sustained about 2616/2592 MHz for 90 s. Snapshot current clocks were
2868/2112/3096 MHz. Policy minimums are 1260 MHz (P) and 1020 MHz (E).

## CPU performance counters

Commands: `/sys/bus/event_source/devices` read; `perf stat` user-space event counts on cpu0 (P core) and cpu1 (E core) for the same workload; `perf_event_paranoid` read.

Result: `apple_t6040_pmu` is registered as a perf PMU. `perf stat` counted cycles, instructions, branches and branch-misses on both core types: cpu0 (P) 2,084,178,609 cycles / 11,048,064,792 instructions / 2,342,600,793 branches / 4,579,885 branch-misses; cpu1 (E) 2,894,255,539 cycles / 11,048,065,594 instructions / 2,342,600,795 branches / 6,768,422 branch-misses. Counting was user-space only because `perf_event_paranoid=2`.

## CPU identification

Commands: `cpu-x --dump`; `lscpu`; `rpm -q`; firmware property read.

Result: all 12 CPUs online (0-11): 8 P cores 1260-4512 MHz, 4 E cores 1020-2592 MHz,
Apple M4 Pro, board J614s, 24 GiB LPDDR5 8533 MT/s, BIOS aura 1.0.0b20-gfaaeed17 / U-Boot
2026.07. CPU-X reports 12 threads (its core-count field reads 1; lscpu reports 12 CPUs online).

## USB-C data

Commands: `lsusb`; `lsblk -f`; sysfs USB device speed/version and Type-C role reads;
mount vfat, write/read/delete/unmount on each USB-C port.

Result: Kingston DataTraveler 3.0 (115.5G, vfat): write, read, delete and unmount OK on all
three USB-C ports visited.

| Port | Link speed | USB version |
| --- | --- | --- |
| USB-C Right | 5000 Mb/s | USB 3.2 |
| USB-C Left Back | 5000 Mb/s | USB 3.2 |
| USB-C Left Front | first plug 480 Mb/s, replug 5000 Mb/s | USB 2.10 first plug, USB 3.2 replug |

The Left Front first-plug 480 Mb/s was a transient negotiation result; a replug reached
5000 Mb/s. USB4/Thunderbolt was not tested (no Thunderbolt/USB4 device attached).

## AOP sensors

Commands: `/sys/bus/iio/devices/iio:device*/name` reads; raw and scale sysfs reads for each
AOP IIO device; values computed as raw * scale.

Result: six AOP IIO devices present: aop-sensors-als, aop-sensors-las, aop-sensors-devmotion6,
aop-sensors-als-temp, aop-sensors-accel, aop-sensors-gyro. ALS illuminance 458.251373 lux
(~458 lux), colour temperature 5368.579101 K (~5370 K). Lid angle raw 113 * 0.017453293 rad =
1.972 rad = 113.0 deg. Accelerometer at rest: x 0.015, y -0.058, z -9.702 m/s^2 (gravity on Z).
Gyroscope at rest: x 0.00319, y/z 0.00106 rad/s, sampling 50 Hz. als-temp in_temp_input 26757
(26.757 C). devmotion6 quaternion is present (its reported scale is 0).

## Keyboard backlight

Commands: `ls /sys/class/leds`; `apple::kbd_backlight` max/brightness reads; write 255 to `brightness`, read back, visual check.

Result: LED class device `apple::kbd_backlight` exists with range 0-255. Brightness was set to 255 via sysfs, read back 255, and the keys were visibly lit (user observed).

## Input (observation)

Commands: `libinput list-devices`; manual keyboard, function-key and trackpad checks.

Result: keyboard keys and function keys work (US layout); trackpad pointer, click, two-finger scroll, pinch zoom and 3-4 finger gestures work. libinput reports tap-to-click disabled, disable-while-typing enabled and clickfinger for the Apple MTP multi-touch trackpad. The user saw two spurious clicks while typing; under investigation. Observation only; no status row.

## NVMe storage (observation)

Commands: `nvme list`; `lsblk -o NAME,SIZE,MODEL,MOUNTPOINTS`; sysfs queue discard/trim reads;
`systemctl status fstrim.timer`; 2 GiB `dd` O_DIRECT write and read (`oflag=direct`);
`fio` with 1 MiB blocks, QD32, O_DIRECT on a 4 GiB file (removed afterwards);
`fstrim -v /`.

Result: APPLE SSD AP0512Z 500.28 GB identified (nvme0n1 465.9G plus nvme0n2/nvme0n3
namespaces, 4 KiB format). System partitions on nvme0n1 are mounted (EFI, boot, root
and user-data filesystems). 2 GiB O_DIRECT dd single-stream QD1: write 3.0 GB/s, read
2.2 GB/s. `fio`: sequential write 4051 MiB/s (4248 MB/s), sequential read 6225 MiB/s
(6527 MB/s); 4 KiB random read QD64 252k IOPS (983 MiB/s). `fstrim -v /` trimmed 105.9 GiB
(113687109632 bytes). DISC-GRAN 4K, DISC-MAX 2T; fstrim.timer enabled. Flush across
sleep was not tested. Observation only; no status row is claimed.

## Secure Enclave

Commands: `ls -l /dev/sep*`; `/sys/class/misc/hw_random` current/available reads;
64 KiB read from `/dev/hwrng` with timing, entropy, distinct-byte and zlib-ratio checks;
Touch ID enrol/match.

Result: /dev/sep-bio, /dev/sep-bio-rearm, /dev/sep-key and /dev/sep-pnon exist. `apple-sep`
is the current hwrng. A 64 KiB read from `/dev/hwrng` ran at 12.1 kB/s (5.40267 s), with
entropy 7.9972 bits/byte, all 256 distinct byte values and zlib ratio 1.0004. The mailbox
was exercised indirectly by Touch ID enrol/match. Secure storage was not tested.

## Hardware AES crypto (observation)

Commands: `/proc/crypto` reads for AES ciphers; `cryptsetup benchmark` (memory only, aes-xts
256b).

Result: apple-aes registers `ctr-aes-apple-sio`, `cbc-aes-apple-sio` and `ecb-aes-apple-sio`
(priority 150, selftest passed). `xts(aes)` is served by `xts-aes-ce` (priority 300; also
neonbs 250 and lib 110). `cryptsetup benchmark` aes-xts 256b: about 4.3 GiB/s encrypt and
decrypt. The apple-aes engine was not exercised directly. Observation only; no status row.

## CPU idle

Commands: cpuidle state reads for cpu0 and cpu11; current driver and governor reads.

Result: `apple_idle` driver with the `menu` governor. There are two states, both named WFI
with description "CPU clock-gated" and latency/residency 1 us; there is no deeper state.
State 0 had a few thousand uses and state 1 millions of uses (about 5.22e9 us total residency
on cpu0).

## SME

Commands: `/proc/cpuinfo` Features / `lscpu` read; SME test program executing `smstart`,
`rdsvl`, `zero {za}` and `smstop` (HWCAP2 check).

Result: `sme` and `sme2` are set in the CPU features and HWCAP2 SME/SME2 are set, with the
SME sub-features (`smei16i64`, `smef64f64`, `smei8i32`, `smef16f32`, `smeb16f32`,
`smef32f32`, `smei16i32`, `smebi32i32`). The test program executed `smstart`, `rdsvl`,
`zero {za}` and `smstop` successfully (exit 0); streaming vector length 64 bytes (512 bits).

## Hardware RNG (observation)

Commands: `/sys/class/misc/hw_random` current/available reads; 64 KiB read from `/dev/hwrng`.

Result: `apple-sep` is registered and is the current hwrng. The 64 KiB read is recorded in
the Secure Enclave section: 12.1 kB/s, entropy 7.9972 bits/byte, 256 distinct byte values,
zlib ratio 1.0004.

## Neural Engine

Commands: `/dev/accel` node check; `dmesg | grep -i ane`.

Result: accel0 and H16 accel node ready; kernel log shows 484000000.ane added to IOMMU group 18.
No inference workload was run.

## SMC fans and thermals

Commands: `sensors`; read-only fan sysfs reads (`fan*_input`, `fan*_target`) and
`thermal_zone1` (cpu-die-thermal); `stress-ng --cpu 6` and `stress-ng --cpu 12` on AC with
4-5 s samples; `cpufreq` and cooling-device reads; `libinput debug-events` for the power key.
Manual fan control was not used (no writes to fan sysfs).

Result: idle CPU die about 43-50 C, GPU about 45 C, battery about 31 C, both fans off. The
fans stay with the SMC's automatic policy:

| CPU die | Fans (target, rpm) |
| --- | --- |
| below ~98 C | off (target 0) |
| 98.5 C | targets go to the minimum, 2317 / 2502 |
| 100-104 C | at the minimum |
| 104.2 C | targets leave the minimum (2375 / 2565) |
| 107.8-108.8 C | rising (2435-2511 / 2629-2711); test stopped at 108 C |

This matches the macOS curve measured on the J616s (linux#579, linux#670: off below ~100 C,
minimum at ~100 C, leaving the minimum at ~104.5 C). In the 12-core run (balanced profile)
the P cores held 4512 MHz until the die passed ~107 C, when the CPU cooling devices stepped
in (P cores 4416 MHz). Peak 108.8 C; 10 s after stopping the die was 71 C, and 20 s after
stopping the fans were off again. `thermal_pressure_level` stayed 0.

AC adapter: `macsmc-ac` online goes 0 on MagSafe unplug and 1 on replug. The power key
reports KEY_POWER press/release through "Apple SMC power/lid events". The lid switch exists
on that device but was not exercised, and RTC wake was not tested.
## Wi-Fi (observation)

Commands: `nmcli device wifi list`; `iw phy phy0 info`; `iw dev wld0 link`.

Result: wld0 connected on 5 GHz, channel 56 (5280 MHz), 160 MHz width, 270 Mbit/s, 100% signal
(SSID, interface address and BSS details redacted).

## Not covered by this receipt

s2idle and deep-sleep/wake, external display/HDMI/VRR/HDR/HDCP/display audio, NVRAM, ProRes,
JPEG, MCTF pre-filter, MagSafe amber charging LED, SEP secure storage, CPU deep idle states,
kernel-mode perf counting, direct apple-aes engine exercise, NVMe flush across sleep,
USB4/Thunderbolt tunnels and peer-to-peer, SDXC, wired/wireless wake-on-LAN, SMC fan-control
writes/lid/power button/RTC wake, and Geekbench benchmarks.
