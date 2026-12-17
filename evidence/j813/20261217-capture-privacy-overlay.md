# J813 capture-privacy-overlay (kernel capture_privacy full matrix)

- Board: J813 (MacBook Air 13" M5, T8142)
- OS + System FW: 27.2
- Aura: `1.0.0b21.3-ga50b4a4c` / U-Boot `2026.07-aurora-src.202612151`
- Kernel: Debian Aurora Testing `linux-image-7.3.0-10-aurora` `7.3.0-17`

## Results

- Pre-raise default: `mode=0`, `camera=auto`, `style=auto`, `panel_off=revoke`, `position=0,0`, `uncovered=0`, `capture_indicator=off 0 0 0 0 none`
- Raised `mode=1`, `camera=on`:
  - `card1-eDP-1/capture_privacy_indicator=kernel`
  - `video0/capture_privacy_indicator=kernel`
  - `pcmC0D0c/capture_privacy_indicator=kernel`
- Live indicator transitions (`eDP-1` DPMS On):
  - Mic only (`arecord -D hw:0,0 -f FLOAT_LE -c 3 -r 48000`): `mic 1444 25 14 14 dot`, `uncovered=0` -> post-mic `off 0 0 0 0 none`
  - Camera only (`v4l2-ctl -d /dev/video0 --stream-mmap`): `camera 1444 25 14 14 dot`, `uncovered=0` -> post-cam `off 0 0 0 0 none`
  - Camera + Mic simultaneous: `both 1444 25 14 14 dot`, `uncovered=0` -> return idle `off 0 0 0 0 none`, `uncovered=0`
- Security ratchets: lowering `mode` to `0` rejected (`EPERM`); lowering `camera` to `auto` rejected (`EPERM`)
- DPMS-off revocation (`eDP-1` DPMS Off, `panel_off=revoke`):
  - Mic capture refused (`arecord: read error: Operation not permitted`, `snd_soc_t8152_aop_audio: capture refused: privacy indicator has no display (-19)`)
  - Camera stream refused (`VIDIOC_STREAMON returned -1 (No such device)`, `apple-isp: camera capture refused: indicator unavailable (-19)`)
- Regression: 0 failed systemd units, 0 UBSAN/FORTIFY/DART faults.
