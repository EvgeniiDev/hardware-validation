# J473 (Mac mini M2, T8112): saved 07adaadd88ab zero-reboot re-verification (2026-12-15)

- **What:** Unattended re-verification of the j473 hardware-validation cells after FLEET-CADENCE promoted the saved default to
  stable candidate `07adaadd88ab` (`7.3.0+`, built `Tue, 15 Dec 2026 10:03:53 +1100`) + Aura Stage 2 `dev-8785b07e4bf4`
  (Stage 1 `1.0.0b20-179-gb8c198bd`, os/system fw 27.2, ESP boot.bin `a0c3b9cc4184`). Boot `76080424-5c67-4127-8ec6-aeb3fccfd39b`.
- **How captured:** SSH to j473 under all four lock aliases (j473, j473-linux, m2mm, m2mini), MAC-J473, 20:17-20:24 AEDT.
  No reboot, no install, default cmdline, no speaker playback (silent HDMI PCM only), display left DPMS Off.
- **Files** (in `20261215-07adaadd-saved-sweep/`, machine identifiers redacted):
  - `00-preflight.log`: identity, saved entry, boot_success, ESP hash, SELinux, failed units, package versions.
  - `01-core-platform.log`: secure-boot node (policy off, unverified = expected without enrolment), fwupd HSI, display/HDMI/HDCP endpoints,
    silent HDMI PCM, headphone jack status, SEP (ready, hwrng, trusted key seal), SMC/hwmon/RTC, USB-PD, NFC, cpufreq/cpuidle/PMU/
    power-profiles, NVRAM write/delete, NVMe fsync rw + SHA match, crypto, Ethernet/USB/TB (20 Gb/s to J616s), Wi-Fi scan, Bluetooth.
  - `02-gpu-ane-media.log`: EGL gbm/surfaceless, gpubench VK render + compute and GL render depths 1-64 (rc 0), 10/10 short VK clients,
    ANE node, V4L2 media device probe (probe only: no decode/encode run in this pass).
  - `03-sleep-wol.log`: s2idle 1/1 (rtc1 freeze 10 s) + deep 2/2 (rtc1 mem 15 s, boot object resumes 0->1->2), post-sleep Ethernet ping,
    HDMI connected, 0 failed units, vulkaninfo, 0 GPU faults/timeouts, post-deep Wi-Fi scan (25 BSS), BT powered.
    brcmfmac "D3hot to D0 inaccessible" + re-probe on the 2nd deep is the known rail-off-at-commit pattern (same tg3 lines on 735485e6).
- **Who uses it:** MAC-J473, hardware-validation board `status/j473.yml`, STABLE-DRIVER (07adaadd saved results), CAMERA-CAL (J473 has no camera).
- **Tainted:** no (our own Linux runs and measurements).
