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
| GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader) | [⚠️](https://github.com/aurora-silicon/linux/issues/5996) |
| Speakers (speakerguardd v2) | [⚠️](https://github.com/aurora-silicon/speakerguardd/issues/416) |
| Headphone jack | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-headphones-h3-735485e6.md) |
| Microphones (HQ default, LP hidden) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Mic hardware disconnect on lid close (capture recovers on open) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Camera | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| On-screen camera and microphone privacy indicator (GNOME) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-gnome.md) |
| Wi-Fi | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/368139cde75b205efaf04987fbf2589f65ec1122/evidence/j700/20261217-272-saved.md) |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-radio-wowlan-6ghz.md) |
| Bluetooth | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Keyboard, trackpad, Force Touch | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/368139cde75b205efaf04987fbf2589f65ec1122/evidence/j700/20261217-272-saved.md) |
| Touch ID, built-in sensor (enrol + unlock + sudo) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ |
| Touch ID disabled while the lid is closed (clamshell; re-enabled on open) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Secure Enclave: mailbox, secure storage, TRNG | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-272-secure-boot-enforce.md) |
| Device Security reporting in GNOME Settings (individual fwupd checks) | [⚠️](https://github.com/aurora-silicon/fedora-aurora/issues/724) |
| Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote) | [❌](https://github.com/aurora-silicon/aurora-platform/issues/57) |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| SMC battery + charging (incl. charge limit) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Power profiles (low power / balanced / performance, macOS-like budgets) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU frequency scaling (all clusters reach max, idle down) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU idle states (deep idle, residency) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU performance counters (perf on every core type) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Arm SME matrix unit (M4 / A18 Pro and later) | [⚠️](https://github.com/aurora-silicon/linux/issues/5960) |
| Sleep (s2idle) + wake | [✅⏳](evidence/j700/20261216-stable-9259190d.md) |
| Deep sleep (SoC off) + wake | [✅⏳](evidence/j700/20261216-stable-9259190d.md) |
| Reboot, power off, watchdog | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Neural Engine | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| AV1 hardware decode (M3 / A18 Pro and later) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| JPEG encode + decode (hardware) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| ProRes encode + decode (hardware) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| Hardware scaler / colour converter (M2M) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/2bf936c2909a9e9dbcee7ae794a2f083d08112a7/evidence/j700/20261215-media-parity.log) |
| USB-C data, USB4/Thunderbolt | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-wowlan.md) |
| AOP sensors (ambient light / TrueTone, lid angle, accel/gyro) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/rtb1-90175092.txt) |
| Camera privacy indicator LED | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/f196744218948b3d9e724182752c18cd8ef9e890/evidence/fleet/20261213-linux-5295-panel-checks.md#j700-combined-kernel) |
| Hardware AES crypto engine (apple-aes) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| NFC (Stockholm, Apple Pay controller on SPMI) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261216-edge-07adaadd-8785b07e.md) |
| Geekbench 6 CPU (single / multi) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-bench.md) |
| Geekbench 6 GPU (Vulkan + OpenCL) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-bench.md) |
| Bootloader keyboard: internal (U-Boot and GRUB) | [⚠️](https://github.com/aurora-silicon/u-boot/pull/119) |
| Bootloader keyboard: USB (U-Boot and GRUB, direct and via dock) | ⬜ |

0 of 56 applicable cells working on target pin (48 stale working, 0 not applicable).

## Not working / partial

- ⚠️ **j700** GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader): 27.2 stub and system. Installed Fedora 45 Mesa e186063e44 passes mesh 2/2 but lacks hardware RT. Same kernel with process-only 64e8a270a705 passes mesh 2/2, flow 6/6, pipeline updates 28/28 and CPU scene checks. Previous 26.6.2 Mesa 27 pass linked in evidence. (https://github.com/aurora-silicon/linux/issues/5996)
- ⚠️ **j700** Speakers (speakerguardd v2): 27.2, SGV2 0.75. The supervisor reported a stale heartbeat at 29 ms after demand fell and the speaker PCM closed following the third pair. Sweep -36.04/-36.30 dBFS, recorded THD 0.067/0.200%, 0 full-scale samples. Opening at 10–30 ms was 39.4 dB below warm relative to the body after idle (median, n=7, speakerguardd #417). (https://github.com/aurora-silicon/speakerguardd/issues/416)
- ⚠️ **j700** Device Security reporting in GNOME Settings (individual fwupd checks): Stock Fedora 44 fwupd-2.1.9-1.fc44.aarch64 reports 'Host Security ID (HSI) is not supported'. fedora-aurora#805 (2a9e0e186c6c) merged the Apple Silicon HSI plugin/Settings refresh; signed Aurora fwupd package delivery and installed verification on Fedora 44/45 feed pending. (https://github.com/aurora-silicon/fedora-aurora/issues/724)
- ❌ **j700** Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote): Platform 231d2c88 passed 14 synthetic tests including the proposed v1 device challenge. Distributions 1a9c590e with Platform 37e0b92b accepted 4 fixtures and refused 48 changes across 8 ASIG records. No saved TPM or firmware log. Hardware admission remains closed. DMA audit 44dd5c05 passed default only. Re-confirmed on 8537edfad77b (/dev/sep-key present, /dev/tpm0 and binary_bios_measurements absent; evidence/j700/20261216-gaps-rt-mesh-security.log). (https://github.com/aurora-silicon/aurora-platform/issues/57)
- ⚠️ **j700** Arm SME matrix unit (M4 / A18 Pro and later): Saved default 07adaadd88ab hides SME by default via linux#6008 (32e972a891cf, arm64.nosme stopgap for SME-without-SVE userspace SIGILL; tracked in linux#5960): SYS_ID_AA64SMFR0_EL1 forced to 0, no sme in /proc/cpuinfo, sme_default_vector_length absent, prctl(PR_SME_GET_VL)=-1/EINVAL. Hardware SME/SME2 previously verified on 735485e6 (opt-in via id_aa64pfr1.sme=2). Re-confirmed on 8537edfad77b (no sme in /proc/cpuinfo, /proc/sys/abi/sme* absent; evidence/j700/20261216-gaps-rt-mesh-security.log). (https://github.com/aurora-silicon/linux/issues/5960)
- ⚠️ **j700** Bootloader keyboard: internal (U-Boot and GRUB): Exact-head u-boot#119 8607a47c4384 Stage 2 trial 4cc5ca4f reached bootstage 2: mtpkbd ready in DART v2.3 bypass, Linux rtkit-helper adopted session & dockchannel-hid keyboard ready (0 faults), restored 538e7073; physical GRUB arrow-key check still pending. (https://github.com/aurora-silicon/u-boot/pull/119)

