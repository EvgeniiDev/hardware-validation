# J713 and K114s · Borealis Vulkan CTS comparisons

The M4 Air and M5 Pro each ran both variants with isolated Vulkan manifests, shader cache disabled and no reboot. The four paired logs match the candidate and base library hashes below, show zero failed units before and after, and show unchanged kernel log line counts in every run. Counts are per board and per revision.

| PR | Candidate, library SHA-256 | Base, library SHA-256 | Results on each side |
| --- | --- | --- | --- |
| [2174](https://github.com/aurora-silicon/mesa/pull/2174#issuecomment-7675475670) | `dec292ad88be`, `c4fa651dec0c` | `caf5860ff9b9`, `776e3428f3da` | 4 command buffer, 100 robust buffer read and 80 graphics timestamp cases passed, 184 total |
| [2344](https://github.com/aurora-silicon/mesa/pull/2344#issuecomment-7675475966) | `26465ffd0a71`, `ff8130d5088e` | `53d0ae50e045`, `7988abafec9c` | 80 graphics timestamp, 120 transfer timestamp, 2 concurrent query and 100 robust buffer read cases passed, 302 total |

The checks overlap across the two PRs. These results cover the selected tests and do not change any board grades.
