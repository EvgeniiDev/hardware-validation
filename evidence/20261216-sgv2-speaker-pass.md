# Saved speaker checks, 16 December 2026

The [wake analysis](20261216-sgv2-wake.md) found a weak or displaced opening after idle on all four Macs with usable wake captures. This changes J473 from pass to partial on the board. The other three already had separate failures. See [speakerguardd #417](https://github.com/aurora-silicon/speakerguardd/issues/417).

The [driver groups and left/right comparison](20261216-sgv2-balance.md) separate modeled activity, fresh woofer sense readings and microphone measurements. The large microphone differences on J616s and J713 remain unresolved.

The [silent starts and input checks](20261216-sgv2-silent-starts.md) cover all eight systems. The installed speakerguardd v2 supervisor owned protection throughout. After five clean silent starts, the test opened the normal desktop PipeWire voicing sink, checked a silent grant and used 15%, 30% and at most 50% system volume. No remote audio sink was used. Each system ran separately. Speaker volume and mute were restored and verified after testing.

Each left and right input carried 315 Hz and 5 kHz identifiers, a 1 kHz tone and a four-second logarithmic 100 Hz to 16 kHz sweep. Three seconds of pink noise followed. The low and high bands exercise the normal crossover. The mic cannot isolate two woofers sharing a band. SGV2 model activity is a routing check and cannot establish physical output by itself.

The measurements include the room, mic processing and chassis coupling. Tone margins compare power within 6 Hz of the tone against the same band during quiet. The 1 kHz distortion estimate is the RMS ratio of harmonics 2–10 to the fundamental using a Hann window. Higher harmonics 6–30 at 315 Hz screen for buzz. These are recording-path estimates. Sample clipping means reaching either full-scale endpoint. An unclipped mic cannot rule out every driver defect.

Response is relative to 1 kHz at 125, 250, 500, 1000, 2000, 4000, 8000 and 14000 Hz. After correlation, six 25 ms Hann windows follow the sweep phase around each frequency. The analysis subtracts estimated quiet power and omits bands less than 6 dB above it. Historical results use different gains and input paths. They provide context only.

For the click screen, 50 ms windows step every 10 ms from just before a control call through the estimated response. Peak and RMS are compared to the respective 95th percentiles in quiet. A joint rise of 6 dB peak and 3 dB RMS flags a candidate for review. The screen also checks gaps before and after the program segments. This is a screening rule for this session. There was no headphone fixture, boot test or calibrated analog loopback.

Onset times are uncorrected milliseconds from invoking the player to the correlated chirp in the mic stream. Groups are warm, idle after at least 5.8 seconds and long idle after at least 30.5 seconds. The last is a cold-start proxy. The speaker node was checked for suspension. Kernel grant times come from the journal. Wake holds are reported by the supervisor and can overlap startup. No separate measurement isolates the codec, PipeWire or capture latency. These numbers cannot certify parity with macOS. A protection event ends the row, even during silence.

## j413

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/415#issuecomment-7757037546)** · The Speaker Sense follower resynced at delay 2031 during the muted digital-zero check, 2.529 s after grant. The verifier had passed five silent starts on this boot. The earlier 2 December full-duplex run reported zero dropouts. No audible test on this boot.

The sound duration was at most 0 s including signal-file padding. The main test had 262 engine records, 0 lost and 0 unhealthy polls.

## j473

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/417)** · The [opening after idle](20261216-sgv2-wake.md) failed in all nine measurable trials. Protected mono playback passed for both input trials at 50%, with 16 clean control transitions. The adjacent J616s recorded with its speakers muted. Left and right are input trials into one mono output. The two clocks and transport add timing uncertainty. The 25 November run had only 3–8 dB room margin on this bench. Broadband levels here are dominated by the room. The matched sweep above 1 kHz is more informative. The 1 kHz fundamentals differed by 0.34 dB. The 315 Hz higher harmonics did not exceed the quiet measurement. The 1 kHz harmonic sum was within 3 dB of quiet, so the THD figures are noise-limited. No buzz or clipping was detected. The low sweep bands remain unverified. All ten suspended starts completed. Four of five long-idle trials yielded acoustic matches. On the fifth the first capture timestamp in that group came 720 ms after the call. No timing or dropout inference is possible for that trial.

