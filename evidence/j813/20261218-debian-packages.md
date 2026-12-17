# J813 Debian package verification

The linked reports cover the 13-inch M5 MacBook Air running Debian Aurora. Each report records a pass for the package checks described below. The tests used different software combinations. Feature ratings and release pins remain unchanged.

| Report | Tested Debian commit | Observations and limits |
| --- | --- | --- |
| [#164](https://github.com/aurora-silicon/debian-aurora/pull/164#issuecomment-7807294290) | `4e97231903c7` | U-Boot 2026.07.aurora15-1 built. A dry run refused installation on kernel package 7.3.0-10 as intended. A one-shot boot of the packaged binary reached Linux. The old kernel timed out on HID report `0x95`, so this does not establish keyboard operation on that pairing. |
| [#170](https://github.com/aurora-silicon/debian-aurora/pull/170#issuecomment-7807235527) | `72fe56fbf6b2` | The aurora-bless 0.4.4.aurora7-5 upgrade succeeded. Wi-Fi sync changed the imported macOS profile priority to −10 and preserved the Linux profile. No units failed. |
| [#174](https://github.com/aurora-silicon/debian-aurora/pull/174#issuecomment-7809147163) | `bbaa09c9c565` | The signed APFS module loaded on demand under integrity lockdown. Read-only mounts succeeded before and after two deep sleeps. The module was absent at boot. |
| [#175](https://github.com/aurora-silicon/debian-aurora/pull/175#issuecomment-7808526543) | `e70cad4ee660` | The update from b21.3 to b21.4 booted once as a trial and committed. A subsequent boot used the committed Stage 2 and both deep sleeps passed. |
| [#176](https://github.com/aurora-silicon/debian-aurora/pull/176#issuecomment-7809822255) | `c719bd709c5b` | Track A used kernel `c8ac7b98` with Aura b21.4. Both SEP devices were present and two deep sleeps passed. Track B paired this kernel with #178 below and also passed two deep sleeps. The tester used an unencrypted Debian install. The available sleep modes were `freeze mem`. Hibernation was untested. |
| [#177](https://github.com/aurora-silicon/debian-aurora/pull/177#issuecomment-7807208767) | `86f04d8fc4b9` | The speaker protection and upgrade packages installed together. Five silent 512-frame playback cycles each obtained protection and released it on idle without stale heartbeats or faults. This tests stream handling only. |
| [#178](https://github.com/aurora-silicon/debian-aurora/pull/178#issuecomment-7809822819) | `9c25df66a04a` | Track B used the same kernel as #176 and Stage 2 `1.0.0b22.1-ga20f8350`. The trial committed, SEP handoff attached, and both PNON_RO and OSKA_DAK quotes passed before and after two deep sleeps. These are the same paired cycles reported in #176. |
| [#180](https://github.com/aurora-silicon/debian-aurora/pull/180#issuecomment-7809221346) | `1335d0b7e8d1` | All four packages built. The tester installed three, checked the root helper in the initrd against upstream, and rebooted with no failed units. All 20 handoff tests passed on arm64. |
| [#181](https://github.com/aurora-silicon/debian-aurora/pull/181#issuecomment-7812061643) | `3d5605ef5d49` | All 152 tests passed. After the 0.3-6 to 0.3-9 upgrade the installed converters skipped AppleDouble and Finder metadata. The firmware service succeeded after reboot and Wi-Fi and Bluetooth were active. |

The [SEP identity mirror report](20261218-debian182.md) covers the separate 1.30 package upgrade.
