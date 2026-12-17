# J616s (M4 Pro 16-inch) Linux SGV2 vs macOS 27.0 Acoustic Reference

- **Date:** 2026-12-16 (macOS reference `17:59–18:01 AEDT`; Linux uncovered reference `18:31–18:35 AEDT`)
- **Machine:** J616s (MacBook Pro 16-inch M4 Pro, T6040, 6-amp `sn012776` + `aop_spkr`)
- **Linux setup (saved default, no reboot):** kernel `7.3.0+` (`07adaadd88ab`), Stage 2 Aura `dev-8785b07e4bf4`, firmware `27.2`, `pipewire-1.6.11-1.fc45.aurora5.aarch64`, `speakerguardd-v2-1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64`, `sgv2-speakers` `RR 20`, default sink `sgv2.voicing.j616` (RAOP off), SELinux `Enforcing`, `0` failed units.
- **macOS reference setup:** macOS `27.0` (`26A428`), built-in speakers via `/usr/bin/afplay` at 100% and 50%, built-in mic via TCC-authorized `MicRef.app` (48 kHz mono S16LE).
- **External bench reference mic (Linux run):** J713 (M4 Air, `sgv2.mic.j713`, 48 kHz mono S16LE, display lit, J713 speakers `0.00 [MUTED]`).
- **Privacy & taint:** Untainted measurement summaries only; raw microphone WAVs remain strictly local (`mode 600`) and are never committed or uploaded.
- **Board status note:** J616s `speakers` remains `partial` on saved `07adaadd88ab` / `aurora5` / `SGV2 0.75` pending RTB-1 deployment of merged `speakerguardd#418`/`#419`/`#289`, PipeWire Patch 1016 (`fedora-aurora#859` for [`speakerguardd#417`](https://github.com/aurora-silicon/speakerguardd/issues/417)), and the full post-fix 8-Mac acoustic pass.

## Excluded Run (`18:18–18:22 AEDT` — Partly Under Blanket)

An earlier Linux capture (`18:18–18:22 AEDT`) overlapped low-light camera testing while a blanket covered the M4 Pro. It is **excluded as INVALID for acoustics** and retained locally only to quantify the acoustic effect of the cover. On `test.wav` (100%, J616s mic), removing the blanket lowered trapped 315 Hz bass by `-1.54 / -2.02 dB` (L/R), restored absorbed 5 kHz treble by `+1.73 / +1.88 dB` (L/R), and collapsed a `+1.4 to +2.5 dB` `160–630 Hz` shelf down to `-0.22 to +0.34 dB` relative to macOS 27.0.

## Capture Accounting & Exit Codes (`18:31–18:35 AEDT` Uncovered Run)

All playback calls (`pw-play --target sgv2.voicing.j616`) returned `rc=0` (`6/6` main clips + `10/10` onset bursts; total audible stimulus `107.2 s`). Both `pw-record` instances (`sgv2.mic.j616` and `sgv2.mic.j713`) were stopped cleanly with `SIGINT` after each step's timed duration; PipeWire's `pw-cat`/`pw-record` signal handler flushes and finalizes the RIFF/WAV header and exits with status `1` (`stderr` empty on all 18 recordings). All 18 WAV headers (48 kHz mono S16LE) verified intact with exact frame counts matching their scheduled durations:

| Step | Stimulus / Volume | Playback rc | J616s WAV dur (frames) | J616s rec rc | J713 WAV dur (frames) | J713 rec rc | Clips (J616s / J713) |
|---|---|---:|---|---:|---|---:|---:|
| `00_ambient_pre` | Muted `0%` (5 s) | N/A | `5.141 s` (`246,784`) | 1 (SIGINT) | `5.163 s` (`247,808`) | 1 (SIGINT) | `0 / 0` |
| `01_test_100pct` | `test.wav` @ `100%` (21.14 s) | `0` | `23.424 s` (`1,124,352`) | 1 (SIGINT) | `23.467 s` (`1,126,400`) | 1 (SIGINT) | `0 / 0` |
| `02_test_50pct` | `test.wav` @ `50%` (21.14 s) | `0` | `23.467 s` (`1,126,400`) | 1 (SIGINT) | `23.467 s` (`1,126,400`) | 1 (SIGINT) | `0 / 0` |
| `03_tones_series_100pct` | `tones-series.wav` @ `100%` (11.40 s) | `0` | `13.760 s` (`660,480`) | 1 (SIGINT) | `13.760 s` (`660,480`) | 1 (SIGINT) | `0 / 0` |
| `04_sweep_20_20k_100pct` | `sweep_20_20k.wav` @ `100%` (10.0 s) | `0` | `13.461 s` (`646,144`) | 1 (SIGINT) | `13.461 s` (`646,144`) | 1 (SIGINT) | `0 / 0` |
| `05_pink_10s_100pct` | `pink_10s.wav` @ `100%` (10.0 s) | `0` | `13.461 s` (`646,144`) | 1 (SIGINT) | `13.461 s` (`646,144`) | 1 (SIGINT) | `0 / 0` |
| `06_music_30s_100pct` | `music_30s.wav` @ `100%` (30.0 s) | `0` | `33.472 s` (`1,606,656`) | 1 (SIGINT) | `33.451 s` (`1,605,632`) | 1 (SIGINT) | `0 / 0` |
| `07_onset_10x_100pct` | `onset_burst.wav` ×10 @ `100%` (3.5 s) + 5 mute/vol toggles | `10/10 rc=0` | `43.243 s` (`2,075,648`) | 1 (SIGINT) | `47.936 s` (`2,300,928`) | 1 (SIGINT) | `0 / 0` |
| `08_ambient_post` | Muted `0%` (4 s) | N/A | `4.139 s` (`198,656`) | 1 (SIGINT) | `4.160 s` (`199,680`) | 1 (SIGINT) | `0 / 0` |

**SGV2 journal (`speakerguardd-v2`):** `6/6` clean grant → play → idle-release cycles, `0` faults, `0` xruns, `0` thermal warnings, `0` over-capacity frames. Output restored to `Mute: yes`, `Volume: 0.00 [MUTED]` on both J616s and J713.

## Direct Linux SGV2 vs macOS 27.0 Comparison (J616s Built-in Mic)

Same hardware, same bench position, identical `test.wav` and `tones-series.wav`, identical DSP analysis:

| Metric (`test.wav` @ 100%) | Linux SGV2 (dBFS) | macOS 27.0 (dBFS) | Delta (Linux − macOS) |
|---|---:|---:|---:|
| `pink` (3 s stereo) | `-22.87` | `-22.97` | **`+0.10 dB`** |
| `Lsweep` (100 Hz–16 kHz) | `-13.52` | `-13.62` | **`+0.10 dB`** |
| `Rsweep` (100 Hz–16 kHz) | `-22.31` | `-22.19` | **`-0.12 dB`** |
| `Llow` (315 Hz) | `-14.25` | `-14.42` | **`+0.17 dB`** |
| `Ltone` (1 kHz) | `-11.13` | `-11.41` | **`+0.28 dB`** |
| `Lhigh` (5 kHz) | `-15.74` | `-16.33` | **`+0.59 dB`** |
| `100% − 50%` slider (`pink`) | `+15.71 dB` | `+15.71 dB` | **`0.00 dB`** |
| `100% − 50%` slider (`Lsweep`) | `+15.60 dB` | `+15.76 dB` | **`-0.16 dB`** |

### 21-Band 1/3-Octave Spectral Shape (`Lsweep`, Normalized @ 1 kHz)

Every 1/3-octave band from `125 Hz` to `12.5 kHz` matches macOS 27.0 within **`-0.73 dB` to `+0.57 dB`** (median `|delta| = 0.22 dB`, RMS `0.31 dB`):

| Band (Hz) | 125 | 160 | 200 | 250 | 315 | 400 | 500 | 630 | 800 | 1000 | 1250 | 1600 | 2000 | 2500 | 3150 | 4000 | 5000 | 6300 | 8000 | 10000 | 12500 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Linux − macOS (dB) | +0.44 | +0.29 | -0.22 | +0.34 | +0.30 | -0.73 | +0.17 | +0.11 | -0.32 | 0.00 | -0.19 | -0.01 | +0.31 | +0.07 | +0.32 | +0.11 | -0.04 | -0.01 | +0.35 | +0.02 | +0.57 |

### 3-Level 1 kHz H2 Linearity (`tones-series.wav` @ 100%)

| Stimulus Level | Linux L RMS / H2% | macOS L RMS / H2% | Linux R RMS / H2% | macOS R RMS / H2% |
|---|---|---|---|---|
| `-18 dBFS` | `-15.83 dBFS` / `0.801%` | `-16.86 dBFS` / `0.695%` | `-25.00 dBFS` / `0.306%` | `-26.81 dBFS` / `0.357%` |
| `-12 dBFS` | `-10.25 dBFS` / `1.402%` | `-11.15 dBFS` / `1.387%` | `-20.17 dBFS` / `0.418%` | `-21.77 dBFS` / `0.443%` |
| `-6 dBFS` | `-7.22 dBFS` / `2.060%` | `-8.00 dBFS` / `1.890%` | `-17.26 dBFS` / `0.556%` | `-18.81 dBFS` / `0.348%` |

## Part B Wideband, Pop/Click & Start-from-Silence Results (Linux @ 100%)

- **Wideband 100% (`j616s` mic / `j713` bench mic, 0 clips):** `sweep_20_20k` `-12.95 / -26.60 dBFS` RMS, `pink_10s` `-18.17 / -32.27 dBFS` RMS, `music_30s` `-20.97 / -30.31 dBFS` RMS.
- **Pop/click gate (`07_onset_10x_100pct`, joint `+6 dB` peak and `+3 dB` RMS threshold vs quiet p95):** **`0/50` pop flags** (`0/10` pre-onset, `0/10` post-burst close, `0/5` silent mute/volume transitions on both mics; max silent-transition 50 ms rise `+0.19 / +1.07 dB` on J616s, `+0.30 / +0.19 dB` on J713).
- **Start-from-silence onset latency (independent `j713` bench mic, zero shared-graph slip):**
  - Warm (1.0 s gap, `n=5`): median **`192.0 ms`** (`181–202 ms`)
  - Idle-suspended (6.5 s gap, `n=4`): median **`255.5 ms`** (`241–268 ms`, `+63.5 ms` over warm)
  - Cold (32 s idle, `n=1`): **`248.0 ms`** (`+56.0 ms` over warm)
- **Start continuity on aurora5 with SGV2 0.75.** In the original analysis the cold and first three idle bursts lasted 306–317 ms against 348 ms warm. The fourth idle burst had a short opening followed by a much longer interruption than the initial 20 ms estimate suggested.

### Fourth idle burst on both microphones

The built-in mic detected 11 ms of tone followed by 96 ms below threshold. The independent J713 mic detected 22 ms followed by 86 ms below threshold. Tone returned at 107 and 108 ms respectively, relative to each mic’s first detection. Neither stream contained a run of 10 ms of digital zeros during this burst. The two recordings support an acoustic interruption. They cannot identify the cause or establish the behavior of later releases.

| Mic | Longest dip on idle 4 | Longest dip across nine other bursts | Tone level 40–90 ms after detection |
|---|---:|---:|---:|
| J616s built-in | 96 ms | 0 ms | −39.3 dB |
| J713 bench | 86 ms | 4 ms | −16.4 dB |

For this continuity check, measure the combined magnitude of the 1 and 3 kHz Fourier bins in consecutive 1 ms windows. Use half the recording’s 99th percentile magnitude as the detection threshold. Count the longest consecutive stretch below threshold between the first and last detections in each burst. Compare median magnitude at 40–90 ms with 160–310 ms on the same mic. Across thresholds of 45%, 50%, 55% and 60%, the fourth idle dip lasted 96 ms locally and 68–86 ms on the bench. All other dips were at most 9 ms. Keep this historical [wake issue](https://github.com/aurora-silicon/speakerguardd/issues/417) separate from subsequent tests with different releases and stimuli.