The sound duration was at most 26.94 s including signal-file padding. The main test had 4646 engine records, 0 lost and 0 unhealthy polls. Model activity was nonzero on 1 of 1 channels.

The mic measured quiet at -48.66 dBFS RMS, pink at -48.88 dBFS RMS and a peak of -35.50 dBFS across the main test. There were 0 full-scale samples. Left/right sweep RMS was -48.96/-48.67 dBFS. The 315 Hz, 5 kHz and 1 kHz margins were 5.68/5.48, 64.77/63.80 and 31.94/32.27 dB respectively. Estimated 1 kHz THD was 0.997/1.690%. Higher harmonics at 315 Hz measured -33.06, -30.75 dBc. The 1 kHz fundamentals were -58.11/-57.77 dBFS. The harmonic sums were -2.95/+1.96 dB above the same bins in quiet. Values near zero indicate noise-limited distortion estimates.

| Sweep response in dB | 125 Hz | 250 | 500 | 1k | 2k | 4k | 8k | 14k |
|---|---|---|---|---|---|---|---|---|
| L | — | — | — | 0 | -0.4 | -5.5 | -9.5 | -21.2 |
| R | — | — | — | 0 | -0.7 | -5.1 | -9.3 | -20.9 |

Warm · idle · long idle median/worst milliseconds (count) were 197.9/217.6 (5) · 208.7/231.5 (5) · 226.4/301.6 (4). Call to grant minimum, median and maximum were 60.8, 70.8, 139.6 ms. Reported wake holds were 2.2, 7.6, 23.4 ms in the same order.

<details><summary>50 ms transition measurements relative to quiet</summary>

| Event | Peak change (dB) | RMS change (dB) |
|---|---|---|
| start quiet | -1.16 | +0.56 |
| end quiet | -1.19 | -0.22 |
| start mid | -1.91 | -0.96 |
| end mid | -0.80 | -1.07 |
| start control | -0.80 | -0.44 |
| event down | -2.32 | -1.21 |
| event up | -0.74 | -0.64 |
| event mute | -2.03 | -0.84 |
| event unmute | -0.20 | -2.06 |
| end control | -1.78 | -0.58 |
| start test | -0.87 | -0.44 |
| end test | +0.41 | -0.16 |
| open | +0.74 | +0.96 |
| pause | +1.89 | +0.41 |
| resume | +0.19 | +0.17 |
| close | +0.59 | +0.10 |
| L low before | -2.40 | -0.73 |
| L high before | -1.73 | -1.42 |
| L tone before | -1.14 | -2.18 |
| L sweep before | -2.24 | -1.32 |
| L low after | -1.14 | -1.01 |
| L high after | -3.09 | -2.69 |
| L tone after | -1.76 | -0.78 |
| L sweep after | -1.61 | -1.39 |
| R low before | -1.61 | -1.65 |
| R high before | -0.76 | -0.69 |
| R tone before | -1.23 | -1.44 |
| R sweep before | -2.75 | -3.59 |
| R low after | -0.76 | -1.53 |
| R high after | -1.23 | -1.44 |
| R tone after | -2.75 | -2.58 |
| R sweep after | -2.64 | -1.58 |
| warm0 before | -2.35 | -2.14 |
| warm0 after | -3.26 | -3.34 |
| warm1 before | -1.98 | -1.51 |
| warm1 after | -1.68 | -1.51 |
| warm2 before | -0.80 | +0.08 |
| warm2 after | -1.07 | -1.33 |
| warm3 before | -3.97 | -2.58 |
| warm3 after | -1.66 | -0.42 |
| warm4 before | -0.48 | -0.23 |
| warm4 after | -1.81 | -2.08 |
| idle0 before | -4.66 | -3.64 |
| idle0 after | -5.53 | -2.90 |
| cold0 before | -0.96 | -1.35 |
| cold0 after | -2.24 | -3.29 |
| idle1 before | -1.61 | -1.03 |
| idle1 after | -2.75 | -3.19 |
| cold1 before | -4.52 | -3.81 |
| cold1 after | -1.21 | -0.35 |
| idle2 before | -1.03 | -2.63 |
| idle2 after | -2.53 | -2.74 |
| cold2 before | -5.19 | -4.69 |
| cold2 after | -3.97 | -2.66 |
| idle3 before | -0.04 | -1.92 |
| idle3 after | -1.23 | -0.77 |
| cold3 before | -3.81 | -2.32 |
| cold3 after | -1.47 | -3.12 |
| idle4 before | -3.62 | -4.40 |
| idle4 after | -3.09 | -5.33 |

