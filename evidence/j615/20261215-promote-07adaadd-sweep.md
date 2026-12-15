# J615 (MacBook Air 15" M3, T8122) — Promoted `07adaadd88ab` Zero-Reboot Re-Verification Sweep

- **Date:** 2026-12-15 (AEDT)
- **Host:** `j615` (`apple,j615`, `apple,t8122`, `G15G C0`, fw `27.2` stub)
- **Kernel:** `7.3.0+` (`07adaadd88ab`, `#1 SMP PREEMPT_DYNAMIC Tue, 15 Dec 2026 10:03:53 +1100`, promoted saved default, unmodified default cmdline)
- **Aura:** Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-8785b07e4bf4` (`sha256: 35147ed8e0be8355...`)
- **Boot ID:** `520357e1-aebd-4978-8b43-a4d76b76ca0f`
- **Health:** SELinux `Enforcing`, `systemctl --failed` = `0`, `0` kernel oops/BUGs, `boot_success=1`, `next_entry` empty, `/boot` `493M` free (`46%`), `/boot/efi` `249M` free (`51%`), AC online `100%` (`13.109 V`).
- **Notes:** Zero-reboot silent sweep (zero built-in speaker playback, zero Stage 2/ESP writes, default cmdline, no package or module changes).

## Verified Cells (28/28 PASS)

1. **`stub-272`:** `os-fw-version=27.2`, `system-fw-version=27.2`, Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-8785b07e4bf4`.
2. **`display` & `notch`:** `eDP-1` connected (`2880x1864`, `4800x3108`), DT `apple,notch-height=64px` (`0x40`), `chosen/asahi,show-notch` present, `apple-dcp` detected 64px notch (shown), `0` DCP errors.
3. **`gpu-rt-mesh`:** Borealis (`Mesa 26.3.0-devel git-e186063e44`, Vulkan `1.4.363`, `Apple M3 (G15G C0)`) exposes `VK_EXT_mesh_shader`, `VK_KHR_acceleration_structure`, `VK_KHR_cooperative_matrix`, `VK_KHR_ray_query`, `VK_KHR_ray_tracing_pipeline`.
4. **`camera`:** `/dev/video0` (`apple-isp`, FaceTime HD Camera) `1920x1080` NV12 10-frame V4L2 capture PASS (discarded locally), `CAM_KERR=0`.
5. **`input`:** `Apple MTP keyboard`, `Apple MTP multi-touch`, `Apple MTP multi-touch Force Click`, `hid-apple-mtp-haptic` bound (`0019:05AC:0358.0004`).
6. **`touchid-internal` & `sep`:** `/dev/sep-{bio,bio-rearm,key,pnon}` live; `fprintd` enumerates `/net/reactivated/Fprint/Device/0` with 2 enrolled fingers.
7. **`touchid-lid-disable` & `mic-lid-disconnect`:** Emulated `SW_LID` under `systemd-inhibit`: `fprintd` hides `Device/0` (`ao 0`) on close and restores `Device/1` (`ao 1`) on open; PipeWire `1.6.11` + `speakerguardd-v2` (active, `0` trips) switches default source `sgv2.mic.j615 -> sgv2.voicing.j615.monitor -> sgv2.mic.j615`.
8. **`smc`, `battery`, `magsafe`, `usb-pd`, `usb`:** `macsmc_hwmon`, `macsmc_soc_die`, `macsmc_battery` (`Full 100% 13.109 V`), `macsmc_ac` (`online=1`), `apple_pmp`, `tps6598x` USB-PD contracts active on `port0 (1-0c)` `[source]`, `port1 (1-0a)` `[source]`, `port2 (1-08)` MagSafe `[sink]`.
9. **`power-profiles`, `cpufreq`, `cpuidle`, `cpu-info`, `perf-pmu`:** `apple-cpufreq` (`4056 MHz` max), `apple_idle` (`2` states), `lscpu` `8` CPUs (`Apple M3 T8122 CPU @ 4.0GHz`); `powerprofilesctl` switches `power-saver` (`2172 MHz`) <-> `balanced` (`4056 MHz`) and restores `balanced`; `apple_t8122_pmu` live `perf_event_open` counters PASS (`cycles=77109716`, `instructions=289562456`).
10. **`nvram`:** `21` EFI variables live under `/sys/firmware/efi/efivars`, NVRAM writable.
11. **`nvme`:** 16 MiB `O_DIRECT` SHA-256 bit-exact (`12960e3a810269a5`, `629.3 MiB/s` write, `1320.3 MiB/s` read); `btrfs device stats /` `0` errors pre- and post-deep sleep.
12. **`ane`:** `/dev/accel/accel0`, `[drm] Initialized ane 3.4.0 for 310000000.ane on minor 0`.
13. **`crypto-aes`:** `apple-sio` `ctr`/`cbc`/`ecb` selftest=passed; 2 MiB dm-crypt CTR (`9a090bdae855f880`) and CBC (`abb878fe997c271b`) bit-exact vs `aes-ce`; 8-thread 400-op stress `0` mismatches (`38,016` HW reqs / `19,464,192 B`).
14. **`nfc`, `sensors-aop`, `kbd-backlight`:** `apple-stockholm` `4-09` bound; all 6 `aop-sensors-*` IIO devices (`als`, `als-temp`, `devmotion6`, `las`, `accel`, `gyro`) present; `/sys/class/leds/kbd_backlight` (`0/255`).
15. **`prores`:** `prores_v4l2m2m` HQ 720p30 NV16 HW encode + `ffmpeg` / `gst v4l2proresdec` HW decode PASS (`6641201 B`, `enc_rc=0`, `ff_dec_rc=0`, `gst_v4l2proresdec_rc=0`).
16. **`s2idle`, `deep-sleep`, `bluetooth`, `wake-on-lan`:**
    - `s2idle` (`freeze 8s` on `rtc1`): suspend/resume clean, SSH back in `12 s`.
    - `deep-sleep` (`rtc-control` + 2 WoWLAN magic-packet cycles): committed deep sleep (`boot object resumes 1->2->3`, 6 coprocessors stopped, `NUB.SPMI0.SW3` on RTC control, `SMC.OutboxNotEmpty` + `MBSW wifibt` on WoWLAN magic-packet wake, `brcmfmac` firmware kept hot resume, SSH back `14–16 s`); `hci_bcm4377` hardware reset recovery + BD_ADDR restore PASS on every wake.

