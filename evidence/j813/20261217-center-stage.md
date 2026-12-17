# J813 Center Stage Camera Framing Verification (Debian Aurora Testing)

- **Date:** 2026-12-17
- **Machine:** Apple MacBook Air 13" M5 (`apple,j813`, T8142), system firmware 27.2
- **Aura:** `1.0.0b21.3-ga50b4a4c` / U-Boot `2026.07-aurora-src.202612151`
- **Kernel:** `7.3.0-10-aurora` (`7.3.0-17`)
- **Packages (`debian-aurora/testing`):** `aurora-camera-denoise 0.1.0-9`, `aurora-camera-denoise-framing 0.1.0-9`

## Result (partial — live auto-framing verified; Desk View still pending)

- `aurora-camera-denoise.service` active on `sensor:imx958-uw` (`/dev/video0`, `apple-isp`) across 6 discrete NV12 modes (`1280x720`, `1440x1080`, `1080x1080`, `1920x1080`, `1080x1920`, `1760x1328` at 15–30 fps).
- PipeWire node `aurora_camera_denoise.v4l2_input.platform-4a0000000.isp` ("MacBook Air Camera") publishes `"camera.framing.supported": true`, `"camera.zoom.min": 1.0`, `"camera.zoom.default": 1.5`, `"camera.zoom.max": 3.0`.
- Enabled live automatic framing via PipeWire `Props` (`camera.framing = true`, `camera.zoom = 0.0` auto-zoom) and ran a live `1280x720@30` NV12 Wayland preview (`gst-launch-1.0 pipewiresrc ! videoconvert ! waylandsink`) on `eDP-1`.
- Hands-on eyes-on check confirmed smooth face tracking and auto-zoom framing with clean image quality.
- Disabled `camera.framing = false` and closed preview cleanly: ANE endpoint started and powered down cleanly (`H17 ANE: idle: parked until the next request`), 0 ISP/ANE/kernel faults, 0 failed systemd units.
- Remains `partial`: Desk View stream (`/dev/video1`) not exposed on this boot (`apple-isp` exposes `/dev/video0` only); Desk View check remains pending.
