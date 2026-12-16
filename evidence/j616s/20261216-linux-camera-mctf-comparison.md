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
