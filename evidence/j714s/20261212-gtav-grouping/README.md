# GTA V Enhanced on J714s with grouped compute texel fetches

This is a historical measurement and a compiler trade-off for review.
The [experimental diff](group.patch) groups independent buffer reads with
the same descriptor and shares the format test across three or more reads.
The old on-screen improvement came with reduced residency and increased
spilling. This evidence does not qualify the change for release.

## Physical comparison on 2026-12-11

| Run | Build | Mean FPS | Pass 3 FPS | Direct scanout |
|---|---|---:|---:|---:|
| wbufa1 | public | 81.764760 | 96.315 | 47/48 |
| wbufb1 | grouped | 82.568701 | 97.639 | 47/49 |
| wbufb2 | grouped | 82.341104 | 98.231 | 47/48 |
| wbufa2 | public | 81.416925 | 93.799 | 47/48 |

The two five-pass means averaged 81.590843 and 82.454903 FPS, a gain of
0.864060 FPS (+1.059%). Pair differences were +0.803941 and +0.924179 FPS.
Pass 3 accounts for 66.6% of the overall difference. The last control was
1.26 °C warmer under load than the preceding candidate. Two pairs on one
boot give limited precision. All four runs exited cleanly with no recorded
clamps or GPU faults. Both builds showed the old dark median. That defect
was subsequently addressed in [Mesa #2488](https://github.com/aurora-silicon/mesa/pull/2488).

- The M5 Pro ran Linux 7.3.0-m5-fast build 185 based on 9ee3121648c4.
  This predates the required dependent tiling waits in [Linux #5097](https://github.com/aurora-silicon/linux/pull/5097).
  Keep those waits. These numbers cannot serve as a current 82 FPS result.
- Public Mesa 701e42f73ba9c9e60097855c7075756aeebe71c5 and the same
  source with the diff applied, tree b54b7aa2727d1e35ecd2ade5718d5aab24ddd4a9.
  The experimental binary was built from the indexed tree. It had no separate
  commit. The [summary](abba/summary.json) records the mapped Borealis
  library and runtime hashes, scanout and temperatures.
- On-screen 2560×1440 Very High RT, fullscreen, VSync and frame generation
  off, 3024×1964 built-in panel. Proton 11.0-2e ARM64 with FEX, Wine
  feb2fc2969 window libraries, stock D3D12, VKD3D_CONFIG=dxr, launcher
  quiet after 25 seconds and the same shader cache policy for all four arms.
  Run the built-in benchmark with -benchmark -benchmarkFrameTimes.
  The game executable hash and exact launcher command were not preserved
  per run. The [game settings and raw reports](abba/) are unedited,
  including their original line endings and whitespace.

Run `python3 -IB verify.py` here to check the manifest, scanout, all
50,879 frame records and the equal-weight mean of the five official passes.
The initial screening run outside these four arms is excluded.

## Separate G17S compiler replay on 2026-12-12

Applying the same diff to 4a60de0bb165d830f927bfd3fcdcda988b7545b3
produced tree a615545717db2342571c7cba46ce51e3925ff2e9. The public
and experimental builds passed the AGX compiler and associated ray query,
render packing, partial MRT and synchronization tests. Replaying the same
269 saved compute pipelines through the G17S shim changed [31 results](stats.txt).
The replay does not measure GPU time. The following costs are per program.

| Program | Public | Grouped |
|---|---|---|
| 8d461e188e2f3253 | 103 half-registers, 1024 threads | 111 half-registers, 896 threads |
| 8635053f56444c89 | 12 spill/fill pairs, 36 B scratch | 16 pairs, 48 B |
| 4ae7c72e9dd5767e | 11 pairs, 32 B | 13 pairs, 32 B |
| c21269991a0e36c8 | 15 pairs, 60 B | 7 pairs, 28 B |

A separate single-triple experiment on Mesa 5bbd459626a9 avoided those
resource losses but gained only 0.677% in its own hardware block.
The broad experiment still needs physical timing on a current paired
stack, conformance comparisons and another generation exercising the
shared grouping code before any landing decision.
