# J616s · free list reuse, matrix operations and acceleration structures

These contributor reports cover the M4 Pro G17P. They distinguish the kernel backport from the Mesa revisions. No independent rerun or grade change is implied.

## Compute free lists

[Linux 6059](https://github.com/aurora-silicon/linux/pull/6059) reports backport `10eb12a4a1f9` on `7.3.0-m4.285` and `7.3.0-m4.287` with firmware 25G83 on 13 December 2026 between 05:49 and 12:25 UTC. The free list generation rose monotonically to 44 with up to 14 pool growths and the configuration epoch was restored after growth or vacating a pool. No crashes were reported. This overlaps the [earlier recovery interval](20261214-g17p-recovery-backports.md). The PR head `0254a594411a` has host and emulated results only.

## Mesa on base 45ec2bd35

[2619](https://github.com/aurora-silicon/mesa/pull/2619) at `b1936012bd06` reports no recoveries on `7.3.0-m4.273`. Against the always-F16 comparator, the 4096 × 512 × 4096 half-accumulation matrix time fell from 2.560 to 2.485 ms. The separate F32 chain measured 2.486 ms. Q4_0 prompt processing rose from 512.2 to 527.4 tokens/s. A paired run on `m4.280` gave 515.0 to 529.8 tokens/s and generation was 56.55 to 56.56 tokens/s. The reported compute and focused comparisons had no differences. Three texture probes and all 392 GLES 3 tests passed.

[2620](https://github.com/aurora-silicon/mesa/pull/2620) at `771c09a06609` reports zero recoveries on `7.3.0-m4.279` and `m4.280`. The 44,150 Vulkan cases matched the baseline. All 48 trace checks passed, including compact, clone and reclone fetch paths. The baseline clone control returned incorrect vertices throughout. Median GPU times in microseconds over 100 iterations were as follows.

| Workload | Before | After |
| --- | ---: | ---: |
| Update 36 × 2,500 triangles | 364.0 | 110.2 |
| Update 9 × 10,000 triangles | 386.0 | 158.0 |
| Build 36 × 2,500 triangles | 963.0 | 658.0 |
| Build 144 × 625 triangles | 1,998.0 | 825.0 |
| Build four top-level structures with 1,300 instances each | 186.0 | 157.0 |

The paired Gallium GL checks matched the baseline.
