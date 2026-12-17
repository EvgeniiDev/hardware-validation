# J416c High Power profile selection

The [Linux #6622 contributor report](https://github.com/aurora-silicon/linux/pull/6622) covers a 16-inch M2 Max MacBook Pro with system firmware 27.2 and OS firmware 13.5.

The PR head was `83e674ba110201aac19912289ee7bcd3311eb084`. The contributor booted combined kernel `0733bce4307bbbd1be8ff7756e150820a772362d` (`7.3.0-j416c-test+`, SELinux disabled) and reported an identical patch and J416c device tree source. The combined commit was unavailable from the upstream and fork APIs during review, so the source match is contributor-reported. The PR's J416c DTS blob is `4c14705b07a79de2cb497bdb2d12beb56809a807`.

**Profile selection passed.** The live tree exposed `apple,high-power-mode`. The apple-clpc driver offered low-power, balanced and performance. Both direct sysfs changes and powerprofilesctl transitions read back correctly without reported CLPC or SMC errors. The tester restored balanced mode.

**Sustained cooling and throughput remain unverified.** The performance-mode CPU burst stopped at the tester's 95.3 °C cutoff after six seconds, with fans still at 0 RPM. This run does not establish a sustained performance gain, firmware fan response or behavior on other T6021 boards. No board rating changes.
