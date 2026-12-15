# J713 promoted EDGE 07adaadd88ab + Aura dev-8785b07e4bf4 hardware refresh

Date: 2026-12-15 (saved default boot, default cmdline, zero reboots, built-in speakers silent).

## Provenance

- **Board:** `apple,j713` (`apple,t8132`, MacBook Air 13" M4)
- **Kernel:** `7.3.0+` (`07adaadd88ab`, `/boot/vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`)
- **Aura Stage 2:** `dev-8785b07e4bf4` (`/boot/efi/aura/stage2.bin` SHA-256 `322fcc45b02c8f137a65462e2e390528219a2c5bc5b6776ac78b58ec48ca877f`, `os_fw=27.2`, `sys_fw=27.2`)
- **Boot ID:** `785796b2-f766-4083-9ef7-2e45243a79e2` (ordinary saved return after prior trials; promotion + saved returns `5872d247`, `d7a66ae0`, `785796b2` all clean)
- **Saved boot & health:** `saved_entry=/boot/vmlinuz-7.3.0+`, `next_entry=` empty, `boot_success=1`, `SELinux=Enforcing`, `0` failed units, `AC=1` (`100% Full`, 113 cycles).
- **Packages (`rpm -V` clean on audio/camera/power stack):**
  - `mesa-aurora-vulkan-drivers-26.3.0-46.fc45.aurora.aarch64` (`git-e186063e44`)
  - `mesa-aurora-dri-drivers-26.3.0-46.fc45.aurora.aarch64`
  - `mesa-aurora-libOpenCL-26.3.0-46.fc45.aurora.aarch64`
  - `speakerguardd-v2-1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64`
  - `alsa-ucm-conf-aurora-10-12.fc45.noarch`
  - `aurora-audio-4.1-26.fc45.noarch`
  - `aurora-camera-denoise-0.1.0-16.fc45.aarch64` / `aurora-camera-denoise-framing-0.1.0-16.fc45.aarch64`
  - `aurora-power-budget-0.1.13-12.fc45.noarch` / `tuned-ppd-2.29.0-1.fc45.noarch`

## Verification summary

- **CPU / cpufreq / cpuidle / perf-pmu / SME / power-profiles:**
  - `CPUS_ONLINE=0-9` (10 cores, `Apple M4 T8132 CPU @ 4.4GHz`).
  - `schedutil` governor active (`cpu0` cur `912 MHz`, `cpu9` max `4464 MHz`); `cpuidle` 2 states (`state1 usage=27840`).
  - `apple_t8132_pmu` registered; live `perf stat -e cycles,instructions -- true` on both core types:
    - E-core (`cpu0`): `499,622` cycles / `1,396,431` instructions.
    - P-core (`cpu9`): `631,193` cycles / `1,447,018` instructions.
  - **SME (`partial`, #5960):** `prctl(PR_SME_GET_VL)` returned `-1` on promoted `07adaadd88ab` because `07adaadd88ab` includes `linux#6008` (`32e972a891cf`, hiding SME by default on Apple SoCs with SME-without-SVE as a stopgap for prebuilt-userspace SIGILL).
  - `tuned-ppd` and `aurora-power-budget` active; `apple-clpc` platform profile `balanced` (`low-power balanced performance`).
- **Sensors, SEP, SMC, battery, MagSafe, USB-PD, NFC, Bluetooth, input, kbd-backlight, NVMe, ANE, NVRAM, Wi-Fi:**
  - 6 AOP IIO sensors live: `aop-sensors-als`, `aop-sensors-las`, `aop-sensors-devmotion6`, `aop-sensors-als-temp`, `aop-sensors-accel`, `aop-sensors-gyro`.
  - `apple_sep` loaded, `/dev/hwrng` present, `sbio` cold-restore ready (`device-view identity count Some(1)`, `restore-ready after device-view proof true`), `apple-mesa spi1.0` IRQ 214 configured.
  - `macsmc_hwmon`, `macsmc_input`, `macsmc_power`, `macsmc_reboot` loaded; 6 UPower devices, `macsmc-battery Full 100%` (113 cycles), `macsmc-ac online=1`.
  - Type-C / PD: `port0` (`[sink]`, `usb_power_delivery`, `partner=yes` MagSafe), `port1` (`[sink]`, `default`), `port2` (`[source]`, `usb_power_delivery`, `partner=yes`).
  - `apple_stockholm` NFC loaded; Bluetooth `Powered: yes`; `kbd_backlight` `127/255`.
  - Input devices present: `Apple MTP keyboard`, `Apple MTP multi-touch`, `Apple MTP multi-touch Force Click`, `MacBook Air J713 Jack Headphone Jack`.
  - `nvme0n1` (`APPLE SSD AP0256Z`, 233.8G): `btrfs device stats /` 0/0/0/0/0 errs; 4 MiB `O_DIRECT` write/fsync/read `match=True` (`18.79 ms` write / `3.06 ms` read).
  - `ane_t6021` + `ane_h16_*` loaded; `/dev/accel/accel0` open `OK`.
  - `aurora-nvram` 34 vars; write/read/delete/verify round-trip on `system:aurora-hv-test=edge07adaadd` PASS (`VariableNotFound` after delete).
  - Wi-Fi `wld0` connected (`5785 MHz`, `-62 dBm`), 3/3 gateway pings 0% loss (`2.790/9.328/12.665 ms`); `iw phy phy0` exposes Band 4 (6 GHz).
- **Crypto AES:** `ctr-aes-apple-sio`, `cbc-aes-apple-sio`, `ecb-aes-apple-sio`, `rfc4106-gcm-aes-ce`, `gcm-aes-ce`, `essiv-cbc-aes-sha256-neon` all `selftest: passed`; 32 MiB SHA-256 in `21.9 ms`.
- **Media HW codecs & scaler:**
  - `video-enc`: `apple-ave` (`v4l2h264enc`) 15-frame 640x360 HW encode PASS (`206145 B`).
  - `video`: AVD VAAPI H.264 HW decode PASS (`libva-v4l2request`).
  - `av1`: AVD VAAPI AV1 HW decode via `/dev/video16 [avd]` PASS.
  - `jpeg`: `apple-jpeg` (`v4l2jpegenc`) 5-frame HW encode PASS (`89214 B`).
  - `prores`: `apple-prores` (`v4l2proresdec`) HW decode PASS (`483062 B`).
  - `scaler`: `apple-scaler` (`/dev/video19`) live `v4l2convert` 640x360 -> 320x180 NV12 M2M scale PASS.
- **GPU & RT/Mesh (Borealis):**
  - `vulkaninfo`: `Apple M4 (G16G B0)`, `driverName = Borealis`, exposes `VK_EXT_mesh_shader`, `VK_KHR_acceleration_structure`, `VK_KHR_ray_query`, `VK_KHR_ray_tracing_pipeline`.
- **Silent speakers, lid disconnect, Touch ID lid disable, deep sleep:**
  - Silent speaker check (no playback): `speakerguardd-v2` active, `sgv2.voicing.j713.out` linked 4ch (`AUX0..3`) to `RawSpeakers`, 0 trips, 0 AVCs.
  - Emulated uinput `SW_LID` under `systemd-inhibit`: `fprintd` `Device/0 -> ao 0 -> Device/1`; `sgv2.mic.j713` graph entries `11 -> 0 -> 11`.
  - `deep-sleep`: independently verified 3/3 `deep` + `s2idle -> deep` PASS on promoted `07adaadd88ab` (`boot_id=d7a66ae0`, physical resumes `0 -> 4`, failures `0`, 0 kernel faults; lab trace `traces/power/20261215-j713-stable-07adaadd/README.md`).
- **Post-check:** `DMESG_FAULT_POST=0` (`DELTA=0`), `SELinux=Enforcing`, `FAILED=0`, `NEXT=` empty, `BOOT_SUCCESS=1`.

Lab trace: `traces/ci/20261215-j713-edge-07adaadd-refresh/j713-07adaadd-refresh.log`.
