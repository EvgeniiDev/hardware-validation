# J713 reads all 111 SMC inputs with the Linux #6065 device tree

On 14 December 2026 the M4 MacBook Air booted the device tree from [Linux #6065](https://github.com/aurora-silicon/linux/pull/6065) at `4c7ec78e0f080231ef18a2d8bc963cb72929951b` twice. Both guarded trials used the same image, Aura `dev-048369eb64c8` and the promoted EDGE kernel `7.3.0-735485e60c8c-49092825627.1-aurora-edge`. The candidate changes only the J713 device tree. The saved configuration keeps its existing SMC grade.

## Selection and readback

A live sweep sampled 132 power, voltage and current keys across two idle samples, CPU load, GPU load and settling. Applying the selection criteria to the five samples reproduced all 85 additions. Every selected key matched a unique node, case-sensitive key ID and label in the [source](https://github.com/aurora-silicon/linux/blob/4c7ec78e0f080231ef18a2d8bc963cb72929951b/arch/arm64/boot/dts/apple/t8132-j713-hwmon-rails.dtsi) and compiled tree. The recorded DTB occurs once in the trial image at byte offset 4194304.

| Input | Added | Readable in trial | Readable in repeat |
| --- | ---: | ---: | ---: |
| Power | 28 | 31 | 31 |
| Voltage | 35 | 37 | 37 |
| Current | 22 | 24 | 24 |
| Temperature | 0 | 19 | 19 |
| Total | 85 | 111 | 111 |

All 111 inputs were readable at idle, under ten-core CPU load, under Borealis GPU load and again after the freeze and memory suspend sequence. The trial reported zero SMC errors. The battery, SoC and PMP thermal zones were present, with all 15 SoC temperature keys detected.

| Sample | Idle | CPU | GPU |
| --- | ---: | ---: | ---: |
| PMU PP0b (µW) | 41,596 | 7,666,051 | 70,378 |
| PMU PP1b (µW) | 11 | 39 | 6,444,577 |
| PMU VP1b (mV) | 0 | 1 | 962 |
| PMU IP1b (mA) | 21 | 22 | 6,710 |

The repeat counted zero read errors, including one voltage and three current inputs returning zero. It logged zero SMC errors, oopses or DART faults and one AOP voice-trigger state read error. Both boots returned to the saved image with boot success set, an empty next entry, SELinux enforcing and zero failed units.

## Capture references

SHA-256 prefixes under `traces/power/20261214-j713-hwmon-rails/` are `b50b47cf730cdbe7` for the sweep, `37dac873a98f6476` for the DTB, `c269de10af7f4dca` for the image, `20db0d7efba242b4` for the trial and `9c46e20c7cac8fb2` for the return. Under `traces/kernel/20261214-gx-rows-dt6065/` the repeat rail log has prefix `8005fa329bee16b8` and the matching J713 before and after records have prefix `197d823ca9feea39`.