</details>

## j316s

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/415#issuecomment-7757045738)** · The Speaker Sense follower resynced at delay 2079 during the first sweep. The stop occurred 5.35 s after the program started and before the right side or pink noise. The headless saved boot declined mic access because it could not show the privacy indicator. The earlier 5 December check measured pink and sweep levels 13.9 and 23.3 dB over quiet. Current acoustics are unverified.

The main test had 1959 engine records, 0 lost and 0 unhealthy polls. Model activity was nonzero on 6 of 6 channels. Current and voltage sense were nonzero on 4 channels.

The two pilot files totalled 3.10 s. The main player stopped within 5.92 s of invocation, so at most 9.02 s of signal files could have played.

## j615

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/415)** · The verifier recorded one speaker xrun in five silent starts. No audible playback.

## j616s

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/380#issuecomment-7756923076)** · The Speaker Sense follower reported delay 4384 and resynced 85 ms after a silent pause request. A stale heartbeat caused withdrawal while demand was true. The 10.09 dB sweep difference at the mic needs a matched balance reference. Both low and high identifiers were present. The 14 December check measured 880 Hz at 8.26 dB over quiet. The earlier macOS 27.0 trace measured 0.144% THD and relative response +1.5, +2.7, −1.5, 0, +2.0, +0.7, −2.2, −2.0 dB using both sides together. [Wake check](20261216-sgv2-wake.md) also failed in 1 of 1 measured starts after idle ([#417](https://github.com/aurora-silicon/speakerguardd/issues/417)).

The sound duration was at most 25.32 s including signal-file padding. The main test had 4658 engine records, 0 lost and 0 unhealthy polls. Model activity was nonzero on 6 of 6 channels. Current and voltage sense were nonzero on 4 channels.

The mic measured quiet at -48.62 dBFS RMS, pink at -38.33 dBFS RMS and a peak of -19.35 dBFS across the main test. There were 0 full-scale samples. Left/right sweep RMS was -29.08/-39.17 dBFS. The 315 Hz, 5 kHz and 1 kHz margins were 39.34/25.13, 85.92/64.87 and 59.42/46.88 dB respectively. Estimated 1 kHz THD was 0.524/0.272%. Higher harmonics at 315 Hz measured -62.28, -49.15 dBc. The 1 kHz fundamentals were -27.74/-40.28 dBFS. The harmonic sums were +21.94/+3.72 dB above the same bins in quiet. Values near zero indicate noise-limited distortion estimates.

| Sweep response in dB | 125 Hz | 250 | 500 | 1k | 2k | 4k | 8k | 14k |
|---|---|---|---|---|---|---|---|---|
| L | -3.2 | -0.8 | -2.4 | 0 | 1 | -1 | -1.7 | -2.1 |
| R | 2.9 | 3.4 | -0.7 | 0 | 5.4 | 2.1 | -3.3 | -9.6 |

Warm · idle · long idle median/worst milliseconds (count) were 207.8/230.0 (5) · 230.3/230.3 (1) · —. The one measured grant took 106.1 ms with a 17.8 ms hold.

<details><summary>50 ms transition measurements relative to quiet</summary>

