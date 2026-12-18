# Mac mini M2 (J473) 07adaadd88ab ANE, JPEG, ProRes, and Geekbench 6 refresh

On 18 December 2026 (13:10 to 13:25 AEDT), five hardware-validation rows (`ane`, `jpeg`, `prores`, `bench-cpu`, `bench-gpu`) were re-tested on the J473 Fedora 45 installation running saved kernel `7.3.0+` (`07adaadd88abfb8a267ce1dbe38487df10395319`). No reboots, package changes, or display modesets occurred during these runs.

## Environment

| Item | Value |
| --- | --- |
| Machine | Apple Mac mini (M2), `apple,j473` (T8112) |
| Stub firmware | 27.2 (OS + system) |
| Linux kernel | `7.3.0+` (`07adaadd88ab`, GNU build ID `cb48f6397a13492fe7386d176d5cfe302bda5805`) |
| Booted Stage 2 | `1.0.0b23` (`boot_id=8a6129e6-2a0d-43a1-8d65-ea8dd358888f`, saved ESP `m1n1/boot.bin` restored to `dev-8785b07e4bf4`) |
| Mesa / OpenCL | Mesa `26.3.0-devel` (`git-e186063e44`), `rusticl` + Vulkan Apple M2 (G14G B0) |
| SELinux / systemd | `Enforcing`, `0` failed units |

## Results

### ANE (`H14`, `/dev/accel/accel0`)

All four compiled `.hwx` workloads passed with `max 0 ulp` bit-exact output and zero kernel faults:

| Workload | Runs | Exact elements | Host latency (p50 / p90 / p99 / mean) |
| --- | --- | --- | --- |
| `add` | 50 | `512/512`, `0 ulp` | `105.5 / 160.6 / 192.4 / 111.5 us` |
| `mul` | 50 | `477/512`, `0 ulp` | `104.4 / 161.3 / 185.2 / 111.5 us` |
| `relu` | 50 | `512/512`, `0 ulp` | `102.1 / 133.9 / 177.9 / 104.5 us` |
| `mobilenet` | 16 | `50176/50176`, `0 ulp` | `391.5 / 412.0 / 531.8 / 393.7 us` |

### JPEG (`apple-jpeg` / `apple-jpeg-dec`)

- Hardware encode (`/dev/video10`, `640x480` NV12 -> `JPEG`): `19,927` bytes, PSNR `39.50 dB` (`average:39.503621`).
- Hardware decode (`/dev/video11`, `640x480` `JPEG` -> NV12): `460,800` bytes, PSNR `72.53 dB` (`average:72.528374`).

### ProRes (`apple-prores-decode` / `apple-prores`)

- Hardware decode (`/dev/video13`, `640x480`): `614,400` bytes, PSNR `64.63 dB` (`average:64.627869`).
- Hardware encode via `ffmpeg` (`prores_v4l2m2m`, `nv16`, HQ 1080p, 30 frames): `11,530,696` bytes, `ffprobe` `prores,1920,1080,30`, software decode `rc=0`.
- Hardware encode via GStreamer (`v4l2proresenc`, 1080p, 30 frames): `2,955,982` bytes, `ffprobe` `prores,1920,1080,30`, software decode `rc=0`.

### Geekbench 6.7.1 (Linux/AArch64 Preview)

- CPU (32/32 workloads, Single-Core + Multi-Core): https://browser.geekbench.com/v6/cpu/19610938
- GPU Vulkan (8/8 workloads, Apple M2 G14G B0): https://browser.geekbench.com/v6/compute/7020001
- GPU OpenCL (8/8 workloads, `rusticl` 26.3.0-devel `git-e186063e44`, 10 CUs): https://browser.geekbench.com/v6/compute/7020005

### Fault check

- Kernel log check after both runs: `faults=NONE` (zero `Oops`, `BUG`, `Call trace`, `RTKit` crash, `DART` fault, or `GPU` fail-stop entries).
