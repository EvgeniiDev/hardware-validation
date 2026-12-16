# J713 headphone jack on saved EDGE

**Partial.** On 17 December the unplugged jack exposed both directions and the expected mixer controls. No playback, headset microphone recording, button test or physical replug took place on this boot.

The [physical test by kaczordodgers on 16 December](20261216-headphones-replug.md) used stub 26.6.2, kernel `508e6329d3ba` and aurora-audio 4.1.aurora5-1. The owner heard both channels, recorded speech and confirmed that the headphone sink and headset source returned on replug. That test used different software.

## Live readback

02:26 AEDT on the same [saved J713 boot](20261217-saved-camera-media.md) `e39ae274`, stub 27.2, default kernel `07adaadd88ab`, Aura `dev-8785b07e4bf4`, Fedora 45. Kernel and Stage 2 hashes matched before and after. The saved entry was active, no next entry was set, SELinux was enforcing and zero units failed.

- `rpm -V` was clean for aurora-audio 4.1-26.fc45 and alsa-ucm-conf-aurora 10-12.fc45. WirePlumber was 0.5.19 and alsa-lib was 1.2.16.1.
- Card 1 was `AppleJack`, driver `macaudio`, long name `MacBook Air J713 Jack`. Both `/proc/asound/AppleJack/pcm0p/info` and `pcm0c/info` reported `Primary (*)`.
- Two reads of `amixer -c AppleJack contents` matched across all 18 controls. Headphone Jack and Headset Mic Jack were off. Headphone Playback Mux was Primary and Speaker Playback Mux was Secondary. Jack DAC Playback Volume read 230/230 on a 0–256 scale. An unplugged reading cannot establish volume on insertion.

## Offline package comparison

The signed [Fedora 45 Testing index](https://aurorasilicon.org/fedora-aurora/45/testing/aarch64/repodata/repomd.xml) at revision `1796994048` referenced [these release RPMs](https://github.com/aurora-silicon/fedora-aurora/releases/tag/testing-f45-20261211.3). Both RPM hashes matched the index. The J713 Jack profile, macaudio.conf, HiFi-jack.conf, asahi-jack-switch.lua and 99-asahi.conf matched the five files read from J713.

The [publication plan](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49829879349/artifacts/17013578910) selected the following builds. Both CI archives matched the plan digests. Neither was installed for this test.

| Candidate | RPM SHA-256 |
| --- | --- |
| [alsa-ucm-conf-aurora 10-15.fc45](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49757512633/artifacts/16984791713) | `0a30ce7aafedb432081cc2e5fd5ad9dc192ccf85794b25e740626a74e94d7fbe` |
| [aurora-audio 4.1-30.fc45](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49757512633/artifacts/16985062930) | `74c339e3d641de9baed6e32c866e42556875f46ac223a0dd240b6c456de64802` |

Replayed the unmodified profiles with alsa-lib 1.2.16.1 using a simulated control interface with the captured card name, stream IDs and speaker mux. The fixture prohibited playback and mixer writes. Both profiles resolved stereo Headphones through Jack DAC and mono Headset through Jack ADC PGA on `hw:AppleJack,0`, with separate jack switches. All 12 applicable control settings in each profile had valid names and values in the hardware readback.

The [new profile](https://github.com/aurora-silicon/alsa-ucm-conf-asahi/pull/50) discovers the playback and capture devices independently. Moving the simulated Primary streams to 3 and 4 returned 3 and 4 respectively. Removing playback, capture or both removed just the corresponding devices. The installed profile specifies device 0 directly.

[Issue 42](https://github.com/aurora-silicon/alsa-ucm-conf-asahi/issues/42) remains open for a physical Fedora test with the published packages. Check for the selection dialog, left and right playback, headset capture, DAC response to buttons and default routing on unplug and replug. The earlier speaker-volume checks do not exercise those jack events.
