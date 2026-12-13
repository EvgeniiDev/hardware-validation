# Vulkan and Gallium trials on four Macs

These are contributor measurements from the linked PRs, recorded on 14 December 2026. No independent hardware rerun or grade change is implied. Combined runs are listed once, even when two PRs cite them.

## J713 and J716c · Vulkan synchronization and code caching

[Linux 6053](https://github.com/aurora-silicon/linux/pull/6053) reports a J716c M5 Max desktop boot at `6cce18491287` on base `b51d4f0601cc`. The driver bound, Hyprland ran and the system reported zero failed units. [Mesa 2609](https://github.com/aurora-silicon/mesa/pull/2609) identifies the standalone shader heap change at `be8df6d2b95c` by library digest prefix `29b88d70cc00`. The combined library is `39c74defdc0f`.

| Machine | Kernel | dEQP-VK comparison | Cases | Passed | Not supported | Differences |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| J713 M4 | Unspecified | Standalone vs base | 2,081 | 1,080 | Unspecified | 0 |
| J716c M5 Max | Earlier `676b9c1db0b9` | Base, UAPI, standalone and combined | 2,731 | 2,238 | 493 | 0 |
| J716c M5 Max | `6cce18491287` | Base, UAPI and combined | 1,511 | 1,023 | 488 | 0 |

All three comparisons report zero failures, crashes, device losses and GPU errors. The J713 report leaves 1,001 cases unclassified. The Linux report lists 240 of 242 KUnit tests passing. The tested workload does not establish the ordering cases in the [Linux review](https://github.com/aurora-silicon/linux/pull/6053#pullrequestreview-6320603840).

J716c ran Cyberpunk 2077 T2 at 2560 × 1600. On the earlier kernel the base and combined libraries delivered 66.72 vs 67.66 FPS and 67.15 vs 67.67 FPS. On `6cce18491287` the combined library delivered 67.63 FPS over 4,344 frames, minimum 56.51 FPS and p99 18.8 ms. No GPU faults were reported. These runs do not isolate the shader heap's contribution.

## J516s · Minecraft 26.4

The three reports use an M3 Pro G15S B1 with kernel `7.3.0-m9305301a4961`, 1920 × 1080 Fancy, 16 chunks and cutout leaves. All report screenshot checks and zero GPU faults. The heads identify the reviewed revisions. The reports do not specify the tested Mesa commit for each run.

| Mesa PR | Reviewed head | BSL v10.1.9 FPS | Complementary Unbound r5.10.1 FPS |
| --- | --- | ---: | ---: |
| [2610 vertex constant programs](https://github.com/aurora-silicon/mesa/pull/2610) | `a8a567917b05` | 63.72 → 70.68 | 55.35 → 61.02 |
| [2611 inter-context waits](https://github.com/aurora-silicon/mesa/pull/2611) | `cc2af6655f94` | 63.72 → 64.79 | 55.35 → 55.99 |
| [2612 reloads and compression](https://github.com/aurora-silicon/mesa/pull/2612) | `2f6c41b6bdc1` | 63.72 → 65.05 | 55.35 → 56.22 |

The vertex change also took Sodium from 364.33 to 381.00 FPS and vanilla GL from 198.27 to 201.98 FPS. The combined run in 2611 reached 73.70 FPS in BSL, 63.02 in Complementary and 210.12 in vanilla GL. The 2612 report found no visible HDR artifacts. The [wait ordering](https://github.com/aurora-silicon/mesa/pull/2611#pullrequestreview-6320646478) and [partial coverage](https://github.com/aurora-silicon/mesa/pull/2612#pullrequestreview-6320647303) cases remain open.

## J873g · G18G B1 ray tracing

[Mesa 2614](https://github.com/aurora-silicon/mesa/pull/2614) reports software traversal at `bdc41c12bab9` on stock `7.3.0-10-aurora`. Binary groups and capture/replay passed. Vulkan CTS 1.4.7.2 recorded 3,327 passing acceleration structure cases and 135 unsupported. No GPU faults were reported.

| CTS group | Executed passes | Outstanding case |
| --- | ---: | --- |
| Ray query helper invocations | 0/72 | 16-byte target exceeds the reported 8-byte graphics limit |
| Complex control flow | 79/80 | Nested callable exceeds 4 KiB compute scratch |
| Invocation reorder | 55/56 | Nonuniform hit-object array, 160 × 91. Six additional cases unsupported |

The [extension review](https://github.com/aurora-silicon/mesa/pull/2614#pullrequestreview-6320651282) records these failures. Hardware intersection was outside this run.
