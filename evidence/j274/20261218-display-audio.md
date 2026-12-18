# J274 (Mac mini M1) — Audio over HDMI (`display-audio`)

- **Date:** 2026-12-18
- **Board:** Apple Mac mini (M1) / `J274` (`T8103`, system firmware `27.2`)
- **Distro:** Debian Aurora Testing (`7.3.0-10-aurora`, `linux-image-7.3.0-10-aurora 7.3.0-17`)
- **Stage 2:** `aura 1.0.0b21.3-ga50b4a4c / U-Boot 2026.07-aurora-src.202612172`
- **Audio stack:** `aurora-audio 4.1.aurora2-14`, `pipewire 1.6.9-2+aurora4`, `wireplumber 0.5.21-1`
- **Sink:** EIZO EV2780 connected on native HDMI (`card1-HDMI-A-1`), ALSA `card 8: HDMI [Apple HDMI], device 0`, PipeWire default sink `alsa_output.platform-238330000.audio-controller.HiFi__HDMI1__sink` (`s24-32le 2ch 48000Hz`)

## Verification

1. Confirmed native HDMI output connected and PipeWire/WirePlumber auto-selected the EIZO EV2780 HDMI sink (`EV2780`):

```text
/sys/class/drm/card1-HDMI-A-1/status:connected
card 8: HDMI [Apple HDMI], device 0: Apple HDMI [Apple HDMI]
90	alsa_output.platform-238330000.audio-controller.HiFi__HDMI1__sink	PipeWire	s24-32le 2ch 48000Hz	SUSPENDED
```

2. Played stereo WAV speaker test (`speaker-test -c 2 -t wav -l 1` at 48 kHz, 2 channels, volume 0.70 unmuted):

```text
Playback device is default
Stream parameters are 48000Hz, S16_LE, 2 channels
WAV file(s)
Rate set to 48000Hz (requested 48000Hz)
 0 - Front Left
 1 - Front Right
```

3. **Result:** Audibly confirmed clear stereo speech ("Front Left", "Front Right") from the EIZO EV2780 HDMI speakers. Earlier silent PCM check (`20261209-wave6-display-pd.log`) also confirmed ALSA playback completion (`rc=0`) on both `card 8` (Apple HDMI) and `card 9` (Apple USB-C DisplayPort). Promoting `display-audio` from `partial` to `working`.
