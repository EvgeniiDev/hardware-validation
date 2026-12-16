# Aurora hardware validation board

Live status of every feature on every Mac, written by the team's agents and people as rows run.

## Quick links

Series: [M1](Series/M1.md) · [M2](Series/M2.md) · [M3](Series/M3.md) · [M4](Series/M4.md) · [M5](Series/M5.md) · [M6](Series/M6.md) · [A18 Pro](Series/A18-Pro.md) · [DTK](Series/DTK.md)

Platform: [MacBook Air](Platform/MacBook-Air.md) · [MacBook Pro](Platform/MacBook-Pro.md) · [MacBook Neo](Platform/MacBook-Neo.md) · [iMac](Platform/iMac.md) · [Mac mini](Platform/Mac-mini.md) · [Mac Studio](Platform/Mac-Studio.md) · [Mac Pro](Platform/Mac-Pro.md) · [Other](Platform/Other.md)

Hardware: [Chips](Chips.md) · [GPUs](GPUs.md) · [Boards](Boards/README.md) (every Mac: chip, GPU, display, ports, validation)

[All features](Features.md) · [How to update](CONTRIBUTING.md)

## Series tracker

| Series | Macs | Progress | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|
| [M1](Series/M1.md) | 11 | `███░░░░░░░` 25% | 158 | 13 | 3 | 457 | 7 |
| [M2](Series/M2.md) | 12 | `█░░░░░░░░░` 12% | 89 | 13 | 3 | 616 | 2 |
| [M3](Series/M3.md) | 12 | `██░░░░░░░░` 24% | 192 | 56 | 14 | 531 | 0 |
| [M4](Series/M4.md) | 12 | `███░░░░░░░` 34% | 265 | 31 | 5 | 484 | 1 |
| [M5](Series/M5.md) | 14 | `██░░░░░░░░` 20% | 203 | 30 | 5 | 787 | 0 |
| [M6](Series/M6.md) | 3 | `██░░░░░░░░` 20% | 40 | 4 | 0 | 155 | 0 |
| [A18 Pro](Series/A18-Pro.md) | 1 | `█████████░` 88% | 49 | 3 | 1 | 3 | 0 |
| [DTK](Series/DTK.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 0 | 0 |
| **All** | 66 | `██░░░░░░░░` 24% | 996 | 150 | 31 | 3033 | 10 |

## Platform tracker

| Platform | Macs | Progress | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|
| [MacBook Air](Platform/MacBook-Air.md) | 9 | `█████░░░░░` 46% | 263 | 33 | 3 | 271 | 0 |
| [MacBook Pro](Platform/MacBook-Pro.md) | 32 | `██░░░░░░░░` 20% | 467 | 100 | 25 | 1706 | 7 |
| [MacBook Neo](Platform/MacBook-Neo.md) | 1 | `█████████░` 88% | 49 | 3 | 1 | 3 | 0 |
| [iMac](Platform/iMac.md) | 7 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 399 | 0 |
| [Mac mini](Platform/Mac-mini.md) | 7 | `████░░░░░░` 40% | 152 | 8 | 2 | 219 | 3 |
| [Mac Studio](Platform/Mac-Studio.md) | 8 | `█░░░░░░░░░` 14% | 65 | 6 | 0 | 380 | 0 |
| [Mac Pro](Platform/Mac-Pro.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 55 | 0 |
| [Other](Platform/Other.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 0 | 0 |

Progress = working cells / applicable cells. ✅ working · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

Update with `tools/hv set <board> <feature> <state> --evidence URL` (see [CONTRIBUTING.md](CONTRIBUTING.md)). Every change is a commit, so `git log -p status/<board>.yml` shows the history.