Lab traces: `traces/boot/20261215-j615-promote-07adaadd-sweep/sweep.log`.

17. **`mics`:** `pw-record --format=s16 --channels=1 --rate=48000 --target=sgv2.mic.j615` PASS (`93,174` frames, `48 kHz` mono, `rms=-5.4 dBFS`, `peak=1.0000`, `boot_id=d6fcc55d`, `Enforcing`, `0` failed, `0` oops, zero speaker playback).

## Media Codec Re-Verification Supplement (`boot_id=d26f43eb`, zero reboot)

18. **`video` & `av1`:** **19/19 AVD clips (`2,407/2,407` frames) bit-exact MD5 match** vs FFmpeg software reference (`v4l2slav1dec`, `v4l2slh264dec`, `v4l2slh265dec`, `v4l2slvp9dec` — AV1 8/10-bit 1080p/tiles/4K/8K, H.264 1080p/4K, HEVC 8/10-bit 1080p/4K HDR10/8K, VP9 P0/P2/4K), `0` faults.
19. **`jpeg`:** Dual `apple-jpeg` engines (`299000000.jpeg` `video10`/`video11` + `299008000.jpeg` `video12`/`video13`) 4x 1080p NV12 & NV16 HW encode + decode PASS — bit-identical SHA-256 across both engines (`a4686de3`, `4ad53da9`, `5c5e8111`, `6d83992f` NV12; `0fc330b2`, `49c72a11`, `330b95d9`, `9efa5d40` NV16).
20. **`video-enc`:** `apple-ave` V4L2 H.264 (`DONE h264-ave`) + H.265 (`DONE h265-ave`) + MCTF (`video16` + `video19` 30f default `62.2 fps`, repeat `61.1 fps` bit-identical SHA-256 `560b4fb8ffaf893d`, L31 `66.6 fps`, `0` blank outputs).
21. **`scaler`:** `apple-scaler` (`31d000000.scaler` `/dev/video19`, `DONE video19-scale`) PASS.

## USB4 Thunderbolt P2P Re-Verification (`boot_id=d26f43eb`, zero reboot)

22. **`tb-p2p`:** Direct USB4 host-to-host networking between promoted `j615` (`07adaadd88ab`, `dev-8785b07e4bf4`) and promoted `j316s` (`07adaadd88ab`, `dev-8785b07e4bf4`, `boot_id=c8d32d4b`): `boltctl domains` `iommu+user`, xdomain `0-1` `10.0 Gb/s x 2` (`thunderbolt0`, `20000Mb/s Full`), IPv4 + IPv6 link-local ping `5/5` `0%` loss both directions (`0.230–0.691 ms`), `iperf3` 10s TCP: `j316s -> j615` **16.3 Gbps** (1-stream) / **13.7 Gbps** (4-stream), `j615 -> j316s` **17.7 Gbps** (1-stream) / **12.2 Gbps** (4-stream), `0` new kernel warnings/errors during test (`traces/usb/20261215-j615-j316s-tb-p2p-07adaadd/tb-p2p.log`).

