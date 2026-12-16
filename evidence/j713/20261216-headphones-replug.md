# J713 (M4 MacBook Air 13-inch, os-fw 26.6.2) headphone jack: physical unplug and re-plug

Hands-on test on 2026-12-16 with wired in-ear earphones that have an inline microphone (JBL, model not recorded). Omarchy, default kernel command line except for disk unlock options.

## Platform

| Item | Version |
| --- | --- |
| OS / System FW | `26.6.2` / `unknown` |
| Kernel | `linux-aurora 7.3.0.aurora14-1` (`7.3.0-14-1-ARCH`), omacom/linux-aurora tag `aurora-7.3.0-14`. That tag points at `508e6329d3ba`, which is aurora-silicon/linux `main` `c0f2c875bcdd` plus 9 carries. |
| Stage 1 / Stage 2 | `1.0.0b20-g28a8bc29` / `1.0.0b20-g28a8bc29` |
| Audio packages | `aurora-audio 4.1.aurora5-1`, `alsa-ucm-conf-aurora 10.aurora5-1`, `pipewire 1.6.12`, `wireplumber 0.5.21` |

Codec `cs42l84` (Revision 36) on card 2 `AppleJack` (`MacBook Air J713 Jack`).

## Steps and results

Volume was set to 15% before any playback. Test tone: 440 Hz on the left channel, then 660 Hz on the right channel, 1.5 s each at -20 dBFS.

1. Plugged in at the start:
   - `Headphone Jack` and `Headset Mic Jack` controls read `on`.
   - PipeWire default sink: `alsa_output.platform-sound-jack.HiFi__Headphones__sink` (External Headphones).
   - Default source: `alsa_input.platform-sound-jack.HiFi__Headset__source` (External Microphone).
   - The owner heard 440 Hz in the left ear and 660 Hz in the right ear.
2. Headset microphone, 12 s recording at 48 kHz:
   - speech measured -40 to -48 dBFS RMS per second, with peaks up to -24 dBFS;
   - an earlier recording with no speech measured -73 to -75 dBFS.
   - The recordings were deleted after the measurement.
3. Unplugged:
   - both jack controls changed to `off`;
   - the jack card profile changed to `off` and the headphone sink went away.
   - No speaker sink took over: the default sink became `Dummy Output`. On Omarchy, J713 speakers are gated until speakersafetyd ships a J713 profile (`speakersafetyd.service` is skipped by its ExecCondition; see omacom/omarchy-pkgs#4599). This is not a jack problem.
4. Plugged in again:
   - both jack controls changed back to `on`;
   - the External Headphones sink came back as the default at the same 15% volume, and the headset source came back too.
   - The owner again heard 440 Hz left and 660 Hz right.
5. The `Jack Impedance` control read `63` for these earphones. This is the measurement-only DCID readout from linux#4929. The earphones' rated impedance is not known.

No `cs42l84` or jack errors in the kernel log during the test.

Not covered: high-impedance headphones (`headphones-hiz`), sleep with headphones plugged in, and the 27.2 stub.
