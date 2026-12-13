# J616s · G17P compute recovery on two test kernels

The three reports describe backports on an M4 Pro with system firmware 25G83. They share one workload interval on 13 December 2026. Only the host and emulated tests are tied to the PR heads. Exact-head hardware validation remains open for all three.

| Source | Pull request head | Reported backport | Kernel |
| --- | --- | --- | --- |
| [Linux 6056 · work-state slots](https://github.com/aurora-silicon/linux/pull/6056) | `beff0b1d0da1` | `3c26831d5606` | `7.3.0-m4.287` |
| [Linux 6057 · compute queue pool lifetime](https://github.com/aurora-silicon/linux/pull/6057) | `dc20e6bb834c` | `2406947cf3c0` | `7.3.0-m4.287` |
| [Linux 6058 · context cleanup after owner exit](https://github.com/aurora-silicon/linux/pull/6058) | `c1239c56a7c7` | `c024a3516355` | `7.3.0-m4.285` |

## Workloads on m4.287

The contributor reports four compute recoveries during gaming and Borealis validation between 09:41 and 12:25 UTC. All seven work-list dumps retained the oldest linked node, including a workload with 1,223 late kicks. Initializations of still-linked nodes fell from 19 on the preceding boot to zero. There were no reported pool stalls, timeouts, broken lists or firmware crashes. The context cleanup change also ran during this interval. These are four recoveries across the shared workload.

## Context shutdown on m4.285

At 06:28 UTC the contributor tested a fault followed by owner exit, with 31 queued compute submissions and an independent client. The affected context was stopped 250 ms after its own restart resumed. Acknowledgment took 74 microseconds. No commands remained at the next restart. The other client returned zero and the firmware stayed up.

These are contributor observations. No independent rerun, equivalence claim or feature grade change is implied.
