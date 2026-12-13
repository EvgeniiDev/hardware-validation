# ESP Stage 2 regression boots for Aura 830–834

These guarded one-shot trials used EDGE `7.3.0-735485e60c8c-49092825627.1-aurora-edge` and the existing U-Boot and DTB payloads. Each run tested a different SoC from the firmware change under review. None qualifies the target GPU firmware or changes a grade.

Each row identifies the PR head associated with the CI artifact. The archive digests matched GitHub. Replacing the saved image’s 4 MiB Aura prefix with that build’s `aura.bin` reproduced each logged candidate SHA-256. The table gives 12-digit prefixes. Each listed boot returned 43 feature checks with zero handoff errors, oopses or DART faults. Cube denotes three successful 300-frame vkcube runs. Numbers are three glmark2 scores.

| PR | CI head | Aura SHA-256 | Board, candidate SHA-256 and GPU smoke |
| --- | --- | --- | --- |
| [830](https://github.com/aurora-silicon/aura/pull/830#issuecomment-7673667743) | [09c55299bdcf](https://github.com/aurora-silicon/aura/actions/runs/49086922938) | `be279298f934` | J473 `13d723fb6cb3` cube · J616s `54e18ddc0438` 23405 / 23249 / 23245 |
| [831 earlier](https://github.com/aurora-silicon/aura/pull/831#issuecomment-7673562939) | [5259b709d20d](https://github.com/aurora-silicon/aura/actions/runs/49114578640) | `e5d4e0b02085` | J615 `6696440beb59` 10990 / 10888 / 10934 · J616s `4ee69654975e` 23349 / 23447 / 23416 |
| [831 rerun](https://github.com/aurora-silicon/aura/pull/831#issuecomment-7675534703) | [4694102ee349](https://github.com/aurora-silicon/aura/actions/runs/49120522248) | `d0cf9f14afa0` | J615 `7fa5555dceeb` 10853 / 10939 / 10906 · J616s `09484f472ed3` 23284 / 23389 / 23267 |
| [832 earlier](https://github.com/aurora-silicon/aura/pull/832) | [227e3b4dbe34](https://github.com/aurora-silicon/aura/actions/runs/49119803342) | `345543a90621` | J473 `6214b116dda1` cube · J713 `218a7e67e8ec` cube |
| [833](https://github.com/aurora-silicon/aura/pull/833#issuecomment-7675383195) | [8a6492ededd1](https://github.com/aurora-silicon/aura/actions/runs/49119802810) | `34554f8ba1be` | J473 `08db5bf09755` cube · J615 `99f31f969d1d` 10857 / 10913 / 10978 |
| [834](https://github.com/aurora-silicon/aura/pull/834#issuecomment-7674200989) | [9635e6c7788f](https://github.com/aurora-silicon/aura/actions/runs/49116364532) | `0cad0e508477` | J473 `da583cb2bcd5` cube · J713 `da13536bb4ba` cube |

## Trial boundaries

The recorded before and after snapshots matched byte for byte except for J473 on 832. Its `boot_success` flag went from 0 to 1. The saved entry and image hashes matched, the trial marker was absent and the restored system reported zero failed units. Three other attempts were refused before arming during installation activity, on J713 for 832 and 833 and J615 for 834. They are excluded from the boot counts.

The later 831 regression tests do not cover landed merge `34a4a24dbbea` or the [J316s GPU and encoder pairing](../j316s/20261214-g13x-ave-trials.md). The tested 832 payload predates `27a7dd91323a`.
