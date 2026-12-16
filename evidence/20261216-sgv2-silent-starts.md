# SGV2 silent startup and built-in microphone checks, 16 December 2026

The installed verifier opened five silent streams per Mac. It checked kernel support, speaker wiring, voicing and graph startup. Each row describes the saved system at test time. All speaker volume and mute settings stayed unchanged.

No audible samples were played. The upgrade dry run on systems with a passing graph declined to take the speakers from the active supervisor. These results cannot establish speaker output, balance, response, distortion, switching noise or acoustic latency. A successful silent check does not refresh an earlier acoustic verdict.

Microphone levels are ambient, measured at the default input gain in mono at 48 kHz. The floor is median RMS across non-overlapping 50 ms windows. The peak statistic is the 95th percentile of the absolute maxima in those windows. These values include room noise. They do not measure speaker output.

## j413

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

BLOCKED • 0 xruns over 5 silent starts, grant observed, four seconds of zeros, 4 output links.

The built-in `effect_output.j413-mic` supplied 336000 samples. RMS -40.37 dBFS, peak -27.41 dBFS, 0 full-scale samples. The 50 ms floor was -40.44 dBFS and the 95th percentile peak was -29.43 dBFS.

## j473

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

BLOCKED • 0 xruns over 5 silent starts, grant observed, four seconds of zeros, 1 output link.

No built-in microphone. The headphone and headset mic jack controls both read off. No neighbour measurement or active signal sense measurement was made.

## j316s

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

BLOCKED • 0 xruns over 5 silent starts, grant observed.

The kernel refused capture because no display was available for the privacy indicator (−19). No policy change was made.

## j615

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

FAIL • [1 speaker xrun over 5 starts](https://github.com/aurora-silicon/speakerguardd/issues/415).

The built-in `sgv2.mic.j615` supplied 336000 samples. RMS -53.03 dBFS, peak -40.91 dBFS, 0 full-scale samples. The 50 ms floor was -53.09 dBFS and the 95th percentile peak was -42.04 dBFS.

## j616s

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

BLOCKED • 0 xruns over 5 silent starts, grant observed, four seconds of zeros, 6 output links.

The built-in `sgv2.mic.j616` supplied 336000 samples. RMS -49.56 dBFS, peak -36.06 dBFS, 0 full-scale samples. The 50 ms floor was -49.70 dBFS and the 95th percentile peak was -38.60 dBFS.

## j713

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

BLOCKED • 0 xruns over 5 silent starts, grant observed, four seconds of zeros, 4 output links.

The built-in `sgv2.mic.j713` supplied 336000 samples. RMS -47.89 dBFS, peak -35.31 dBFS, 0 full-scale samples. The 50 ms floor was -47.90 dBFS and the 95th percentile peak was -36.72 dBFS.

## j700

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45.aarch64

BLOCKED • 0 xruns over 5 silent starts, grant observed, four seconds of zeros, 2 output links.

The built-in `sgv2.mic.j700` supplied 336000 samples. RMS -52.74 dBFS, peak -40.57 dBFS, 0 full-scale samples. The 50 ms floor was -52.79 dBFS and the 95th percentile peak was -41.71 dBFS.

## k114s

7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd-v2 1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc44.aarch64

FAIL • [8 sense and 2 speaker xruns over 5 starts](https://github.com/aurora-silicon/speakerguardd/issues/380#issuecomment-7756383379). Sense resync, 79 ms stale heartbeat, protection release and one refused start before regrant.

The built-in `alsa_input.platform-sound.RawMics` supplied 336000 samples. RMS -77.81 dBFS, peak -64.29 dBFS, 0 full-scale samples. The 50 ms floor was -77.89 dBFS and the 95th percentile peak was -66.79 dBFS. The greeter exposed the raw HQ array as default. Processed mic quality remains unverified.
