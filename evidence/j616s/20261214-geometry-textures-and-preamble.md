# J616s · packed dot products, indirect geometry, texture queries and spills

The contributor tested four separate Mesa heads against `45ec2bd35` on M4 Pro G17P with Linux `7.3.0-m4.282`. Each report records zero GPU recoveries. These results describe the tested workloads only. There was no independent hardware rerun or grade change.

| Mesa revision | Reported Vulkan comparison | Other measured results |
| --- | --- | --- |
| [2621](https://github.com/aurora-silicon/mesa/pull/2621) `88b105f47b16` | All 1,392 packed dot cases passed | All six forms matched the compute reference over 1,048,576 inputs. XeFG frame generation fell from 15.5 to 13.3 ms at 1080p and 15.3 to 12.5 ms at 1440p. |
| [2622](https://github.com/aurora-silicon/mesa/pull/2622) `459b06c3d5b3` | 87,161 geometry, tessellation, compute and copy cases unchanged | Indirect geometry median over 100 iterations fell from 1,033.2 to 89.4 µs for 180 three-vertex draws and from 876.2 to 83.4 µs for mixed zero counts. CPU readback found no mismatches. |
| [2623](https://github.com/aurora-silicon/mesa/pull/2623) `ab10236808db` | 17,545 passes and 471 unsupported across 18,016 robustness, texture and SSBO cases, unchanged | The paired Gallium texture, GLES, UBO and PBO results matched the baseline. The separate offline shader corpus combined other optimizations. |
| [2624](https://github.com/aurora-silicon/mesa/pull/2624) `f432d7fa5a4e` | 16,023 focused, robustness, subgroup, ray query and SSBO cases unchanged | Wide preamble loop time fell from 103.46 to 10.13 ms. Over ten buckets of a 60-second 1080p workload, throughput rose from 11.60 to 12.50 fps and GPU time fell from 53.6 to 46.5 ms. |

All four reports include three successful texture probes and 392 successful GLES 3 cases. The workload reports do not exercise failed host allocation in the indirect setup queue or establish that the maximum fragment preamble leaves space for the blend epilog.
