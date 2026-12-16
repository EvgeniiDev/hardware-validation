# J616s (M4 Pro, T6040) macOS 27.0 Camera Format & MCTF Reference (Metadata Only)

- **Date:** 2026-12-16 (17:51–17:57 AEDT)
- **Machine / OS:** `J616s` (MacBook Pro 16" M4 Pro, `T6040`), native macOS `27.0` (`26A428`)
- **Capture tool:** Swift 6.4 AVFoundation bundle (`CamRef.app`, `org.aurorasilicon.camref`, `NSCameraUsageDescription`) launched in console user `502` Aqua session; `kTCCServiceCamera` granted (`AUTH_RESULT=authorized granted=true`), witnessed by `HANDSON-DRIVER` (`HD-CAM-1756`, `HD-CAM-1758`).
- **Privacy / taint:** Metadata and numeric summaries only. Raw `420v` (NV12) captures and PNG stills are retained strictly privately in local store `traces/camera/20261216-j616s-macos-ref/` and are never uploaded. Not tainted (own macOS AVFoundation measurements).

## AVFoundation Device & Format Inventory

- **`MacBook Pro Camera`** (`AVCaptureDeviceTypeBuiltInWideAngleCamera`, default active `1920x1080 420v` @ `30.00 fps`, `center_stage=true` on all 7 formats, `15–30 fps`):
  - `640x480`, `1280x720`, `1760x1328`, `1328x1760`, `1552x1552` (max pixel area `2,408,704`), `1920x1080` (default / max width), `1080x1920` — all `420v` (NV12), max `30.00 fps`.
- **`MacBook Pro Desk View Camera`** (`AVCaptureDeviceTypeDeskViewCamera`, `center_stage=false`):
  - `1920x1440 420v`, `15–30 fps` (active `30.00 fps`).

## Captured 10 s Raw NV12 Reference Clips & Exclusions

Every clip captured `300/300` frames (`0` dropped, `29.997` fps achieved, `1920x1080 420v`, `933,120,000` B raw NV12, `3` lossless PNG stills, `center_stage=off`).

| Clip | Role | Lighting & Scene | Mean Y (min / med / max) | Static-50% Pair Noise `RMS(dY)/√2` (LSB) | Full Pair Noise (LSB) | Motion-10% Pair Noise (LSB) | Static-50% Lag-1 / Lag-2 Autocorr | Frame-Diff RMS p50 / p95 / max (LSB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `01b-normal-static` | Canonical (1) Normal-light static | All room lights ON, static scene | `125.78` (`124.35` / `125.83` / `126.00`) | `0.406` | `0.738` | `2.173` | `0.7919` / `0.6210` | `1.092` / `2.197` / `4.368` |
| `01-default-static-normal` | Canonical (2) Low-light static | Room lights OFF (evening ambient daylight), static scene | `125.85` (`124.14` / `125.93` / `126.49`) | `0.114` | `0.818` | `5.617` | `0.9400` / `0.8840` | `3.744` / `4.125` / `4.683` |
| `03-lowlight-slow-motion` | Canonical (3) Low-light + slow motion | Room lights OFF, evening daylight, blanket draped over camera area, slow hand wave under blanket | `135.20` (`85.39` / `137.10` / `146.45`) | `5.323` | `9.782` | `21.739` | `0.8510` / `0.7279` | `15.318` / `24.306` / `28.999` |
| `04b-normal-fast-motion` | Canonical (4) Normal-light + fast motion | All room lights ON, brisk hand wave | `124.74` (`99.31` / `124.12` / `146.44`) | `11.040` | `19.550` | `37.412` | `0.3588` / `0.2072` | `29.460` / `45.036` / `49.886` |
| `02-max-static-normal` | Auxiliary max-format static | Room lights OFF (evening daylight), static; sensor `active=1552x1552 420v`, output `1920x1080 420v` | `126.43` (`124.42` / `126.54` / `126.80`) | `0.108` | `0.776` | `5.352` | `0.9325` / `0.8699` | `3.737` / `3.985` / `4.138` |
| `04-normal-fast-motion` | **Excluded** from primary MCTF set | Inadvertent early trigger at 17:54:20 during lights-ON transition before Ryan's Enter cue; superseded by `04b-normal-fast-motion` | `139.48` (`128.57` / `139.88` / `141.99`) | `0.467` | `1.358` | `5.643` | `0.8623` / `0.7415` | `1.330` / `8.347` / `11.009` |

## MCTF Baseline Summary for Linux `camera-denoise`

- **Low-light static:** AR(1) temporal autocorrelation `r1 = 0.9400`, `r2 = 0.8840` (`r1^2 = 0.8836`) -> effective temporal blend weight `alpha ≈ 0.06` (~16-frame integration), static-pixel pairwise noise `0.114` LSB.
- **Normal-light static:** `r1 = 0.7919`, `r2 = 0.6210` (`r1^2 = 0.6271`) -> `alpha ≈ 0.21` (~5-frame integration), static-pixel pairwise noise `0.406` LSB, full-frame diff RMS `1.092` LSB.
- **Fast motion:** `r1` drops to `0.3588` (`r2 = 0.2072`) at `frame_diff_rms_p50 = 29.46` LSB, releasing temporal blending to avoid motion trails.
- **Next:** Capture the same 4 scenes on J616s Linux (`1920x1080@30` NV12) with `camera-denoise` OFF and ON once J616s returns to Linux and evaluate with the same analyzer.