| Event | Peak change (dB) | RMS change (dB) |
|---|---|---|
| start quiet | -0.38 | -0.83 |
| end quiet | -0.62 | -0.31 |
| start mid | +0.85 | +0.38 |
| end mid | -1.14 | -0.92 |
| start control | +0.29 | -0.74 |
| event down | -0.14 | +0.90 |
| event up | -2.22 | -1.85 |
| event mute | -2.33 | -1.06 |
| event unmute | -0.62 | -0.03 |
| end control | -2.51 | -1.34 |
| start test | -2.72 | -1.38 |
| end test | -2.10 | -1.10 |
| open | -0.16 | +0.06 |
| pause | -1.40 | -0.34 |
| L low before | -1.95 | -0.40 |
| L high before | -2.72 | -2.76 |
| L tone before | -0.71 | -1.86 |
| L sweep before | -2.08 | +0.56 |
| L low after | -4.22 | -2.39 |
| L high after | -1.88 | -2.02 |
| L tone after | -2.08 | +0.56 |
| L sweep after | -2.25 | -0.55 |
| R low before | -2.25 | -0.69 |
| R high before | -3.26 | -0.41 |
| R tone before | -1.71 | -3.11 |
| R sweep before | -1.88 | -1.61 |
| R low after | -3.26 | -1.32 |
| R high after | -1.71 | -3.17 |
| R tone after | -2.48 | -1.75 |
| R sweep after | -1.86 | -0.97 |
| warm0 before | -5.08 | -3.72 |
| warm0 after | -3.18 | -2.59 |
| warm1 before | -3.70 | -2.62 |
| warm1 after | -2.93 | -2.43 |
| warm2 before | -4.74 | -2.26 |
| warm2 after | -2.10 | -1.32 |
| warm3 before | -2.80 | -2.75 |
| warm3 after | -7.12 | -5.62 |
| warm4 before | -3.46 | -2.65 |
| warm4 after | -5.26 | -2.75 |
| idle0 before | -4.38 | -4.03 |
| idle0 after | -4.41 | -3.80 |

</details>

## j713

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/334#issuecomment-7756755241)** · The kernel lease expired in a muted gap following the third long-idle pair. The supervisor reported system sleep without a requested suspend. The right was 8.2 dB stronger in broadband RMS during the 1 kHz segment and 12.8 dB stronger in the tone bin. The earlier run on 26 November also favoured the right by 9.3 dB near 1036 Hz. The sweeps differed by only 0.02 dB. [Wake check](20261216-sgv2-wake.md) also failed in 7 of 7 measured starts after idle ([#417](https://github.com/aurora-silicon/speakerguardd/issues/417)).

The sound duration was at most 26.4 s including signal-file padding. The main test had 4344 engine records, 0 lost and 0 unhealthy polls. Model activity was nonzero on 4 of 4 channels.

The mic measured quiet at -47.38 dBFS RMS, pink at -29.72 dBFS RMS and a peak of -4.04 dBFS across the main test. There were 0 full-scale samples. Left/right sweep RMS was -24.74/-24.72 dBFS. The 315 Hz, 5 kHz and 1 kHz margins were 28.97/32.34, 90.72/91.89 and 32.75/45.53 dB respectively. Estimated 1 kHz THD was 0.651/0.198%. Higher harmonics at 315 Hz measured -56.42, -58.55 dBc. The 1 kHz fundamentals were -50.66/-37.88 dBFS. The harmonic sums were +3.00/+5.44 dB above the same bins in quiet. Values near zero indicate noise-limited distortion estimates.

| Sweep response in dB | 125 Hz | 250 | 500 | 1k | 2k | 4k | 8k | 14k |
|---|---|---|---|---|---|---|---|---|
| L | -6 | 1.5 | 4.2 | 0 | 15.8 | 14.5 | 14.4 | 8.8 |
| R | -4 | 6.7 | 3.8 | 0 | 16.1 | 18.5 | 15 | 8.9 |

