# K114s (MacBook Pro 14" M5 Pro, T6050) — `07adaadd88ab` / `aura 1.0.0b23` Zero-Reboot Board Refresh

- **Date:** 2026-12-18 (AEDT)
- **Board:** `apple,k114s` (`apple,t6050`, fw `27.2` stub)
- **Kernel:** `7.3.0+` (`07adaadd88ab`, raw `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`)
- **Aura:** Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `1.0.0b23` (boot `dd6ed740-a774-4892-b5e7-43e1a3bd1e58`)
- **Mesa:** `mesa-aurora-{vulkan,dri,libOpenCL}-26.3.0-46.fc44.aurora` (`Mesa 26.3.0-devel git-e186063e44`)
- **Health:** SELinux `Enforcing`, `systemctl --failed` = `0`, `boot_success=1`, `next_entry` empty, zero kernel faults/oops/warnings (`faults=NONE`) before and after both passes.

## Media & Subsystem Refresh (`media-134348.log`)

- **CPU / cpufreq / cpuidle / PMU / MTE (`cpu-info`, `cpufreq`, `cpuidle`, `perf-pmu`, `mte`):**
  - 18 CPUs online (`0-17`).
  - `cpufreq` (`schedutil`): `policy0` `0.30-4.38 GHz`, `policy6` `0.30-4.38 GHz`, `policy12` `0.30-4.608 GHz`.
  - `cpuidle`: `state0`, `state1`.
  - `perf-pmu`: `/sys/bus/event_source/devices/apple_t6050_pmu` registered.
  - `mte`: `prctl(PR_GET_TAGGED_ADDR_CTRL)=0x0` (supported, rc=0).
- **ANE (`ane`):** `/dev/accel/accel0` (`508000000.neural-processor`, H17) opens cleanly (`ane_open_ok=1`).
- **Camera (`camera`):** `apple-isp` (`/dev/video0`) 10-frame V4L2 MMAP capture PASS (`camera_10f=OK`).
- **Video Encode (`video-enc`):** `apple-ave` GStreamer `v4l2h264enc` (`206996 B`, FFmpeg decode `rc=0`) and `v4l2h265enc` (`208068 B`, FFmpeg decode `rc=0`) 15-frame 640x360 NV12 PASS.
- **Video Decode (`video`, `av1`):** `avd` GStreamer `v4l2slh264dec`, `v4l2slh265dec`, and `v4l2slav1dec` 15-frame 640x480 HW decode all PASS.
- **Scaler (`scaler`):** `apple-scaler` GStreamer `v4l2convert` 15-frame 1280x720 -> 640x360 NV12 PASS.
- **JPEG (`apple-jpeg`, note: `jpeg` cell retained at newer `79bf2c2b`):** `apple-jpeg` (`/dev/video10`) 640x480 NV12 -> JPEG HW encode `19927 B`, PSNR `39.50 dB` (`apple-jpeg-dec` absent on `07adaadd`, added later in `#6225`).
- **ProRes (`prores`):**
  - `apple-prores-decode` (`/dev/video12`) 640x480 `PRES` -> `NV16` HW decode `614400 B`, PSNR `64.63 dB`.
  - `ffmpeg prores_v4l2m2m` HQ (`-profile:v 3`, 1920x1080, 30 frames) `11530697 B`, FFmpeg decode `rc=0`.
  - GStreamer `v4l2proresenc` (1920x1080, 30 frames) `2955982 B`, FFmpeg decode `rc=0`.
- **Storage / NVRAM / AES / Peripherals (`nvme`, `nvram`, `crypto-aes`, `usb`, `sdcard`, `sensors-aop`, `kbd-backlight`, `bluetooth`):**
  - `nvme`: 64 MiB `fsync` write/read SHA-256 bit-exact (`d2c58c1e...`).
  - `nvram`: read-only `aurora-nvram read` returned `43` variables.
  - `crypto-aes`: `aes-apple-sio` and `aes-ce` present and active in `/proc/crypto`.
  - `usb`: `15` USB devices enumerated (`lsusb`).
  - `sdcard`: `/dev/mmcblk0` present and 4 KiB read OK.
  - `sensors-aop`: `aop-sensors-als`, `aop-sensors-als-temp`, `aop-sensors-devmotion6`, `aop-sensors-accel`, `aop-sensors-gyro`.
  - `kbd-backlight`: `/sys/class/leds/apple::kbd_backlight/max_brightness=255`.
  - `bluetooth`: `hci0` present, `Powered: yes`.

## Geekbench 6.7.1 Refresh (`bench-134411.log`)

- **CPU (`bench-cpu`):** https://browser.geekbench.com/v6/cpu/19611001
- **GPU Vulkan (`bench-gpu`, `Apple M5 Pro (G17S B1)`):** https://browser.geekbench.com/v6/compute/7020009
- **GPU OpenCL (`rusticl`, `Apple M5 Pro (G17S B1)`, 20 CU, 1620 MHz):** https://browser.geekbench.com/v6/compute/7020010

Not tainted: our own Linux test measurements, sysfs readbacks, and public Geekbench 6 results.
