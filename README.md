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
| [M1](Series/M1.md) | 11 | `███░░░░░░░` 29% | 0/631 | 185 | 29 | 2 | 415 | 7 |
| [M2](Series/M2.md) | 12 | `█░░░░░░░░░` 12% | 0/721 | 87 | 16 | 2 | 616 | 2 |
| [M3](Series/M3.md) | 12 | `██░░░░░░░░` 25% | 0/793 | 196 | 59 | 13 | 525 | 0 |
| [M4](Series/M4.md) | 12 | `███░░░░░░░` 34% | 0/785 | 264 | 37 | 4 | 480 | 1 |
| [M5](Series/M5.md) | 14 | `███░░░░░░░` 26% | 0/1025 | 268 | 35 | 10 | 712 | 0 |
| [M6](Series/M6.md) | 3 | `██░░░░░░░░` 22% | 0/199 | 43 | 4 | 2 | 150 | 0 |
| [A18 Pro](Series/A18-Pro.md) | 1 | `█████████░` 86% | 0/56 | 48 | 5 | 1 | 2 | 0 |
| [DTK](Series/DTK.md) | 1 | `░░░░░░░░░░` 0% | 0/0 | 0 | 0 | 0 | 0 | 0 |
| **All** | 66 | `███░░░░░░░` 26% | 0/4210 | 1091 | 185 | 34 | 2900 | 10 |

## Platform tracker

| Platform | Macs | Progress | On pin | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|---|
| [MacBook Air](Platform/MacBook-Air.md) | 9 | `█████░░░░░` 49% | 0/570 | 278 | 40 | 3 | 249 | 0 |
| [MacBook Pro](Platform/MacBook-Pro.md) | 32 | `██░░░░░░░░` 23% | 0/2298 | 537 | 123 | 26 | 1612 | 7 |
| [MacBook Neo](Platform/MacBook-Neo.md) | 1 | `█████████░` 86% | 0/56 | 48 | 5 | 1 | 2 | 0 |
| [iMac](Platform/iMac.md) | 7 | `░░░░░░░░░░` 0% | 0/399 | 0 | 0 | 0 | 399 | 0 |
| [Mac mini](Platform/Mac-mini.md) | 7 | `████░░░░░░` 43% | 0/381 | 163 | 11 | 4 | 203 | 3 |
| [Mac Studio](Platform/Mac-Studio.md) | 8 | `█░░░░░░░░░` 14% | 0/451 | 65 | 6 | 0 | 380 | 0 |
| [Mac Pro](Platform/Mac-Pro.md) | 1 | `░░░░░░░░░░` 0% | 0/55 | 0 | 0 | 0 | 55 | 0 |
| [Other](Platform/Other.md) | 1 | `░░░░░░░░░░` 0% | 0/0 | 0 | 0 | 0 | 0 | 0 |

Progress = working cells / applicable cells. On pin = working cells matching the target kernel + Aura pin in `pin.yml`. ✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

Update with `tools/hv set <board> <feature> <state> --evidence URL` (see [CONTRIBUTING.md](CONTRIBUTING.md)). Every change is a commit, so `git log -p status/<board>.yml` shows the history.
