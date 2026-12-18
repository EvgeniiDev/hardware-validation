# A18 Pro series

[Back to the board](../README.md) · [All features](../Features.md)

Target pin (27.2 stable gate — pending kernel pin lock): kernel `TBD` · Aura [`v1.0.0b21.1`](https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1) · firmware `27.2` ([`pin.yml`](../pin.yml))

✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | MacBook Neo<br>`j700` T8140 |
|---|---|
| Boot to desktop (default cmdline) | [✅⏳](evidence/j700/20261216-stable-9259190d.md) |
| On the 27.2 stub (stub + system firmware upgraded) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/368139cde75b205efaf04987fbf2589f65ec1122/evidence/j700/20261217-272-saved.md) |
| Internal display + brightness | [✅⏳](evidence/j700/20261216-stable-9259190d.md) |
| External display (USB-C/TB/HDMI) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-linux-6026-h2-dock.md) |
| Audio over HDMI / DisplayPort (incl. multichannel) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-msi-audio.md) |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-hdcp-msi-735485e6.md) |
| GPU full clocks + GL/Vulkan | [✅⏳](evidence/j700/20261216-stable-9259190d.md) |
| GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-rt-installed-5996.md) |
| Speakers (speakerguardd v2) | [⚠️](https://github.com/aurora-silicon/speakerguardd/issues/417) |
| Headphone jack | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-headphones-h3-735485e6.md) |
| Microphones (HQ default, LP hidden) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/20261218-sgv2-saved.md) |
| Mic hardware disconnect on lid close (capture recovers on open) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Camera | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| On-screen camera and microphone privacy indicator (GNOME) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-gnome.md) |
| Wi-Fi | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/368139cde75b205efaf04987fbf2589f65ec1122/evidence/j700/20261217-272-saved.md) |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-radio-wowlan-6ghz.md) |
| Bluetooth | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| Keyboard, trackpad, Force Touch | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/368139cde75b205efaf04987fbf2589f65ec1122/evidence/j700/20261217-272-saved.md) |
| Touch ID, built-in sensor (enrol + unlock + sudo) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ |
| Touch ID disabled while the lid is closed (clamshell; re-enabled on open) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Secure Enclave: mailbox, secure storage, TRNG | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-272-secure-boot-enforce.md) |
| Device Security reporting in GNOME Settings (individual fwupd checks) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote) | [⚠️](https://github.com/aurora-silicon/aurora-platform/issues/57) |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| SMC battery + charging (incl. charge limit) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| Power profiles (low power / balanced / performance, macOS-like budgets) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU frequency scaling (all clusters reach max, idle down) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU idle states (deep idle, residency) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU performance counters (perf on every core type) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Arm SME matrix unit (M4 / A18 Pro and later) | [⚠️](https://github.com/aurora-silicon/linux/pull/6775) |
| Sleep (s2idle) + wake | [✅⏳](evidence/j700/20261216-stable-9259190d.md) |
| Deep sleep (SoC off) + wake | [✅⏳](evidence/j700/20261216-stable-9259190d.md) |
| Reboot, power off, watchdog | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-platform.md) |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| Neural Engine | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| AV1 hardware decode (M3 / A18 Pro and later) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| JPEG encode + decode (hardware) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| ProRes encode + decode (hardware) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| Hardware scaler / colour converter (M2M) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| USB-C data, USB4/Thunderbolt | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-wowlan.md) |
| AOP sensors (ambient light / TrueTone, lid angle, accel/gyro) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261217-f45-signed-devsec.md) |
| Camera privacy indicator LED | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/f196744218948b3d9e724182752c18cd8ef9e890/evidence/fleet/20261213-linux-5295-panel-checks.md#j700-combined-kernel) |
| Hardware AES crypto engine (apple-aes) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| NFC (Stockholm, Apple Pay controller on SPMI) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Geekbench 6 CPU (single / multi) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-bench.md) |
| Geekbench 6 GPU (Vulkan + OpenCL) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-bench.md) |
| Bootloader keyboard: internal (U-Boot and GRUB) | [⚠️](https://github.com/aurora-silicon/u-boot/pull/119) |
| Bootloader keyboard: USB (U-Boot and GRUB, direct and via dock) | ⬜ |
| Desktop frame pacing and hardware cursor (GNOME and KDE Wayland) | [⚠️](https://github.com/aurora-silicon/linux/pull/5668) |

0 of 57 applicable cells working on target pin (50 stale working, 0 not applicable).

## Not working / partial

- ⚠️ **j700** Speakers (speakerguardd v2): 27.2, saved SGV2 0.75. Idle opening 17.2 dB below warm, 387 vs 211 ms. 100% sweep −24.89/−24.24 dBFS, THD 0.54/0.95%, 0 full-scale samples. (https://github.com/aurora-silicon/speakerguardd/issues/417)
- ⚠️ **j700** Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote): Stage 2 attached to the SEP on a one-shot diagnostic boot (6536dbg kernel, t8140 DTB with sep-handoff-version 1), OS identity read from the ESP: Touch ID kept (3 identities), 16 and 32 byte challenges 4/4 signatures, sealed log match, tamper rejected, strict offline verify PASS. Apple certificate chain unchecked. Saved boot restored. Default attestation pending. (https://github.com/aurora-silicon/aurora-platform/issues/57)
- ⚠️ **j700** Arm SME matrix unit (M4 / A18 Pro and later): Verified FULL PASS on linux#6775 (556655a98e83, identical diff to #6774) default cmdline: SME+SME2 VL=64 exposed by default, sme-tests-v2 (za-fork 1/0, za-ptrace 19/0/32 skip all 17 Set VL OK, zt-ptrace 3/0), libyuv r1922 (0x6703, 14/14), OpenBLAS-default (neoversen1) + ARMV8 + FFmpeg-scale all exit=0, deep x1 (rtc0) + identical post-deep PASS. Stays partial until #6774/#6775 merges into the saved default kernel. (https://github.com/aurora-silicon/linux/pull/6775)
- ⚠️ **j700** Bootloader keyboard: internal (U-Boot and GRUB): Exact-head u-boot#119 8607a47c4384 Stage 2 trial 4cc5ca4f reached bootstage 2: mtpkbd ready in DART v2.3 bypass, Linux rtkit-helper adopted session & dockchannel-hid keyboard ready (0 faults), restored 538e7073; physical GRUB arrow-key check still pending. (https://github.com/aurora-silicon/u-boot/pull/119)
- ⚠️ **j700** Desktop frame pacing and hardware cursor (GNOME and KDE Wayland): Stub 27.2, internal 60 Hz GNOME: animation 59.70-59.84 Hz, pointer 59.84 Hz (1000 moves, 1 >1.5p), overview 59.96-59.99 Hz, app_open 59.99 Hz, glmark2-wayland 10397 FPS (0.096 ms, Apple A18 Pro G17P B1 Borealis); 0 DRM cursor planes (dcp@412e00000 iomfb-surfaces=[0], camera-indicator=[1]). Window drag, native KDE, and HW cursor pending. (https://github.com/aurora-silicon/linux/pull/5668)

