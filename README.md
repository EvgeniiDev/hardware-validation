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
| [M1](Series/M1.md) | 11 | `██░░░░░░░░` 24% | 143 | 18 | 3 | 428 | 7 |
| [M2](Series/M2.md) | 12 | `█░░░░░░░░░` 13% | 90 | 8 | 1 | 579 | 2 |
| [M3](Series/M3.md) | 12 | `███░░░░░░░` 26% | 191 | 53 | 16 | 488 | 0 |
| [M4](Series/M4.md) | 12 | `███░░░░░░░` 26% | 193 | 16 | 2 | 531 | 1 |
| [M5](Series/M5.md) | 14 | `██░░░░░░░░` 19% | 189 | 36 | 5 | 742 | 0 |
| [M6](Series/M6.md) | 3 | `██░░░░░░░░` 17% | 32 | 9 | 0 | 148 | 0 |
| [A18 Pro](Series/A18-Pro.md) | 1 | `█████████░` 94% | 49 | 2 | 0 | 1 | 0 |
| [DTK](Series/DTK.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 0 | 0 |
| **All** | 66 | `██░░░░░░░░` 22% | 887 | 142 | 27 | 2917 | 10 |

## Platform tracker

| Platform | Macs | Progress | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|
| [MacBook Air](Platform/MacBook-Air.md) | 9 | `█████░░░░░` 46% | 248 | 39 | 0 | 247 | 0 |
| [MacBook Pro](Platform/MacBook-Pro.md) | 32 | `██░░░░░░░░` 18% | 391 | 82 | 26 | 1671 | 7 |
| [MacBook Neo](Platform/MacBook-Neo.md) | 1 | `█████████░` 94% | 49 | 2 | 0 | 1 | 0 |
| [iMac](Platform/iMac.md) | 7 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 378 | 0 |
| [Mac mini](Platform/Mac-mini.md) | 7 | `████░░░░░░` 37% | 134 | 13 | 1 | 212 | 3 |
| [Mac Studio](Platform/Mac-Studio.md) | 8 | `██░░░░░░░░` 15% | 65 | 6 | 0 | 356 | 0 |
| [Mac Pro](Platform/Mac-Pro.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 52 | 0 |
| [Other](Platform/Other.md) | 1 | `░░░░░░░░░░` 0% | 0 | 0 | 0 | 0 | 0 |

Progress = working cells / applicable cells. ✅ working · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

Update with `tools/hv set <board> <feature> <state> --evidence URL` (see [CONTRIBUTING.md](CONTRIBUTING.md)). Every change is a commit, so `git log -p status/<board>.yml` shows the history.
