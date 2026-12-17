# Default SME policy and boot observations on 18 December 2026

All eight systems reported OS firmware 27.2, Aura Stage 2 dev-8785b07e4bf4 and U-Boot 2026.07-g5c0d5fe1a222. Boot ID prefixes identify the observations. Each check started and ended on the same boot.

| Board | Boot | Linux | Internal input | Distinct fwupd checks | SME policy |
|---|---|---|---|---:|---|
| j316s | 741dd097 | 7.3.0+ | SPI | 19 | — |
| j413 | f2c49896 | 7.3.0-aurora-g14ad6r | MTP | Trial, skipped | — |
| j473 | bd552f7d | 7.3.0+ | None | 19 | — |
| j615 | e6356183 | 7.3.0+ | MTP | 19 | — |
| j616s | 16192de1 | 7.3.0+ | MTP | 19 | Hidden, EINVAL |
| j700 | 480e3777 | 7.3.0+ | MTP | 19 | Hidden, EINVAL |
| j713 | 6398673d | 7.3.0+ | MTP | 19 | Hidden, EINVAL |
| k114s | e218ae8a | 7.3.0+ | MTP | 19 | Hidden, EINVAL |

## SME

The four systems marked hidden passed the [default policy](https://github.com/aurora-silicon/linux/blob/07adaadd88ab/arch/arm64/kernel/pi/idreg-override.c#L485-L533). Linux masks SME on Apple hardware with SME and no SVE to avoid illegal instructions in prebuilt software. The policy file has Git blob f93e5eaea80780dcaf6df14024a629e3c30f8f12 on both 07adaadd88ab and 4a982e6d. The runtime measurements cover only the former.

On all four the saved entry matched 7.3.0+ and the [kernel image](../j713/20261215-edge-07adaadd-refresh.md) SHA-256 was 8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37. No SME, SMFR or PFR1 override appeared in /proc/cmdline. The first Features line in /proc/cpuinfo lacked sme and sve. /proc/sys/abi/sme_default_vector_length was absent. prctl(PR_SME_GET_VL, 0, 0, 0, 0) returned -1 with errno 22 on each. [Exposing SME](https://github.com/aurora-silicon/linux/issues/5960) remains separate. No matrix instructions or opt-in mode were tested.

## Keyboard and security limits

Linux input registrations come from the current kernel journal. J473 showed a Bluetooth keyboard only. No USB keyboard registration was identified. These boots predate candidate U-Boot 6d88db74. They cannot establish a paired bootloader and Linux pass.

The security column counts distinct SecurityAttributes AppstreamId values from fwupdmgr security --json on the saved boots. Each command exited zero. This checks reporting only. No Settings UI or secure boot result is inferred. J413 was running a different kernel from the saved 7.3.0+ entry and had fwupd 2.1.10-1.fc45 and gnome-control-center 51.1-1.fc45.aurora4.
