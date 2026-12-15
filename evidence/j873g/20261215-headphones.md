# J873g (Mac mini M6) — 3.5 mm TRRS Headset Jack Verification (2026-12-15)

- **Board:** `j873g` (Mac mini M6, T8152, Stub 27.2)
- **Kernel:** `7.3.0-10-aurora` (`linux-image-7.3.0-10-aurora 7.3.0-10`)
- **Aura Stage 2:** `1.0.0b21`
- **Audio Hardware:** Cirrus Logic CS42L84 (`cs42l84 0-004b`, Revision 36), ALSA `card 0 [AppleJ873]: macaudio - Mac mini J873`, evdev `Mac mini J873 Headphone Jack` (`input4`), GPIO IRQ `Apple-GPIO 203` (`cs42l84`)
- **Test Headset:** 3.5 mm TRRS wired earbuds with inline microphone (Sony MDR-EX15AP)

## 1. TRRS Jack Detection and PipeWire Auto-Routing

- Plugging the 3.5 mm TRRS headset asserted both ALSA jack controls and enabled both mixer switches:
  - `Headphone Jack = on`, `Headset Mic Jack = on`
  - `Headphone Switch = on`, `Headset Mic Switch = on`
- WirePlumber automatically switched the PipeWire default sink and source:
  - `s-default-nodes: jack plugged: default.configured.audio.sink = alsa_output.platform-sound.HiFi__Headphones__sink` (`External Headphones`, vol `0.40`)
  - `s-default-nodes: jack plugged: default.configured.audio.source = alsa_input.platform-sound.HiFi__Headset__source` (`External Microphone`, vol `1.00`)

## 2. Stereo Left / Right Playback (Ear-Verified)

- Played a 48 kHz 16-bit stereo test clip (`1.5 s` 440 Hz left-only -> `0.3 s` silence -> `1.5 s` 660 Hz right-only) directly to `alsa_output.platform-sound.HiFi__Headphones__sink` (`rc=0`, `0` kernel audio errors).
- Owner confirmed clear, properly separated Left (440 Hz) then Right (660 Hz) tones in the earbuds with no distortion.

## 3. Headset Microphone Capture and Voice Loopback (Ear-Verified)

- Initial 4 s capture via `pw-record --target=alsa_input.platform-sound.HiFi__Headset__source --rate=48000 --channels=1 --format=s16`: `190,464` frames, peak `4147` (`-18.0 dBFS`), RMS `222.5`, `185,321/190,464` non-zero samples, `0` kernel audio errors.
- Live 5 s voice loopback (48 kHz mono S16_LE capture played straight back to `alsa_output.platform-sound.HiFi__Headphones__sink`): `237,568` frames (`4.95 s`), peak `5402` (`-15.7 dBFS`), RMS `576.4` (`-35.1 dBFS`), `236,796/237,568` non-zero samples, `0` kernel audio errors.
- Owner confirmed hearing their recorded voice played back cleanly in the earbuds.

## 4. Unplug / Replug Hotplug

- Live unplug and replug incremented `cs42l84` GPIO IRQ count (`9 -> 15`), triggered WirePlumber jack re-detection (`s-default-nodes: jack plugged: default.configured.audio.sink = alsa_output.platform-sound.HiFi__Headphones__sink`), and re-selected `External Headphones` as the default sink with `0` kernel audio errors.
