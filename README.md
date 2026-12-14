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
| [M1](Series/M1.md) | 11 | `██░░░░░░░░` 23% | 146 | 15 | 4 | 466 | 7 |
| [M2](Series/M2.md) | 12 | `█░░░░░░░░░` 12% | 90 | 10 | 3 | 618 | 2 |
| [M3](Series/M3.md) | 12 | `██░░░░░░░░` 24% | 191 | 54 | 17 | 531 | 0 |
| [M4](Series/M4.md) | 12 | `███░░░░░░░` 25% | 197 | 20 | 5 | 563 | 1 |
| [M5](Series/M5.md) | 14 | `██░░░░░░░░` 19% | 194 | 33 | 7 | 791 | 0 |
| [M6](Series/M6.md) | 3 | `██░░░░░░░░` 17% | 34 | 9 | 0 | 156 | 0 |
| [A18 Pro](Series/A18-Pro.md) | 1 | `█████████░` 89% | 50 | 1 | 1 | 4 | 0 |
| [DTK](Series/DTK.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 0 | 0 |
| **All** | 66 | `██░░░░░░░░` 21% | 902 | 142 | 37 | 3129 | 10 |

## Platform tracker

| Platform | Macs | Progress | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|
| [MacBook Air](Platform/MacBook-Air.md) | 9 | `████░░░░░░` 45% | 255 | 35 | 3 | 277 | 0 |
| [MacBook Pro](Platform/MacBook-Pro.md) | 32 | `██░░░░░░░░` 17% | 395 | 87 | 31 | 1785 | 7 |
| [MacBook Neo](Platform/MacBook-Neo.md) | 1 | `█████████░` 89% | 50 | 1 | 1 | 4 | 0 |
| [iMac](Platform/iMac.md) | 7 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 399 | 0 |
| [Mac mini](Platform/Mac-mini.md) | 7 | `████░░░░░░` 36% | 137 | 13 | 2 | 229 | 3 |
| [Mac Studio](Platform/Mac-Studio.md) | 8 | `█░░░░░░░░░` 14% | 65 | 6 | 0 | 380 | 0 |
| [Mac Pro](Platform/Mac-Pro.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 55 | 0 |
| [Other](Platform/Other.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 0 | 0 |

Progress = working cells / applicable cells. ✅ working · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

Update with `tools/hv set <board> <feature> <state> --evidence URL` (see [CONTRIBUTING.md](CONTRIBUTING.md)). Every change is a commit, so `git log -p status/<board>.yml` shows the history.
