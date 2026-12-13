# J616s and J713 USB DART regression controls

On 2026-12-13 TEST-ROWS-B booted both M4 laptops with matched device trees from [cloud build 48983888977](https://github.com/aurora-silicon/linux/actions/runs/48983888977). The kit identifies its source as `2662cf68e1b768ca238f3ec0548c1a0f04e42879`. Both laptops returned to their saved configurations with zero failed services.

| Machine | Graphics | Suspend to idle | Observations |
| --- | --- | --- | --- |
| J616s, T6040 | Three glmark2 scores of 23484, 23412 and 23388 | 22 seconds, Wi-Fi connected | No new kernel errors or warnings |
| J713, T8132 | Three 300-frame vkcube runs | 22 seconds, Wi-Fi connected | Display IOMMU probe-order warning during boot. Display bound and subsequent tests passed. |

[Linux #1699 hardware report](https://github.com/aurora-silicon/linux/pull/1699#issuecomment-7655686867) records zero USB DART faults on both machines. Neither M4 uses the T6050 retention property. These runs cannot establish that T6050 USB resets are fixed.

## Source comparison

On 2026-12-14 REVIEW10 independently merged each of the 12 recorded PR parents onto the kit base `51ff45735c5e` in isolation. All 52 kernel paths matched the combined kit by Git object ID. Comparing directly with the unmerged heads gives 39 matches because 13 paths also carry base-branch changes. The only overlap outside the kernel was a shared display selftest in #5654 and #5721.

For #1699 at `9f794b2405ad8483224346962d14a920453c1bbc`, all eight paths match the isolated merge. The two paths that differ from the unmerged head are `drivers/iommu/apple-dart.c` and `arch/arm64/boot/dts/apple/t6050-peripherals.dtsi`.

Local evidence is in `traces/kernel/20261213-test-rows-b-k1213b/` and `work/swarm/review10/20261213-2038/batch1699.json`.
