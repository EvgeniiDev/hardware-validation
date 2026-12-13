# Mesa rechecks on J516s, J873g and J700

These are separate contributor reports from 14 December 2026. Each row covers the stated build and workload. Installed-system grades remain unchanged.

## J516s · Gallium reloads

[Mesa #2612](https://github.com/aurora-silicon/mesa/pull/2612#issuecomment-7676849388) at `89831ec8726c89091ad5346ccbe4cb61b1ebf825` ran on G15S B1 and kernel `7.3.0-m9305301a4961`. All 144 GLES3 cases passed with zero new GPU faults. The run covered 108 repeated clears, 3 RGBA8 textures, 7 nearest blits and 26 scissor cases.

## J873g · Vulkan ray tracing

[Mesa #2614](https://github.com/aurora-silicon/mesa/pull/2614#issuecomment-7675840523) at `1cfba51013f96ba4a19c39a5c9730374f3f99383` ran on G18G B1 and kernel `7.3.0-10-aurora`. The 18-group CTS sweep passed all 2,607 executed tests with 147 unsupported, zero GPU faults and no ENOSPC. The helper invocation group passed 72/72, complex control flow passed 80/80 and SER passed 56 with 6 unsupported. The [overlap finding](https://github.com/aurora-silicon/mesa/pull/2614#pullrequestreview-6321275830) remains a source review result.

## J700 · Borealis Vulkan 4× MSAA

[Mesa #2628](https://github.com/aurora-silicon/mesa/pull/2628#issuecomment-7677098203) compared `ad3cac8cb9fbd34ed9986070cc1a15a6870b24c2` with `45ec2bd359cfdda0d07fc019ac32eec384a04a55` on G17P B1, kernel `7.3.0-58.fc44.aurora.aarch64`. All eight primitive-ID cases passed with a 2/2 split on 254/254 diagonal pixels. All 46 supported CTS cases passed, 200 were unsupported and there were no new GPU faults.

Replacement writes were within 0.04% of base on the three invariant grids. Eight additive draws showed the following [remaining regressions](https://github.com/aurora-silicon/mesa/pull/2628#pullrequestreview-6321276074). Measurements are GPU medians across three interleaved rounds at 1920×1088.

| Cell and shader | Base (ms) | Head (ms) | Change |
| --- | ---: | ---: | ---: |
| 8 px, 32 ALU | 8.6053 | 10.6742 | +24.04% |
| 8 px, trivial | 1.8586 | 2.2444 | +20.75% |
| 32 px, 32 ALU | 8.1546 | 8.6665 | +6.28% |

This run did not cover Gallium or the earlier J616s workload.
