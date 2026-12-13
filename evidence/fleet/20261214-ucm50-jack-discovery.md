# ALSA jack discovery on four Macs

HARDCODE-AUDIT ran silent libasound UCM queries on 2026-12-14 with [alsa-ucm-conf-asahi #50](https://github.com/aurora-silicon/alsa-ucm-conf-asahi/pull/50) at `34f6e6d0447fa160ae5d484a736cdd2c1dfb0501` on kernel `735485e60c8c`. REVIEW10 checked all 16 recorded device lookups against that revision.

| Machine | Codec | Playback and capture PCM | Cases passed |
| --- | --- | --- | --- |
| J700 | CS42L83 | `hw:AppleJ700,0` | 4/4 |
| J413 | CS42L84 | `hw:AppleJ413,0` | 4/4 |
| J615 | CS42L84 | `hw:AppleJ615,0` | 4/4 |
| K114s | CS42L84 | `hw:AppleK114,0` | 4/4 |

Each unmodified lookup returned both Headphones and Headset. With the playback match absent, only Headset remained. With the capture match absent, only Headphones remained. With both absent, neither device appeared. No PCM was opened and no sound was played. These checks cover device selection only.

Lab logs are under `traces/audio/20261127-hardcode-audit/20261214-ucm-jack-pcm/`.