Warm · idle · long idle median/worst milliseconds (count) were 209.9/223.2 (5) · 244.3/268.3 (4) · 255.0/290.9 (3). Call to grant minimum, median and maximum were 71.4, 101.3, 111.7 ms. Reported wake holds were 17.8, 71, 71 ms in the same order.

<details><summary>50 ms transition measurements relative to quiet</summary>

| Event | Peak change (dB) | RMS change (dB) |
|---|---|---|
| start quiet | -0.87 | -0.75 |
| end quiet | -0.09 | -0.31 |
| start mid | +0.96 | -0.48 |
| end mid | -0.11 | -0.02 |
| start control | -1.19 | -0.69 |
| event down | +1.21 | -0.28 |
| event up | +1.43 | +0.73 |
| event mute | -1.64 | -0.08 |
| event unmute | +0.24 | -0.39 |
| end control | -0.73 | -0.78 |
| start test | -0.22 | -0.85 |
| end test | -0.71 | -0.09 |
| L low before | -0.42 | -1.50 |
| L high before | -0.85 | -1.38 |
| L tone before | -0.87 | -0.56 |
| L sweep before | -0.59 | -1.76 |
| L low after | -0.85 | -1.23 |
| L high after | -0.87 | -1.20 |
| L tone after | -0.59 | -1.07 |
| L sweep after | -1.87 | -1.81 |
| R low before | -0.77 | -1.82 |
| R high before | -1.02 | -1.59 |
| R tone before | -3.26 | -2.39 |
| R sweep before | -0.83 | -1.76 |
| R low after | -1.02 | -0.70 |
| R high after | -0.69 | -1.77 |
| R tone after | -1.98 | -2.68 |
| R sweep after | -2.44 | -1.88 |
| warm0 before | -3.70 | -3.12 |
| warm0 after | -2.59 | -3.79 |
| warm1 before | -0.71 | -1.35 |
| warm1 after | -1.23 | -1.61 |
| warm2 before | -2.86 | -3.12 |
| warm2 after | -1.76 | -1.26 |
| warm3 before | -0.69 | -1.35 |
| warm3 after | -4.25 | -2.89 |
| warm4 before | -3.56 | -4.46 |
| warm4 after | -2.29 | -2.33 |
| idle0 before | -3.81 | -1.65 |
| idle0 after | -1.78 | -1.91 |
| cold0 before | -0.22 | -0.82 |
| cold0 after | -2.13 | -2.27 |
| idle1 before | -1.34 | -0.08 |
| idle1 after | -0.92 | -1.37 |
| cold1 before | -1.94 | -2.72 |
| cold1 after | -1.21 | -1.49 |
| idle2 before | +0.55 | -0.69 |
| idle2 after | -1.53 | -2.77 |
| cold2 before | +0.98 | -1.14 |
| cold2 after | -3.23 | -2.46 |
| idle3 before | -1.96 | -1.22 |
| idle3 after | -0.63 | -0.91 |

</details>

