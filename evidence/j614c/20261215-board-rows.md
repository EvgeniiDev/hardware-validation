# J614c board rows, December 14 and 15, 2026

The board's tester checked a 14-inch M4 Max MacBook Pro (J614c, `Mac16,6`, 16-core CPU, 40-core GPU, 64 GB) running Aurora ALARM with GNOME on Wayland, on the 26.6.2 stub (system firmware 27.2). Unless a section says otherwise, the results are for the repository kernel `7.3.0-1-61-ARCH` (`acc5677327eb`), Mesa `53d0ae50e04` and aura `1.0.0b20.r20261213` (Stage 2 `1.0.0b20-179-gb8c198bd`), with the default command line and the kernel's own DTBs.

## Lab report

An Omarchy Mac Lab run (`lab test` 0.2.29) on the previous kernel, Linux main `1d14c97bea` with Mesa `a2c82659aa2` and the same aura: 46 pass, 0 fail, 1 gap, 42 skip. The skips are Omarchy integration checks, checks that need Hyprland or tools that were not installed, and checks that need something plugged in. The tester confirmed every answer the run marks as unconfirmed (headphone jack, keyboard keys, trackpad, Touch ID unlock, USB devices). [Lab report](https://lab.omarchy-mac.org/reports/F2AeyvYLwAodx3U9LCbnTtix)

The run reports the SEP attached with its keystore open, Touch ID ready, the camera delivering 30 of 30 1080p frames, the AOP light, lid-angle and motion sensors reading, both fans readable, 57 temperature channels, the charge limit set to 80 % and read back from the SMC, a deep lid sleep with Wi-Fi back 7.5 s after wake, all three CPU clusters scaling (P 1260–4512 MHz, E 1020–2592 MHz), the NVMe healthy at 6.2 GB/s read and 7.3 GB/s write, and Vulkan 1.4 and OpenGL 4.6 on the GPU. On battery, a 10-minute deep sleep drained no measurable charge.

## Daily use

The tester uses this Mac daily since its first boot in November 2026 ([linux#1332](https://github.com/aurora-silicon/linux/issues/1332)) and reports these as working in that use:

- Reboot and power off; Enter on the internal keyboard in Limine; `asahi-nvram`.
- Touch ID for GDM, the lock screen and `sudo`. With the lid closed and two external displays, no fingerprint prompt appears; with the lid open, it does.
- The internal panel with brightness control, 60 and 120 Hz and VRR, and the desktop kept below the notch.
- The HDMI port, and audio over HDMI (rechecked on December 15).
- Microphones since the first boot, the headphone jack, the camera with GNOME's capture indicator and the green camera LED.
- Wi-Fi on 5 GHz (the network has no 6 GHz band), Bluetooth game controllers.
- Keyboard, trackpad with Force Touch, keyboard backlight.
- Charging on MagSafe and USB-C, the SD card reader, fans spinning up under load.

## Displays

Three USB-C displays together with the internal panel, at 60 Hz and with VRR, at 100–225 % scale, showed no corruption on Linux main `1d14c97bea`. [linux#4173](https://github.com/aurora-silicon/linux/issues/4173#issuecomment-7703470435) Four displays at once were not tried.

HDR: with GNOME's colour mode set to `bt2100`, mpv (`--vo=gpu-next --target-colorspace-hint=yes`) handed PQ BT.2020 to the compositor, and the kernel reports `panel EDR headroom up to 16.000`. The tester saw no difference between HDR and tone-mapped playback. Full-screen PQ white at backlight 38/600 on battery drew 12.3 W at PQ 203, 16.2 W at PQ 1000, 14.2 W at PQ 1000 tone-mapped and 14.1 W at PQ 203 again. The noise between the two PQ 203 steps is about 2 W, so this shows no clear HDR luminance boost.

## Benchmarks

Geekbench 6.7.3 (Linux AArch64 preview) on MagSafe power:

- CPU: single-core 3685, multi-core 24077. [Result](https://browser.geekbench.com/v6/cpu/19600525)
- GPU Vulkan: 261101. [Result](https://browser.geekbench.com/v6/compute/7017195)
- GPU OpenCL (rusticl): 83995. [Result](https://browser.geekbench.com/v6/compute/7017196)

## CPU identification

CPU-X 5.4.1 (`cpu-x --dump`) names the board (`J614c`), the firmware (aura `1.0.0b20-179-gb8c198bd`, U-Boot `2026.07-gc34d0d8c0a92`), the CPU vendor (Apple, implementer `0x61`, part `0x59`) and 16 threads. On arm64 it leaves the caches and the core count per cluster empty and shows one CPU type. `lscpu` fills them in: Apple M4 Max, 16 CPUs online in one socket, 4 E cores at 1020–2592 MHz and 12 P cores at 1260–4512 MHz, 36 MiB of L2 in 3 instances. The cpufreq policies are `policy0` (CPUs 0 and 5–9), `policy1` (CPUs 1–4) and `policy10` (CPUs 10–15), all on schedutil. A busy loop pinned to each CPU in turn brought every P core to 4512 MHz and every E core to 2592 MHz.

## CPU performance counters

With `perf_event_open` from user space, a loop of 1.2 × 10⁹ instructions counted between 1,200,000,131 and 1,200,000,527 user-space instructions on a P core of each P cluster (CPU 0 and CPU 10) and on an E core (CPU 1). On the E core, cycles divided by wall time came to 2.56 GHz against its 2.59 GHz maximum.

## NVMe

The SSD advertises discard with 4 KiB granularity, and btrfs runs with `discard=async`; this boot had already discarded about 2.2 GB. After a deep sleep from 10:18 to 12:25, the driver reset the controller before any I/O and logged no error.

## USB

A Samsung T7 Shield on a USB-C port connected at USB 3.2 Gen 2 (10 Gb/s), mounted, and kept working across the lab run's 10-minute deep sleep. No Thunderbolt or USB4 device was tested.

## USB-C power

With MagSafe unplugged and the battery full, a 20 W USB-C charger went into each USB-C port in turn. On each port (`port1` left back, `port2` right, `port3` left front) the Mac became the sink of a PD contract with a 19.98 W input limit, AC came online, and the battery power dropped from about −5 W to 0 within 2 s while the Mac drew 4–7 W from the charger. A Plugable UD-ULTC4K dock on the left-front port negotiated 60 W and brought up DisplayPort alt mode (two lanes, USB 3 kept) and its USB 3 hubs. The dock took 43 s to be detected, which the tester knows as this dock's own flakiness. As a source, the Mac powered a Samsung T7 Shield (see USB). Apple's MagSafe power adapter on the right port, over two different USB-C cables, also gave a 60 W contract. The driver does not show the cable's e-marker, so this run cannot tell a 3 A cable limit from a Linux limit, and fast charging at 96 W or more is not shown.

## Media engines

Test clips were made with software encoders from `testsrc2` at 1080p. Hardware decoding went through VA-API with both Mesa's default driver and `v4l2_request`; frames were compared with ffmpeg's software decoder.

- Decode: H.264, HEVC Main, VP9, AV1 8-bit and AV1 10-bit were bit-exact. HEVC Main 10 decoded 60 of 60 frames with 0 errors through ffmpeg's automatic download; an explicit `hwdownload` to P010 failed after 2 frames with both drivers.
- Encode (AVE): H.264 46.4 dB PSNR through `h264_v4l2m2m` and 46.3 dB through VA-API; HEVC 43.0 dB through `hevc_v4l2m2m` and 43.1 dB through VA-API. The V4L2 path tags BT.709, so the comparison neutralises the colour tags.
- ProRes: `prores_v4l2m2m` encoded 60 of 60 frames from NV16 at 67.3 dB; the hardware decoder gave 50.566 dB against the source, the software decoder 50.565 dB.
- JPEG: GStreamer `v4l2jpegenc` encoded 30 of 30 valid 1920x1080 JPEGs; `v4l2jpegdec` decoded at 40.3 dB against software decoding.
- Scaler: GStreamer `v4l2convert` scaled 1080p to 720p and to 540p with a correct picture.

## MCTF

The stock module registers no MCTF node on this build. With `apple-ave.ko` rebuilt from `acc5677327eb` with the T6041 `25G83` entry marked qualified ([linux#6416](https://github.com/aurora-silicon/linux/pull/6416)), both encoders logged `MCTF filter at video18` and `MCTF filter at video20`. `aurora-camera-denoise-bench -b ave` on 30 noisy 1080p frames (27.57 dB PSNR-Y, SSIM 0.557 against the clean frames) gave 29.82 dB and SSIM 0.864, at 10.65 ms median latency and 1.6 ms of CPU per frame. A second run was byte-identical. H.264 and HEVC encoding still worked, and the kernel logged no DART or AVE fault.

## Neural Engine

[Vane](https://github.com/aurora-silicon/vane) `13536a1` compiled three of its test models for H16: `relu_fp16` (1 task), `mobilenet_v3_compact_fp16` (24 tasks) and `resnet18_compact_fp16` (39 tasks). `vane sim-hwx` produced the expected outputs from random FP16 inputs. On `/dev/accel/accel0` (ABI v3, H16), `vane-runner run-chain --max-ulp 0` matched all three exactly: 4096 of 4096, 320 of 320 and 512 of 512 values, at a median of 0.145, 0.153 and 0.149 ms per run.

## AES engine

The `apple_aes` driver registers `cbc-aes-apple-sio`, `ctr-aes-apple-sio` and `ecb-aes-apple-sio`, and the kernel's self-tests passed for all three. A comparison through AF_ALG was not possible: every `skcipher` bind returned ENOENT on this kernel, also for the generic `cbc(aes)`.

## Not tested

The 27.2 stub, a USB keyboard in the bootloader, secure boot, device security reporting, boot attestation, an external Touch ID keyboard, HDR, four displays at once, HDMI 2.1 high frame rates, HDCP, HDMI-CEC, Thunderbolt and USB4 devices, high-impedance headphones, the microphone cut-off with the lid closed, Center Stage, the 6 GHz band, fast charging over USB-C, hardware ray tracing and mesh shading (the extensions are exposed), and SME (the kernel hides it).