## 23. Geekbench 6.7.1 Benchmarks (`bench-cpu`, `bench-gpu`)

- Zero-reboot run on promoted `07adaadd88ab` (`7.3.0+`, `boot_id=d26f43eb-26b8-4360-a3b0-a225272e49e2`), Stage 2 `dev-8785b07e4bf4`, `mesa-aurora-vulkan-drivers-26.3.0-46.fc45.aurora.aarch64`, AC plugged (`100%`), SELinux `Enforcing`, `0` failed units, `0` oops.
- **CPU (`bench-cpu`):** `GB6_CPU_RC=0` -> https://browser.geekbench.com/v6/cpu/19600695
- **GPU Vulkan Compute (`bench-gpu`):** `GB6_VK_RC=0` (`Apple M3 (G15G C0)`, Borealis Vulkan ICD) -> https://browser.geekbench.com/v6/compute/7017247
- **GPU OpenCL Compute (`bench-gpu`, Rusticl):** `GB6_OCL_RC=0` (`Apple M3 (G15G C0)`, `mesa-aurora-libOpenCL 26.3.0-46`, `26.3.0-devel git-e186063e44`, `RUSTICL_ENABLE=asahi`) -> https://browser.geekbench.com/v6/compute/7017357
- Traces: `traces/perf/20261215-j615-07adaadd-geekbench6/{gb6.log,gb6-opencl.log}` (claim URLs stripped).

## 24. 27.2 Stable 3-Resume Camera Gate (`camera`, `reboot`)

- Zero-reboot 3-resume camera gate on promoted `07adaadd88ab` (`7.3.0+`, `vmlinuz` SHA-256 `8797f7419806`, `boot_id=d26f43eb-26b8-4360-a3b0-a225272e49e2`, Stage 2 `dev-8785b07e4bf4`, OS/system fw `27.2`, `SELinux=Enforcing`, `failed_units=0`):
  - `s2idle #1` (`rtcwake -d rtc1 -m freeze -s 10`): `CAMERA-GATE PASS dev=/dev/video0 frames=20`, `v4l2-ctl rc=0`, `boot_grub_flags_panel_unchanged=1`.
  - `s2idle #2` (`rtcwake -d rtc1 -m freeze -s 10`): `CAMERA-GATE PASS dev=/dev/video0 frames=20`, `v4l2-ctl rc=0`, `boot_grub_flags_panel_unchanged=1`.
  - `deep #1` (`rtcwake -d rtc1 -m mem -s 15`): `CAMERA-GATE PASS dev=/dev/video0 frames=20`, `v4l2-ctl rc=0`, `boot_grub_flags_panel_unchanged=1`.
  - `suspend_stats` `success: 0 -> 3, fail: 0`; `camera_gate.py j615` EXIT 0 PASS; `0` ENODEV/errors.
  - Traces: `traces/camera/20261215-j615-camera-3resume-07adaadd/{wake1,wake2,wake3,journal}.log`.
- `reboot`: clean saved-default boot verified on promoted `07adaadd88ab` + `dev-8785b07e4bf4` (`boot_id=d26f43eb-26b8-4360-a3b0-a225272e49e2`, `boot_success=1`, `next_entry` empty, `Enforcing`, `0` failed units).

## 25. Speakers / SGv2 Protection Supervisor (`speakers`)

- Zero-reboot silent SGv2 verification on promoted `07adaadd88ab` (`7.3.0+`, `boot_id=d26f43eb-26b8-4360-a3b0-a225272e49e2`, Stage 2 `dev-8785b07e4bf4`):
  - `speakerguardd-v2-1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64` (`active (running)`, `Status: "supervising"`), `pipewire-1.6.11-1.fc45.aurora5.aarch64`, `wireplumber-0.5.19-1.fc45.aarch64`.
  - `self-check: j615 wiring a46e56034fa096f0 (derived), kernel 7.3.0+, params d19a61d28685`; `V/I sense initialized: 12 switches enabled and read back`; `crossover declared to the kernel: true`; `protection ready: every check holds; the protect stage idles until a stream starts`.
  - Default PipeWire sink `* 50. sgv2.voicing.j615 [Audio/Sink]`; `SGV2_AVC=0`; survived 3 resumes (`s2idle -> s2idle -> deep`) cleanly.
  - Trace: `traces/boot/20261215-j615-promote-07adaadd-sweep/sgv2-rusticl-diag.log`.