## j700

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/416)** · The supervisor reported a stale heartbeat at 29 ms after demand fell and the speaker PCM closed following the third pair. No dropout during a tone was established. A separate native GStreamer pause test timed out. The silent pause test completed through the PulseAudio interface of PipeWire. The old Linux tone had insufficient margin for a distortion comparison. [Wake check](20261216-sgv2-wake.md) also failed in 7 of 7 measured starts after idle ([#417](https://github.com/aurora-silicon/speakerguardd/issues/417)).

The sound duration was at most 26.4 s including signal-file padding. The main test had 4615 engine records, 0 lost and 0 unhealthy polls. Model activity was nonzero on 2 of 2 channels.

The mic measured quiet at -52.17 dBFS RMS, pink at -40.63 dBFS RMS and a peak of -15.80 dBFS across the main test. There were 0 full-scale samples. Left/right sweep RMS was -36.04/-36.30 dBFS. The 315 Hz, 5 kHz and 1 kHz margins were 23.33/27.12, 81.34/80.41 and 55.87/53.62 dB respectively. Estimated 1 kHz THD was 0.067/0.200%. Higher harmonics at 315 Hz measured -53.86, -55.92 dBc. The 1 kHz fundamentals were -35.54/-37.79 dBFS. The harmonic sums were +6.40/+13.65 dB above the same bins in quiet. Values near zero indicate noise-limited distortion estimates.

| Sweep response in dB | 125 Hz | 250 | 500 | 1k | 2k | 4k | 8k | 14k |
|---|---|---|---|---|---|---|---|---|
| L | -17.2 | -5.7 | -2.5 | 0 | -9 | -0.3 | -9.8 | -12.5 |
| R | -9.4 | -1.3 | 5.8 | 0 | 0.3 | 4.3 | -6.2 | -3.8 |

Warm · idle · long idle median/worst milliseconds (count) were 193.2/209.9 (5) · 379.6/397.7 (4) · 420.1/422.7 (3). Call to grant minimum, median and maximum were 78.7, 88.4, 92.7 ms. Reported wake holds were 20.3, 30.9, 30.9 ms in the same order.

<details><summary>50 ms transition measurements relative to quiet</summary>

| Event | Peak change (dB) | RMS change (dB) |
|---|---|---|
| start quiet | -0.34 | +0.78 |
| end quiet | -0.99 | -0.07 |
| start mid | -2.45 | -0.54 |
| end mid | -1.43 | +0.17 |
| start control | -0.34 | +0.44 |
| event down | -2.38 | -0.38 |
| event up | -1.49 | -0.17 |
| event mute | +0.56 | +0.78 |
| event unmute | -0.57 | -0.38 |
| end control | -0.34 | -0.22 |
| start test | -1.66 | -0.07 |
| end test | -2.45 | -0.92 |
| open | +2.47 | +1.34 |
| pause | -0.30 | +1.39 |
| resume | -0.10 | +0.68 |
| close | +0.33 | +0.71 |
| L low before | -2.75 | -0.55 |
| L high before | -0.99 | -0.02 |
| L tone before | -3.45 | -1.17 |
| L sweep before | -2.79 | -1.50 |
| L low after | -0.99 | +0.02 |
| L high after | -4.00 | -1.68 |
| L tone after | -2.60 | +0.37 |
| L sweep after | -0.89 | -1.29 |
| R low before | -4.58 | -2.19 |
| R high before | -1.30 | -0.86 |
| R tone before | -3.33 | -1.84 |
| R sweep before | -2.38 | -0.54 |
| R low after | -1.30 | -0.86 |
| R high after | -3.33 | -1.84 |
| R tone after | -2.79 | -1.36 |
| R sweep after | -1.36 | +0.18 |
| warm0 before | -4.36 | -1.47 |
| warm0 after | -4.09 | -1.64 |
| warm1 before | -5.62 | -2.89 |
| warm1 after | -4.00 | -2.60 |
| warm2 before | -4.40 | -2.93 |
| warm2 after | -1.82 | -1.31 |
| warm3 before | -4.92 | -2.88 |
| warm3 after | -3.17 | -2.25 |
| warm4 before | -3.13 | -1.78 |
| warm4 after | -1.82 | -0.46 |
| idle0 before | -5.06 | -2.86 |
| idle0 after | -3.21 | -0.65 |
| cold0 before | -3.29 | -1.15 |
| cold0 after | -4.63 | -2.91 |
| idle1 before | -3.37 | -1.54 |
| idle1 after | -2.82 | -1.88 |
| cold1 before | -2.86 | -1.78 |
| cold1 after | -5.11 | -3.57 |
| idle2 before | -3.66 | -1.45 |
| idle2 after | -3.70 | -2.43 |
| cold2 before | -1.76 | -0.59 |
| cold2 after | -3.54 | -1.43 |
| idle3 before | -4.92 | -1.88 |
| idle3 after | -2.31 | -1.18 |

</details>

## k114s

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc44.aarch64

**[FAIL](https://github.com/aurora-silicon/speakerguardd/issues/380#issuecomment-7756383379)** · The verifier recorded eight sense and two speaker xruns. The supervisor withdrew protection with a stale 79 ms heartbeat. No audible playback.
