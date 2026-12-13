# J314s · deep sleep with the SEP driver bound read-only

A [contributor report on Linux 5923](https://github.com/aurora-silicon/linux/issues/5923#issuecomment-7675503808) covers an eight-core T6000 J314s with the internal panel, OS firmware 13.5, system firmware 27.0, Linux package `7.3.0.aurora14-1` and omarchy-mac `0.2.13-5`. The reporter previously saw a reset on every deep sleep with the driver unbound.

| On battery | Reported result |
| --- | --- |
| Manual read-only attach and 20-second RTC wake request | Deep sleep resumed in the same boot. The resume count advanced from zero to one. Suspend statistics showed one success and zero failures. |
| Cold boot with opt-in helper `0288cd2`, then lid close | Resumed after 32 seconds in the same boot. The XART diagnostic remained disabled and error counters stayed at zero. |

Both resumes logged transient power-state errors for Wi-Fi, Bluetooth and the card reader. The reporter saw recovery of all three, Wi-Fi reconnection and several EDAC source 19 messages. macOS login and locking worked afterwards. The report gives inconsistent Touch ID setup information, so this row makes no biometric claim. Keychain and FileVault were not separately checked.

These are two observations on one J314s. They provide no J316s or 27.2 qualification and do not change the board grade.
