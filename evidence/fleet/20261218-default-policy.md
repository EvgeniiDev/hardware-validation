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

### USB keyboard inventory at 06:07 AEDT

The boot IDs still matched the table above. No board exposed a USB HID boot keyboard interface (class/subclass/protocol 03/01/01) or an event device with both Linux bus 0003 and udev `ID_INPUT_KEYBOARD=1`. This is an inventory of devices visible to Linux. A disconnected or unrecognized keyboard cannot be distinguished here.

| Board | Bootstage names read | Linux event devices | USB event devices | Keyboard bus |
|---|---:|---:|---:|---|
| j316s | 6 | 9 | 1 | 001c |
| j413 | 7 | 7 | 0 | 0019 |
| j473 | 7 | 5 | 0 | — |
| j615 | 7 | 6 | 0 | 0019 |
| j616s | 7 | 9 | 0 | 0019 |
| j700 | 7 | 5 | 0 | 0019 |
| j713 | 7 | 8 | 0 | 0019 |
| k114s | 7 | 10 | 0 | 0019 |

The J316s USB event device had `ID_INPUT_KEY=1` alone among the key classifications. J473's earlier Bluetooth registration was absent from the live keyboard inventory. None of the device tree bootstage names under `bootstage*/*/name` contained MTP, kbd or keyboard (case insensitive). Missing markers on this older build leave all 15 candidate keyboard checks pending.

### Saved boot security readback

On the seven matching boots the on-disk image for the running release had the SHA-256 above. Six reported `/boot/vmlinuz-7.3.0+` via `grubby --default-kernel`. On J316s grubby returned only `/boot`, so we checked the saved GRUB ID `aurora-ref-7.3.0+` against the custom menu entry loading `/vmlinuz-7.3.0+`.

All seven returned the same seven `apple_silicon` plugin results within the 19 attributes. Sep and Stage1Manifest reported `found`, Stage2 reported `not-found`, and BootChain, FullSecurity, RootLuks and CtrrPolicy reported `not-enabled`. The counts measure reporting coverage. The seven systems ran fwupd 2.1.10-1 with the aurora4 release and GNOME Control Center 51.1-1.fc45.aurora8 (K114s used 50.4-1.fc44.aurora7). J413 remained on the trial and is excluded.

### J413 saved return at 06:12 AEDT

After the trial, J413 booted the saved 7.3.0+ entry on firmware 27.2. The boot ID prefix stayed at `1eac53f6` throughout the check. The default path was `/boot/vmlinuz-7.3.0+` and its SHA-256 matched the seven saved images above. The package versions before and after the command were `fwupd-2.1.10-1.fc45.aarch64` and `gnome-control-center-51.1-1.fc45.aurora4.aarch64`.

`fwupdmgr security --no-unreported-check --no-metadata-check --json` exited 1 with FwupdError 10, “Host Security ID (HSI) is not supported”. There were no attributes to count. This is the stock package baseline. The updated package and Settings still need separate verification.

Linux registered the Apple MTP keyboard. U-Boot remained at 2026.07-g5c0d5fe1a222, so this return provides no candidate keyboard result.

### MTP device tree check

The [U-Boot ownership check](https://github.com/aurora-silicon/u-boot/blob/6d88db74b3d50b1cb44c84be9c273158bae687aa/arch/arm/mach-apple/rtkit_helper.c#L337-L352) requires `apple,rtkit-keep-running` for this exclusion. In the [c8ac7b98 trees](https://github.com/aurora-silicon/linux/tree/c8ac7b988c5a487da6bf1caf6f09560b988ffa2d/arch/arm64/boot/dts/apple), we inspected the compiled MTP nodes with `fdtget`. J413, J713, J616s, J700 and K114s lacked that property. J615 had it alongside the accepted `apple,t8122-mtp` compatible. None of these six inputs establishes a block at that check. Firmware state and successful keyboard initialization still require paired boot logs.
