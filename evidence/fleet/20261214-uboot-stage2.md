# U-Boot one-shot boot checks on 14 December 2026

Ten boots reached Linux on EDGE `7.3.0-735485e60c8c-49092825627.1-aurora-edge` with Aura Stage 2 `dev-048369eb64c8`. The trials replaced the U-Boot payload for one boot at a time. The saved loader was `2026.07-g5c0d5fe1a222`. These checks cover boot and device discovery. They do not establish cache speed, exhaustive RAM coverage or packaged installation.

## Hosted builds

| PR and head | Tested merge | Boards and observations |
| --- | --- | --- |
| [#65](https://github.com/aurora-silicon/u-boot/pull/65#issuecomment-7673901640) `86f043bd24de` | [08d33f21cb3b](https://github.com/aurora-silicon/u-boot/commit/08d33f21cb3ba0b705b440f9059fba6ab5b2c780) | J473 returned in 45 s with the USB 3 hub and flash drive visible. J616s returned in 35 s with PCIe devices and the MTP handoff visible. Both had zero failed units. J616s logged a voice trigger read error. |
| [#90](https://github.com/aurora-silicon/u-boot/pull/90#issuecomment-7674344781) `337f6f844161` | [ab41fc3568ee](https://github.com/aurora-silicon/u-boot/commit/ab41fc3568eef255befeea5bf65676febcd69ced) | J473 returned in 49 s with five USB devices and two DCP service matching errors. The first attempt stayed on the saved loader and is excluded. [J615](https://github.com/aurora-silicon/u-boot/pull/90#issuecomment-7674217549) reported Wi-Fi connected, both DCPs bound, zero failed units and three glmark2 passes. Suspend was skipped. |

For each PR the tested commit has the listed head as its second parent. The hosted archive digests matched GitHub. The Apple M1 `u-boot-nodtb.bin` SHA-256 prefixes matched the trial logs and the reported loader versions matched the merges on J473 and J616s.

- [#65 build](https://github.com/aurora-silicon/u-boot/actions/runs/49095369842) produced `5bd27dafe46c987542e778849628873e62b00c0dcf54db0a691adcb405d9a53d`.
- [#90 build](https://github.com/aurora-silicon/u-boot/actions/runs/48929925785) produced `a39204a01a2c1e4650d3b9efb1835bd6e0eae852f6bf4b25279503b5c0d5a624`.

## Direct builds of the three updated heads

Each pair of measurements lists J473 first and J616s second. Return time measures when the machine was reachable again. The locally built payloads have the versions below. Their digest prefixes match the accompanying trial reports.

| PR | Running U-Boot | SHA-256 prefix | Return time | RAM regions | USB devices | Kernel error count |
| --- | --- | --- | --- | --- | --- | --- |
| [#60](https://github.com/aurora-silicon/u-boot/pull/60#issuecomment-7674525522) | `2026.07-g88152bf82739` | `8e03fe2e427a0598` | 40 / 31 s | 13 / 12 | 7 / 0 | 2 / 1 |
| [#97](https://github.com/aurora-silicon/u-boot/pull/97#issuecomment-7674500795) | `2026.07-ga5130ddb5ed4` | `a47ca3a105997e5b` | 44 / 32 s | 13 / 12 | 7 / 2 | 2 / 1 |
| [#58](https://github.com/aurora-silicon/u-boot/pull/58#issuecomment-7674501093) | `2026.07-g8a7f0d94420a` | `bffbf6ebf6f51fd9` | 44 / 30 s | 13 / 12 | 5 / 0 | 2 / 1 |

All six boots reported enforcing SELinux and zero failed units. The logs contain error counts without the individual messages. USB device counts varied, so these runs do not establish USB parity. Both final restore records show the original image digest, the saved loader version, no trial marker and zero failed units. The [earlier shutdown stall](https://github.com/aurora-silicon/u-boot/pull/58#issuecomment-7674089658) involved a different #58 head.
