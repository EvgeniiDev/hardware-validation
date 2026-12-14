# MTP keyboard handoff on MacBook Air

15 December 2026. [U-Boot 105](https://github.com/aurora-silicon/u-boot/pull/105) at 86f81f143560, Aura dev-048369eb64c8 and Linux 7.3.0-735485e60c8c-49092825627.1-aurora-edge with its matching device trees. The trial changed the U-Boot payload for one boot. The following boot used the saved payload.

The kernel journal for each trial and return reports a running RTKit session, followed by registration of the Apple MTP keyboard, multi-touch and Force Click devices. Times are seconds since kernel startup. The first number in each pair is the trial, followed by the saved boot.

| Model | Retained buffers | Session adoption | Keyboard registration | Saved Stage 2 SHA-256 prefix |
|---|---|---|---|---|
| J413 M2 | 4 / 4 | 0.790008 / 0.807017 | 2.027044 / 1.837042 | e81d661e20bb |
| J615 M3 | 4 / 4 | 0.722012 / 0.751009 | 2.664025 / 2.530021 | 797b80b62505 |
| J713 M4 | 3 / 3 | 1.125480 / 1.115860 | 2.080620 / 2.262563 | 504183f4f7a2 |

The [J413 and J615 one-shots](https://github.com/aurora-silicon/u-boot/pull/105#issuecomment-7699897501) used U-Boot dfb47c8392af. The saved boot file hashes matched before and after each trial. The restored systems ran the saved kernel with SELinux enforcing, zero failed units and an empty next entry.

These checks cover the return to Linux. Physical keys in U-Boot, GRUB and Limine remain untested here. Existing input coverage and limitations are in the [J413](../j413/20261214-edge-735485e6-sweep.md), [J615](../j615/20261214-edge-735485e6-sweep.md) and [J713](../j713/20261214-edge-735485e6-full.md) reports.

## J713

The apple_m1 build at [86f81f143560](https://github.com/aurora-silicon/u-boot/commit/86f81f14356084b79ae995e722900c14c638195b) used warnings as errors. The U-Boot binary without a device tree had SHA-256 `b657d5552287c70116cf702db2d03c9ee5e231f9d10a6042093b9618de11864b`. Aura and the 118,215-byte J713 device tree matched the saved image. The tree matched the EDGE kernel kit. The saved system uses the 27.2 stub.

The guarded one-shot returned in 37 seconds. The device tree identified U-Boot 2026.07-g86f81f143560, bootstage reported `mtpkbd ready` and `efi_install_fdt`, and the handoff property was `mtp-live-v1`. The trial marker was spent and the six-minute fallback timer consumed its arm record. Linux bound both DWC3 controllers. No USB key was tested.

After removing the spent marker and the temporary image, the production reboot returned in 38 seconds. All three production boot file hashes matched, the saved entry matched the running kernel, boot_success was 1 and no next entry or pending trial remained. The keyboard and both touch devices were present again.
