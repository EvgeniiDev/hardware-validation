# J316s display and camera availability on 18 December 2026

At 05:37 AEDT on the saved Fedora install, the M1 Pro 16-inch reported system and OS firmware 27.2, Linux 7.3.0+ [07adaadd88ab](https://github.com/aurora-silicon/linux/commit/07adaadd88abfb8a267ce1dbe38487df10395319) and Aura dev-8785b07e4bf4. The [saved image hash](20261216-saved-07adaadd-mesa-gl-vk.md) matched before and after the check. The boot ID stayed the same, boot_success was 1, next_entry was empty and there were zero failed units.

I read status, enabled and the line count of modes in each DRM connector directory, checked the ISP device node and read the two capture_privacy_indicator attributes. Selected output follows.

```
0096324e9263dd7139ce94bb1b7d4c39ba3614461c48155d320ef80e00ed3886  /boot/efi/m1n1/boot.bin
8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37  /boot/vmlinuz-7.3.0+
card1-DP-1 disconnected disabled modes=0
card1-DP-2 disconnected disabled modes=0
card1-DP-3 disconnected disabled modes=0
card1-DP-4 disconnected disabled modes=0
card1-DP-5 disconnected disabled modes=0
card1-DP-6 disconnected disabled modes=0
card1-eDP-1 disconnected disabled modes=0
card1-HDMI-A-1 disconnected disabled modes=0
video0 name=apple-isp
/sys/class/video4linux/video0/capture_privacy_indicator=none
/sys/class/drm/card1-eDP-1/capture_privacy_indicator=kernel
```

All four checks remain untested.

* Native HDMI needs hot-plug and mode setting on the physical HDMI port. The [previous inventory](20261205-board-sync.log) also lacked a sink.
* Maximum external display count needs two simultaneous active displays. The [single DP result](20261213-hdcp-msi-8b06c2ba.md) covers only one.
* The GNOME capture overlay still needs visible internal scanout for camera and microphone activity. This unit has a damaged panel. See the [prior package check](https://github.com/aurora-silicon/fedora-aurora/pull/680#issuecomment-7487034327).
* The ISP registered /dev/video0 as a character device. The [earlier stream test](20261216-edge-07adaadd-8785b07e.md) did not include a witness for the physical LED. The [board device tree](https://github.com/aurora-silicon/linux/blob/07adaadd88abfb8a267ce1dbe38487df10395319/arch/arm64/boot/dts/apple/t6000-j316s.dts#L106) declares a camera light. Neither sysfs value establishes whether that light turns on during capture and off afterwards. This inventory opened no camera or microphone.
