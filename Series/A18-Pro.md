# A18 Pro series

[Back to the board](../README.md) · [All features](../Features.md)

✅ working · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | MacBook Neo<br>`j700` T8140 |
|---|---|
| Boot to desktop (default cmdline) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-735485e6-saved.md) |
| On the 27.2 stub (stub + system firmware upgraded) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| Internal display + brightness | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| External display (USB-C/TB/HDMI) | [⚠️](https://github.com/aurora-silicon/linux/issues/6019) |
| Audio over HDMI / DisplayPort (incl. multichannel) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-msi-audio.md) |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | [⚠️](https://github.com/aurora-silicon/linux/issues/4990) |
| GPU full clocks + GL/Vulkan | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-graphics.md) |
| GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader) | [⚠️](https://github.com/aurora-silicon/linux/issues/5996) |
| Speakers (speakerguardd v2) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-platform.md) |
| Headphone jack | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-headphones-h3-735485e6.md) |
| Microphones (HQ default, LP hidden) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| Mic hardware disconnect on lid close (capture recovers on open) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Camera | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| On-screen camera and microphone privacy indicator (GNOME) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-gnome.md) |
| Wi-Fi | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-resume.md) |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-radio-wowlan-6ghz.md) |
| Bluetooth | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-resume.md) |
| Keyboard, trackpad, Force Touch | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Touch ID, built-in sensor (enrol + unlock + sudo) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-touchid.md) |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ |
| Touch ID disabled while the lid is closed (clamshell; re-enabled on open) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261213-edge-453da1d9-input-lid.md) |
| Secure Enclave: mailbox, secure storage, TRNG | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | [⚠️](https://github.com/aurora-silicon/aurora-platform/issues/57) |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| SMC battery + charging (incl. charge limit) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-platform.md) |
| Power profiles (low power / balanced / performance, macOS-like budgets) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| CPU frequency scaling (all clusters reach max, idle down) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| CPU idle states (deep idle, residency) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-resume.md) |
| CPU performance counters (perf on every core type) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| Arm SME matrix unit (M4 / A18 Pro and later) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| Sleep (s2idle) + wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-resume.md) |
| Deep sleep (SoC off) + wake | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-resume.md) |
| Reboot, power off, watchdog | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-platform.md) |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-platform.md) |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-resume.md) |
| Neural Engine | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| AV1 hardware decode (M3 / A18 Pro and later) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| JPEG encode + decode (hardware) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| ProRes encode + decode (hardware) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| Hardware scaler / colour converter (M2M) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-media.md) |
| USB-C data, USB4/Thunderbolt | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-platform.md) |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-wowlan.md) |
| AOP sensors (ambient light / TrueTone, lid angle, accel/gyro) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-platform.md) |
| Camera privacy indicator LED | [✅](https://github.com/aurora-silicon/hardware-validation/blob/f196744218948b3d9e724182752c18cd8ef9e890/evidence/fleet/20261213-linux-5295-panel-checks.md#j700-combined-kernel) |
| Hardware AES crypto engine (apple-aes) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| NFC (Stockholm, Apple Pay controller on SPMI) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-compute.md) |
| Geekbench 6 CPU (single / multi) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-bench.md) |
| Geekbench 6 GPU (Vulkan + OpenCL) | [✅](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-bench.md) |
| Boot ESP contains an exact copy of this Mac’s Hardware FactoryData cache | ⬜ |

47 of 53 applicable cells working (0 not applicable).

## Not working / partial

- ⚠️ **j700** External display (USB-C/TB/HDMI): 27.2. Acer SDR washed out at 1080p180. Dock unplug removed the Acer and Ethernet cleanly. Wi-Fi stayed connected. MSI hot-plug reached 1440p144 with HDR and VRR. (https://github.com/aurora-silicon/linux/issues/6019)
- ⚠️ **j700** HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it): 27.2 Acer DP-1 active. Content Protection Undesired, HDCP Content Type 0. No authentication requested. Type 1 and HDCP 2.2 operation remain unverified. (https://github.com/aurora-silicon/linux/issues/4990)
- ⚠️ **j700** GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader): 27.2 dEQP API smoke passed 8/8 and mesh passed 2/2. rayQuery absent on installed Mesa e186063e44. The ray test could not run. https://github.com/aurora-silicon/linux/issues/5996 (https://github.com/aurora-silicon/linux/issues/5996)
- ⚠️ **j700** Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused): 27.2 advisory only. Five measurements, development Stage 1 with enforcement off and UEFI Secure Boot off. No rejection test. (https://github.com/aurora-silicon/aurora-platform/issues/57)

