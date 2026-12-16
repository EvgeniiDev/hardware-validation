# Speaker balance and driver groups, 16 December 2026

Supplement to the [saved playback checks](20261216-sgv2-speaker-pass.md). Kernel 07adaadd88ab, Aura dev-8785b07e4bf4, firmware 27.2, speakerguardd v2 0.75 b9a33b4ca07f. The same 50% trials supplied all current measurements. No status changes.

The J616s sweep difference was +10.09 dB at the mic and +0.52 dB in modeled power. On J713 the 1 kHz difference was −12.78 dB at the mic and −0.12 dB in modeled power. The model shows activity on the expected sides. It cannot establish the acoustic output of each driver. The speaker, chassis, room and microphone path remain possible contributors to the differences.

## Left minus right

Each cell shows **model / mic** in dB. Positive favors left. Tones use the same quiet reference on each side and a ±6 Hz measurement band. Sweep mic figures use broadband RMS. The model compares mean power in the addressed woofer group at 315 Hz and tweeter group at 5 kHz on split systems. It sums the addressed side at 1 kHz and across the sweep. The pink column compares only modeled power, with identical noise on both sides simultaneously.

| Mac | 315 Hz | 5 kHz | 1 kHz | Sweep | Pink model |
|---|---:|---:|---:|---:|---:|
| j616s | +1.97 / +14.21 | +1.04 / +21.05 | +0.58 / +12.54 | +0.52 / +10.09 | 0.00 |
| j713 | +0.19 / -3.37 | +1.22 / -1.17 | -0.12 / -12.78 | +0.58 / -0.02 | +0.15 |
| j700 | -0.04 / -3.79 | -0.04 / +0.93 | -0.04 / +2.25 | -0.04 / +0.27 | -0.04 |
| j473 | -0.01 / — | 0.00 / +0.97 | 0.00 / -0.33 | 0.00 / -0.29 | — |

J473 compares two inputs on a single mono output. Its 315 Hz microphone margin was below 6 dB on both inputs. The adjacent J616s recorded with its speakers muted. J700 is a full-range pair.

## Channel identification

Figures below compare the modeled power on the addressed channel with its opposite counterpart **during the same input**. Each pair gives left-only then right-only in dB. The two J616s woofer pairs gave identical modeled results. Fresh sense observations provide a separate check.

| Mac and group | Identifier | Addressed over opposite |
|---|---|---:|
| j616s each woofer pair | 315 Hz | 28.11 / 28.12 |
| j616s tweeter pair | 5 kHz | 12.13 / 12.13 |
| j713 woofer pair | 315 Hz | 10.22 / 10.56 |
| j713 tweeter pair | 5 kHz | 11.35 / 11.17 |
| j700 full range | 315 Hz | 18.84 / 18.69 |
| j700 full range | 5 kHz | 12.70 / 12.77 |
| j316s each woofer pair | 315 Hz | 28.15 / — |
| j316s tweeter pair | 5 kHz | 12.13 / — |

* J616s had three distinct fresh, positive voltage/current mean-square pairs on each left woofer during the left sweep and on each right woofer during the right sweep. The opposite pair had none in those respective windows. The tweeter channels had no fresh sense readings. These are pilot-window diagnostics. They cannot measure absolute driver loudness.
* J316s completed the three left identifiers before stopping during the first sweep. During the partial sweep each left woofer had two distinct fresh pairs and each right woofer had one. There was no right-input trial or usable mic capture. Nonzero model activity on all six channels does not establish six independently audible drivers.
* J413, J615 and K114s stopped before audible identifiers. They have no channel result here.

## J713 sweep history

The 26 November Air checks used separate eight-second 60 Hz–2 kHz and 2–16 kHz sweeps per side. The December checks used a single four-second 100 Hz–16 kHz sweep per side. We compared the **left-minus-right mic response** in the same one-sixth-octave bands. Different gain, sweep speed, microphone processing and placement limit the comparison. Three dB is a descriptive interval only.

| Earlier slider | Usable bands | Within 3 dB of December | Median absolute difference | Largest difference |
|---|---:|---:|---:|---:|
| 30% | 20 | 11 | 2.72 dB | 11.01 dB at 1600 Hz |
| 60% | 21 | 13 | 2.33 dB | 12.82 dB at 500 Hz |
| 100% | 21 | 11 | 2.48 dB | 11.28 dB at 1600 Hz |

At the nearest earlier setting, 60%, the 1 kHz band favored the right by 2.83 dB compared with 2.93 dB now. The current steady 1 kHz tone favored the right by 12.78 dB. A band average can hide a narrow difference. The historical data do not establish an acceptable model-specific range.

## How to interpret the measurements

* Each saved wiring hash matched a [session fixture](https://github.com/aurora-silicon/speakerguardd/tree/b9a33b4ca07f/packaging/session/fixtures). We sorted the channels by protection-unit index. All examined steps were 512 frames. Tone edges aligned the engine clock to the stimulus. We trimmed 200 ms from both ends of steady tones and included 40 ms on either side of the sweeps and pink noise.
* On J713 and J700 the displayed power retains earlier program material. We subtracted the pre-test idle level and estimated the decay of each channel from the silence after pink noise. We subtracted the predicted residual of the preceding record and normalized the remaining increment. Repeating with each sweep's trailing silence and shifting the analysis windows by ±50 ms kept all three stereo sweep ratios within 0.03 dB of the reported values. These are model estimates only.
* We aligned each recorded sweep by correlation. Thirteen log-spaced 12 ms Hann windows followed the sweep phase in each band, subtracting matched quiet power. Both sides needed at least 6 dB margin at nominal alignment and at ±0.5 ms. The 21 centers ran from 125 Hz to 14 kHz, avoiding the 2 kHz split. The 125 Hz band was excluded at 30%. The maximum change from the alignment check was bounded by 0.32 dB.
