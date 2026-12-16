# J615 headset and DisplayPort routing, 17 December 2026

The 15-inch M3 Air exposed both headset endpoints and the USB-C DisplayPort playback endpoint on its saved Fedora 45 installation. The jack was empty and both DisplayPort connectors were disconnected. This test establishes the available routes. Connected playback, high-impedance output and automatic microphone selection on replug still need physical tests.

## Saved boot

Firmware 27.2, kernel 7.3.0+ (`07adaadd88ab`, SHA-256 prefix `8797f7419806`), Aura `dev-8785b07e4bf4` (`35147ed8e0be`). The installed packages were aurora-audio 4.1-26, alsa-ucm-conf-aurora 10-12, PipeWire 1.6.11-1.fc45.aurora5, WirePlumber 0.5.19-1 and SGv2 0.75. The audio and UCM packages passed RPM verification.

Ten observations in two short runs showed Headphone Jack, Headset Mic Jack and Headphone Switch off and impedance 0 Ω. The active PipeWire metadata and PulseAudio interface agreed on the SGv2 speaker sink and internal array source in all ten. Both nodes existed. The [previous physical test](20261214-headphones-h3-735485e6.md) used a 63 Ω headset and captured the output change only. It cannot establish the automatic high-impedance voltage change or the [second headset microphone selection](https://github.com/aurora-silicon/asahi-audio/issues/53).

## Live ALSA control queries

Checked both downloaded archives against GitHub digests and both RPMs against their manifests from [Fedora 45 build 49818588501](https://github.com/aurora-silicon/fedora-aurora/actions/runs/49818588501). Queried stock UCM first and last. In between, each query process used temporary macaudio and apple_dcp profiles from alsa-ucm-conf-aurora 10-15, artifact 17013748456. Missing-device cases deliberately changed the discovery pattern in a temporary copy. No PCM was opened and no device sequence was executed.

| Endpoint | Stock and candidate | Missing-device control |
| --- | --- | --- |
| Headphones | AppleJ615 playback PCM 0, Jack DAC, Headphone Jack | Removing the playback match left only Headset |
| Headset | AppleJ615 capture PCM 0, Jack ADC PGA, Headset Mic Jack | Removing the capture match left only Headphones |
| USB-C DisplayPort | USBC card 8 playback PCM 0, HDMI1, priority 500, HDMI/DP Jack | Removing the playback match left no display endpoint |

Removing both Primary matches left neither jack endpoint. All four jack cases and both display cases passed. The temporary profiles were removed and both stock queries returned identical results afterward. This extends the [unplugged display check](20261216-dp-audio.md). [Display audio](https://github.com/aurora-silicon/linux/issues/4301) still requires a monitor, a valid ELD, a selected sink and a replug test.

## Offline policy checks

The installed jack-switch script and aurora-audio 4.1-30 from artifact 17014414602 matched [upstream](https://github.com/aurora-silicon/asahi-audio/blob/37328c6c581c2dbab096ef785ec05c5f38361d08/conf/asahi-jack-switch.lua) byte for byte. PipeWire rule matching passed seven cases per configuration. Both enable the headphone and microphone switches at priorities 1100 and 2100 and exclude USB and fallback nodes. Only 4.1-30 sets the initial route volume property to 0.125. The actual output level was unmeasured.

A Lua replay with synthetic route and metadata events selected both defaults on two plugs, preserved a later manual choice and cleared state when the nodes disappeared. It also cancelled a delayed selection after unplug. No physical switching result is inferred from this replay.

The kernel and Stage 2 checksums were unchanged, boot success was set, the next entry was empty, SELinux was enforcing and zero units failed. No package installation, playback, recording, reboot or default-route change.
