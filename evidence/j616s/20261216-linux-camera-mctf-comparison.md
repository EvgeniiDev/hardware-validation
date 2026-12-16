# J616s (M4 Pro, T6040) Linux Camera Raw + Offline `camera-denoise` CPU vs macOS 27.0 MCTF Comparison (Metadata Only)

- **Date:** 2026-12-16 (Linux capture 18:20 AEDT on `boot_id=ef08759b`, witnessed `HANDSON-DRIVER` `HD-J616-1821`; offline `camera-denoise` CPU pass & analysis 18:24–18:32 AEDT)
- **Machine:** `J616s` (MacBook Pro 16" M4 Pro, `T6040`)
- **Linux raw source (`denoiseOFF`):** Direct `/dev/video0` (`apple-isp`) captures (`1920x1080` `nv12` `30/1`, `300/300` packets, `933,120,000` B raw NV12 each; verified by `HD-J616-1821`).
- **Offline `denoiseON` (separate offline result):** Exact same 4 raw Linux NV12 clips processed offline on the buildbox through `aurora-camera-denoise-bench -b cpu -t 8 -s 1.0` (`aurora-silicon/camera-denoise` `main` `dc8dfa5`). On-device hardware `ave` MCTF / `ane` backends were not run here and are tracked separately.
- **macOS comparator:** Native macOS `27.0` (`26A428`) reference (`evidence/j616s/20261216-macos-270-camera-mctf-ref.md`, commit `f30e10a70e79`).
- **Privacy / taint:** Metadata and numeric summaries only. Raw `.nut`/`.nv12` captures are retained privately in local store `traces/camera/20261216-j616s-linux-ref/private/` and are never uploaded. Not tainted.

## Static-Scene Comparison (`1920x1080` NV12, 300 frames; `cdn-metrics` frames 10..299)

| Scene | Pipeline | Temporal Std `Y / Cb / Cr` (LSB) | Static-50% Pair Noise `RMS(dY)/√2` (LSB) | Full Pair Noise (LSB) | Lag-1 / Lag-2 Autocorr (`r1 / r2`) | PSNR `Y / C` (dB) | SSIM `Y` | Spatial Laplacian RMS |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Normal-light static (`01b`, lights ON) | Linux raw ISP (`OFF`) | `5.048 / 1.189 / 1.346` | `4.307` | `5.431` | `0.5569 / 0.3298` | `30.87 / 44.89` | `0.8395` | `12.929` |
| Normal-light static (`01b`, lights ON) | Linux `denoise ON` (offline CPU) | `3.435 / 0.524 / 0.617` | `2.781` | `4.263` | `0.7343 / 0.5098` | `32.13 / 49.67` | `0.9286` | `7.607` |
| Normal-light static (`01b`, lights ON) | macOS 27.0 | `3.885 / 0.561 / 0.703` | `0.406` | `0.738` | `0.7919 / 0.6210` | `32.52 / 50.21` | `0.9133` | `5.690` |
| Low-light static (`01`, lights OFF + blanket) | Linux raw ISP (`OFF`) | `6.665 / 1.630 / 2.266` | `4.208` | `5.790` | `0.6366 / 0.4006` | `29.56 / 41.31` | `0.7615` | `11.901` |
| Low-light static (`01`, lights OFF + blanket) | Linux `denoise ON` (offline CPU) | `4.701 / 0.741 / 1.043` | `2.301` | `4.252` | `0.8008 / 0.5962` | `31.09 / 46.61` | `0.9121` | `4.455` |
| Low-light static (`01`, lights OFF) | macOS 27.0 | `2.133 / 0.297 / 0.397` | `0.114` | `0.818` | `0.9400 / 0.8840` | `33.89 / 52.19` | `0.9748` | `4.357` |

## Motion-Scene Comparison (`1920x1080` NV12, 300 frames)

| Scene | Pipeline | Static-50% Pair Noise (LSB) | Full Pair Noise (LSB) | Frame-Diff RMS p50 (LSB) | Lag-1 / Lag-2 Autocorr (`r1 / r2`) | Spatial Laplacian RMS | ON-vs-OFF Static / Moving MAD (LSB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Low-light + slow wave (`03`, blanket) | Linux raw ISP (`OFF`) | `7.070` | `10.009` | `14.539` | `0.6204 / 0.3662` | `12.154` | — |
| Low-light + slow wave (`03`, blanket) | Linux `denoise ON` (offline CPU) | `5.233` | `8.797` | `13.347` | `0.7168 / 0.4534` | `3.756` | `3.088 / 4.482` (max `80.0`) |
| Low-light + slow wave (`03`, blanket) | macOS 27.0 | `5.323` | `9.782` | `15.318` | `0.8510 / 0.7279` | `3.423` | — |
| Normal-light + fast wave (`04b`, lights ON) | Linux raw ISP (`OFF`) | `12.146` | `20.827` | `33.883` | `0.4131 / 0.2027` | `9.658` | — |
| Normal-light + fast wave (`04b`, lights ON) | Linux `denoise ON` (offline CPU) | `11.349` | `20.392` | `33.571` | `0.4562 / 0.2364` | `4.422` | `2.460 / 2.131` (max `53.0`) |
| Normal-light + fast wave (`04b`, lights ON) | macOS 27.0 | `11.040` | `19.550` | `29.460` | `0.3588 / 0.2072` | `4.551` | — |

## Summary Findings

1. **Normal-light static:** Offline CPU `camera-denoise` matches macOS overall (`SSIM_Y 0.9286` vs `0.9133`, `PSNR_Y 32.13` vs `32.52 dB`, `Cb/Cr std 0.524/0.617` vs `0.561/0.703`) with higher spatial detail (`Laplacian RMS 7.607` vs `5.690`), though static-pixel frame-to-frame shimmer remains higher (`2.781` vs `0.406` LSB).
2. **Low-light static gap:** Spatial sharpness matches macOS (`Laplacian RMS 4.455` vs `4.357`), but macOS applies much stronger static-pixel temporal integration (`r1 = 0.9400`, `alpha ≈ 0.06` -> `0.114` LSB static pair noise, `SSIM 0.9748`, `temporal_std_y 2.133`) than Linux offline CPU (`r1 = 0.8008`, `alpha ≈ 0.20` -> `2.301` LSB static pair noise, `SSIM 0.9121`, `temporal_std_y 4.701`).
3. **Motion rejection:** Fast-motion ghosting is minimal (`on_vs_off_moving_mad = 2.131` LSB, `r1 = 0.456` vs macOS `0.359`, `Laplacian RMS 4.422` vs `4.551`).
4. **Trigger observation:** `aurora-camera-denoise-bench` estimated `sigma = 5.69` on `01-lowlight-static` (`mean_y = 118.9`), below `[apple,j616s]` `enter-noise = 7`.
5. **Follow-up:** Benchmark J616s on-device hardware `ave` MCTF and `ane` backends on these same 4 raw clips once J616s is free.


## Update — Luma+Noise-Gated CPU Tuning (`camera-denoise#41` `b249b2c2`) & On-Device Hardware `AVE` / `ANE` / `AVE+ANE` Benchmarks

Measured natively on `J616s` (`boot_id=0548ba5a-f191-4340-b7b6-ed58693b5e15`, `7.3.0+`, `Enforcing`, `failed=0`, `/dev/shm` tmpfs only, zero rootfs writes, zero reboots) over the exact same 4 saved Linux clips (AE-settled frames `30..299` for static scenes; `cdn-metrics` frames `15..269` + drift-free 2 s window `frames 60..119`):

- **Native Apple M4 Pro `test_cpu` (`NEON == scalar` bit-for-bit across dark `ll=256` & bright `ll=0`):** PASS (`dark +19.87 dB`, `bright +18.32 dB`, moving-block trail MSE `12.5` vs raw `64.6`).

### Low-Light Static (`01-lowlight-static`, AE-settled)

| Pipeline | 9 s `stdY / Cb / Cr` (LSB) | 9 s `PSNR Y / C` (dB) | 9 s `SSIM Y` | 2 s `mean / p50 / p90` (LSB) | Static-50% Pair Noise (LSB) | `r1` | `Laplacian RMS` | M4 Pro Latency / CPU @ 30 fps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Linux raw ISP (`OFF`) | `6.136 / 1.590 / 2.194` | `30.48 / 41.59` | `0.7676` | `4.704 / 4.158 / 7.540` | `2.199` | `0.571` | `11.901` | — |
| Linux HW `AVE` MCTF (`-b ave`) | `5.390 / 1.379 / 1.877` | `31.33 / 42.95` | `0.8246` | `3.856 / 3.369 / 5.914` | `1.572` | `0.699` | `8.596` | `10.59 ms` / `5.2%` |
| Linux CPU base (`main` `543c19f`) | `4.056 / 0.698 / 0.937` | `32.37 / 47.18` | `0.9135` | `2.288 / 1.404 / 4.681` | `0.405` | `0.902` | `4.618` | `2.79 ms` / `8.4%` |
| Linux HW `ANE` (`h16g-960x540`) | `3.661 / 1.590 / 2.194` | `33.01 / 41.59` | `0.9314` | `2.129 / 1.510 / 3.820` | `0.754` | `0.651` | `5.566` | `7.20 ms` / `12.9%` |
| Linux CPU tuned (`camera-denoise#41` `b249b2c2`) | `3.696 / 0.600 / 0.789` | `32.70 / 48.18` | `0.9324` | `1.831 / 0.974 / 3.834` | `0.314` | `0.905` | `3.996` | `2.79 ms` / `8.4%` |
| Linux HW `AVE + ANE` cascade | `3.439 / 1.379 / 1.877` | `33.27 / 42.95` | `0.9436` | `1.857 / 1.305 / 3.157` | `0.582` | `0.749` | `4.585` | `10.6+7.2 ms` / `18.2%` |
| macOS 27.0 reference | `2.133 / 0.297 / 0.397` | `33.89 / 52.19` | `0.9748` | `1.568 / 0.500 / 3.428` | `0.114` | `0.940` | `4.357` | — |

- **Normal-light static (`01b`):** Tuned CPU `#41` is 100% bit-for-bit identical to `main` (`stdY 3.188`, `SSIM 0.9296`, `PSNR 32.78/49.86 dB`). HW `AVE` gives `stdY 3.988 / SSIM 0.8970` (`10.60 ms`, `5.0%` CPU); HW `ANE` gives `stdY 2.754 / SSIM 0.9403` with raw chroma (`1.175/1.323`, `7.19 ms`, `13.0%` CPU).
- **Motion (`03` dim slow wave / `04b` lit fast wave):** `#41` `moving_mad 4.646 / 2.426` (vs base `4.482 / 2.131`), `AVE` `3.583 / 0.529`, `ANE` `4.493 / 2.472`.
