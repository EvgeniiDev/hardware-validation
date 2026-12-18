# J316s saved Vulkan render repeat

18 December 2026 · M1 Pro 16-inch, system firmware 27.2, Fedora 45 saved kernel 7.3.0+ (07adaadd88ab), Aura dev-8785b07e4bf4. The Mac was on AC with no connected display. All five runs completed. Device information before and after each invocation matched Apple M1 Pro G13S C0, Borealis, Mesa e186063e44. The gpubench-vk executable SHA-256 was 9f6eec9c4496201b055dc101e5e03419a5c2d3fb677f157827cbf3743972572a.

Each invocation used `--test render.light --depths 4 --param kind=tri --runs 3` with a 300 ms warmup and 250 ms runs. One second separated invocations. The primary metric is microseconds per submission. Lower is faster.

| Run | Three samples (µs) | Median (µs) | GPU median (µs) |
|---|---|---:|---:|
| 1 | 425.89, 440.92, 444.05 | 440.92 | 82.46 |
| 2 | 394.32, 374.25, 435.54 | 394.32 | 81.96 |
| 3 | 435.54, 436.30, 426.62 | 435.54 | 82.75 |
| 4 | 438.60, 436.30, 441.70 | 438.60 | 82.96 |
| 5 | 436.30, 438.60, 437.06 | 437.06 | 81.63 |

The median of those five medians was 437.06 µs. The earlier [#6738 post-wake trial](20261218-6738-pcie-deep.md) measured 566.89 µs in one three-sample invocation. Kernel and suspend history differed, and clocks were uncontrolled. These data do not isolate a kernel effect. Desktop frame pacing, cursor planes and macOS performance ratios remain untested here.
