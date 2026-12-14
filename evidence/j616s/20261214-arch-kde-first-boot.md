# J616s encrypted Arch KDE first boot

On 14 December 2026 the freshly installed system reached the KDE desktop at 23:25 AEDT. The installer verified [Arch Linux ARM KDE Testing image 47968682548](https://github.com/aurora-silicon/alarm-aurora/actions/runs/47968682548) during installation with [Aurora Installer 0.1.0 Alpha 28](https://github.com/aurora-silicon/aurora-installer/releases/tag/v0.1.0-alpha.28).

Read-only checks at 23:27 and 23:28 AEDT recorded the following on the running system.

| Check | Observed |
|---|---|
| Kernel | 7.3.0-1-57-ARCH, 16 KiB pages |
| Kernel source from the image recipe | [84734bd09c79](https://github.com/aurora-silicon/linux/commit/84734bd09c79f298a478c7483a1ba611621d6964) |
| OS firmware and system firmware | 26.6.2 stub (25G83), system firmware 27.2 |
| Aura Stage 1 and Stage 2 | 1.0.0b20 on both |
| U-Boot | 2026.07-g0eb95ea82e8a |
| Filesystems | FAT ESP, ext4 /boot, Btrfs root on a LUKS2 volume |
| Encrypted partition | 209,213,980,672 bytes |
| Failed systemd units | 0 |

[Built-in keyboard navigation in Limine](https://github.com/aurora-silicon/u-boot/issues/104) failed before Linux started. The installer continued after [an unmount command returned status 1](https://github.com/aurora-silicon/aurora-installer/issues/499). This result covers the initial boot only. [Upgrading the stub in place](https://github.com/aurora-silicon/aurora-installer/issues/501) remains untested on this installation.

The [earlier 488bd033 boot](20261214-edge-c12141127-488bd033.md) was a separate trial.
