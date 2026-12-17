# J313 capture-privacy-overlay (kernel capture_privacy full matrix)

- **Date:** 2026-12-17
- **Machine:** Apple MacBook Air M1 (`apple,j313`, T8103), system firmware 27.2
- **Aura:** `1.0.0b20-gfaaeed17` / U-Boot `2026.07`
- **Kernel:** Debian Aurora Testing `linux-image-7.3.0-10-aurora` (`7.3.0-17`)

## Results (working)

- Pre-raise default: `mode=0`, `camera=auto`, `style=auto`, `panel_off=revoke`, `position=0,0`, `uncovered=0`, `capture_indicator=off 0 0 0 0 none`.
- Raised `mode=1`, `camera=on`:
  - `card1-eDP-1/capture_privacy_indicator=kernel`
  - `video0/capture_privacy_indicator=kernel`
  - `pcmC0D0c/capture_privacy_indicator=kernel`
  - `pcmC0D1c/capture_privacy_indicator=kernel`
- Live indicator transitions (`eDP-1` 2560x1600 basic panel, DPMS On):
  - Mic only (`arecord -D hw:0,0 -f FLOAT_LE -c 3 -r 48000`): `mic 1120 0 320 32 bar`, `uncovered=0` -> post-mic `off 0 0 0 0 none`
  - Camera only (`v4l2-ctl -d /dev/video0 --stream-mmap`): `camera 1120 0 320 32 bar`, `uncovered=0` -> post-cam `off 0 0 0 0 none`
  - Camera + Mic simultaneous: `both 1120 0 320 32 bar`, `uncovered=0` -> return idle `off 0 0 0 0 none`, `uncovered=0`
- Security ratchets: lowering `mode` to `0` rejected (`EPERM`); lowering `camera` to `auto` rejected (`EPERM`).
- DPMS-off revocation (`eDP-1` DPMS Off, `panel_off=revoke`):
  - Mic capture refused (`arecord: read error: Operation not permitted`, `snd_soc_apple_aop audio.3.auto: capture refused: privacy indicator has no display (-19)`)
  - Camera stream refused (`VIDIOC_STREAMON returned -1 (No such device)`, `apple-isp 22a000000.isp: camera capture refused: indicator unavailable (-19)`)
- Regression: 0 UBSAN/FORTIFY/DART faults. (Unrelated pre-existing `aurora-touchid-setup.service` failed on boot; no audio/camera/display service failures.)
