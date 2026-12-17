# J416c High Power profile selection

The [Linux #6622 contributor report](https://github.com/aurora-silicon/linux/pull/6622) covers a 16-inch M2 Max MacBook Pro with system firmware 27.2 and OS firmware 13.5.

The contributor booted combined kernel `0733bce4307bbbd1be8ff7756e150820a772362d` (`7.3.0-j416c-test+`, SELinux disabled). After merging main to retain the fan guard from [Linux #6731](https://github.com/aurora-silicon/linux/pull/6731), the contributor identified the tested J416c DTS as blob `383b85aaf5e85e1b2a0bf34c5d98aac21a42411b`. That ID matches [the resolved DTS at b3905cf9](https://github.com/aurora-silicon/linux/blob/b3905cf9ca8e29311f603af26f5849fa94d78a25/arch/arm64/boot/dts/apple/t6021-j416c.dts). The earlier PR head `83e674ba1102` had a different DTS blob, `4c14705b07a79de2cb497bdb2d12beb56809a807`.

The combined commit was unavailable through both the upstream and fork APIs, so its blob ID remains contributor-reported. This records one combined run. Exact-head boot and deep sleep qualification remain open.

**Profile selection passed.** The live tree exposed `apple,high-power-mode`. The apple-clpc driver offered low-power, balanced and performance. Both direct sysfs changes and powerprofilesctl transitions read back correctly without reported CLPC or SMC errors. The tester restored balanced mode.

**Sustained cooling and throughput remain unverified.** The performance-mode CPU burst stopped at the tester's 95.3 °C cutoff after six seconds, with fans still at 0 RPM. This run does not establish a sustained performance gain, firmware fan response or behavior on other T6021 boards. No board rating changes.
