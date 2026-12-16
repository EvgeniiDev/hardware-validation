# J413 M2 Air on 27.2, USB-C probe timing

**The device queue settled on one diagnostic boot.** The candidate for [linux issue 6605](https://github.com/aurora-silicon/linux/issues/6605) kept asynchronous probe enabled. The kernel was `7.3.0-c7tipdfix-b228f245-local` from `b228f24555dfeea1a6e11be58107bd10bc4a2190` on the RTB-1 base. Its tipd sources match the initial version of [linux PR 6610](https://github.com/aurora-silicon/linux/pull/6610) at `0c3f75f25a25`. The subsequent `42753ec0f8c5` revision moved a debug message and changed tests. That revision needs its own hardware run.

The same J413 booted the saved kernel, then the one-shot candidate with the existing deadman, then the saved kernel again. Both firmware versions read 27.2. The monotonic journal gives initramfs udevd CPU and elapsed time, time from starting to finishing udev settle, and time from kernel start to the switch-root target. All times are in seconds.

| Boot | udevd CPU | udevd elapsed | Peak memory | Settle | Switch root |
|---|---:|---:|---:|---:|---:|
| Saved b62bf787 | 1.555 | 1.805 | 49.7M | 0.188 | 2.647 |
| Candidate 2af96cbc | 1.774 | 1.793 | 49M | 1.027 | 2.629 |
| Saved 327328b5 | 1.659 | 1.793 | 50.3M | 0.796 | 2.617 |

All three settle operations finished. The [earlier B6 boot](20261217-m1m2-ab-armB6-aurora-89d63c75.md) used 132.991 CPU seconds and reached switch root at 130.441 seconds after a settle timeout. B6 used a different kernel and GPU driver, so this comparison alone cannot isolate the effect of the USB-C change.

The trial consumed the next boot entry. The live image and module matched the kit and the watchdog was active. SELinux was enforcing with zero failed units. No rendering, sleep or performance tests ran.

The saved return to `7.3.0+` passed with boot success set, no next entry, enforcing SELinux and zero failed units. The trial files were removed. Aura `dev-8785b07e4bf4` and the saved kernel, initramfs, GPU module and boot entry hashes were unchanged.
