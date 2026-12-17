# J813 Center Stage Camera Framing Recheck (Debian Aurora Testing)

- **Date:** 2026-12-17
- **Machine:** Apple MacBook Air 13" M5 (`apple,j813`, T8142), system firmware 27.2
- **Kernel:** `7.3.0-10-aurora` (`7.3.0-17`)
- **Packages (`debian-aurora/testing`):** `aurora-camera-denoise 0.1.0-9`, `aurora-camera-denoise-framing 0.1.0-9`

## Result (partial)

- Upgraded `aurora-camera-denoise` `0.1.0-7 -> 0.1.0-9` and installed `aurora-camera-denoise-framing 0.1.0-9`.
- `aurora-camera-denoise.service` active on `sensor:imx958-uw` (`/dev/video0`, `apple-isp`, NV12 discrete modes including `1280x720`, `1440x1080`, `1080x1080`, `1920x1080`, `1080x1920`, `1760x1328` at 15–30 fps).
- PipeWire node publishes `"camera.framing.supported": true`, `"camera.zoom.min": 1.0`, `"camera.zoom.default": 1.5`, `"camera.zoom.max": 3.0`, and `"camera.framing"` / `"camera.zoom"` controls.
- Remains `partial`: live eyes-on auto-framing crop movement and Desk View check still pending.
