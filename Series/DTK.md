# DTK series

[Back to the board](../README.md) · [All features](../Features.md)

Target pin (27.2 stable gate — pending kernel pin lock): kernel `TBD` · Aura [`v1.0.0b21.1`](https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1) · firmware `27.2` ([`pin.yml`](../pin.yml))

✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | Developer Transition Kit (A12Z, 2020)<br>`j273a` T8027 |
|---|---|
| Boot to desktop (default cmdline) | ❓ |
| On the 27.2 stub (stub + system firmware upgraded) | ❓ |
| External display (USB-C/TB/HDMI) | ❓ |
| Audio over HDMI / DisplayPort (incl. multichannel) | ❓ |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | ❓ |
| GPU full clocks + GL/Vulkan | ❓ |
| Speakers (speakerguardd v2) | ❓ |
| Headphone jack | ❓ |
| Wi-Fi | ❓ |
| Bluetooth | ❓ |
| Keyboard, trackpad, Force Touch | ❓ |
| Touch ID on an external Magic Keyboard with Touch ID | ❓ |
| Secure Enclave: mailbox, secure storage, TRNG | ❓ |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | ❓ |
| Device Security reporting in GNOME Settings (individual fwupd checks) | ❓ |
| Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote) | ❓ |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | ❓ |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | ❓ |
| Power profiles (low power / balanced / performance, macOS-like budgets) | ❓ |
| CPU frequency scaling (all clusters reach max, idle down) | ❓ |
| CPU idle states (deep idle, residency) | ❓ |
| CPU performance counters (perf on every core type) | ❓ |
| Sleep (s2idle) + wake | ❓ |
| Deep sleep (SoC off) + wake | ❓ |
| Reboot, power off, watchdog | ❓ |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | ❓ |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | ❓ |
| Neural Engine | ❓ |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | ❓ |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | ❓ |
| JPEG encode + decode (hardware) | ❓ |
| Hardware scaler / colour converter (M2M) | ❓ |
| USB-C data, USB4/Thunderbolt | ❓ |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | ❓ |
| Hardware AES crypto engine (apple-aes) | ❓ |
| NFC (Stockholm, Apple Pay controller on SPMI) | ❓ |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | ❓ |
| Geekbench 6 CPU (single / multi) | ❓ |
| Geekbench 6 GPU (Vulkan + OpenCL) | ❓ |
| Bootloader keyboard: USB (U-Boot and GRUB, direct and via dock) | ❓ |
| Desktop frame pacing and hardware cursor (GNOME and KDE Wayland) | ❓ |

0 of 0 applicable cells working on target pin (0 stale working, 0 not applicable).

❓ **Developer Transition Kit (A12Z, 2020)** (`j273a`): how did you even get here?

