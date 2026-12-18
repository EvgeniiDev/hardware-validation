# Aurora hardware validation board

Live status of every feature on every Mac, written by the team's agents and people as rows run.

Target pin (27.2 stable gate — pending kernel pin lock): kernel `TBD` · Aura [`v1.0.0b21.1`](https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1) · firmware `27.2` ([`pin.yml`](pin.yml))

## Quick links

Series: [M1](Series/M1.md) · [M2](Series/M2.md) · [M3](Series/M3.md) · [M4](Series/M4.md) · [M5](Series/M5.md) · [M6](Series/M6.md) · [A18 Pro](Series/A18-Pro.md) · [DTK](Series/DTK.md)

Platform: [MacBook Air](Platform/MacBook-Air.md) · [MacBook Pro](Platform/MacBook-Pro.md) · [MacBook Neo](Platform/MacBook-Neo.md) · [iMac](Platform/iMac.md) · [Mac mini](Platform/Mac-mini.md) · [Mac Studio](Platform/Mac-Studio.md) · [Mac Pro](Platform/Mac-Pro.md) · [Other](Platform/Other.md)

Hardware: [Chips](Chips.md) · [GPUs](GPUs.md) · [Boards](Boards/README.md) (every Mac: chip, GPU, display, ports, validation)

[All features](Features.md) · [How to update](CONTRIBUTING.md)

## Series tracker

| Series | Macs | Progress | On pin | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|---|
| [M1](Series/M1.md) | 11 | `███░░░░░░░` 30% | 0/625 | 190 | 30 | 2 | 403 | 6 |
| [M2](Series/M2.md) | 12 | `█░░░░░░░░░` 13% | 0/713 | 90 | 15 | 1 | 607 | 1 |
| [M3](Series/M3.md) | 12 | `██░░░░░░░░` 25% | 0/792 | 198 | 59 | 13 | 522 | 0 |
| [M4](Series/M4.md) | 12 | `███░░░░░░░` 34% | 0/785 | 270 | 38 | 4 | 473 | 1 |
| [M5](Series/M5.md) | 14 | `███░░░░░░░` 27% | 0/1025 | 280 | 38 | 8 | 699 | 0 |
| [M6](Series/M6.md) | 3 | `██░░░░░░░░` 23% | 0/198 | 46 | 5 | 2 | 145 | 1 |
| [A18 Pro](Series/A18-Pro.md) | 1 | `█████████░` 91% | 0/56 | 51 | 3 | 0 | 2 | 0 |
| [DTK](Series/DTK.md) | 1 | `░░░░░░░░░░` 0% | 0/0 | 0 | 0 | 0 | 0 | 0 |
| **All** | 66 | `███░░░░░░░` 27% | 0/4194 | 1125 | 188 | 30 | 2851 | 9 |

## Platform tracker

| Platform | Macs | Progress | On pin | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|---|
| [MacBook Air](Platform/MacBook-Air.md) | 9 | `█████░░░░░` 53% | 0/570 | 300 | 39 | 3 | 228 | 0 |
| [MacBook Pro](Platform/MacBook-Pro.md) | 32 | `██░░░░░░░░` 24% | 0/2291 | 542 | 124 | 23 | 1602 | 5 |
| [MacBook Neo](Platform/MacBook-Neo.md) | 1 | `█████████░` 91% | 0/56 | 51 | 3 | 0 | 2 | 0 |
| [iMac](Platform/iMac.md) | 7 | `░░░░░░░░░░` 0% | 0/399 | 0 | 0 | 0 | 399 | 0 |
| [Mac mini](Platform/Mac-mini.md) | 7 | `████░░░░░░` 44% | 0/377 | 167 | 16 | 4 | 190 | 4 |
| [Mac Studio](Platform/Mac-Studio.md) | 8 | `█░░░░░░░░░` 15% | 0/447 | 65 | 6 | 0 | 376 | 0 |
| [Mac Pro](Platform/Mac-Pro.md) | 1 | `░░░░░░░░░░` 0% | 0/54 | 0 | 0 | 0 | 54 | 0 |
| [Other](Platform/Other.md) | 1 | `░░░░░░░░░░` 0% | 0/0 | 0 | 0 | 0 | 0 | 0 |

Progress = working cells / applicable cells. On pin = working cells matching the target kernel + Aura pin in `pin.yml`. ✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

Update with `tools/hv set <board> <feature> <state> --evidence URL` (see [CONTRIBUTING.md](CONTRIBUTING.md)). Every change is a commit, so `git log -p status/<board>.yml` shows the history.
