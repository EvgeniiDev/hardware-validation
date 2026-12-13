# J813 automatic Wi-Fi and Bluetooth startup on a locally integrated kernel

A [13-inch M5 MacBook Air test on 13 December 2026](https://github.com/aurora-silicon/linux/pull/4624#issuecomment-7671626480) used Debian and the 27.2 stub. The contributor applied Linux #4624 at `ea6a6a523584` to `4df4977eb958` with local conflict resolutions. The trial used kernel `7.3.0-0-aurora-pr4624+`.

The distribution kernel without the change reached the radio endpoint but exposed neither a Wi-Fi interface nor a Bluetooth controller. On the trial boot, both appeared without manual startup commands.

| Event in the trial log | Seconds since boot |
| --- | ---: |
| Radio endpoint available | 4.385339 |
| Wi-Fi interface registered | 8.131031 |
| Bluetooth function attached | 8.135209 |
| Bluetooth startup accepted | 8.568857 |

The interval from the first event to Bluetooth attachment was 3.750 seconds. Wi-Fi scanning found 20 access points. The tester reported that the Bluetooth controller was powered and that a subsequent manual boot request returned `-EBUSY`. This covers startup and scanning. Association, sustained traffic and Bluetooth pairing were outside this test.

The tester reported 29 KUnit passes and one skip after updating the recovery calls in the local test source. The [subsequent integration comparison](https://github.com/aurora-silicon/linux/pull/4624#issuecomment-7674668889) found three test calls still using the old argument count in `3e8d3e2d7e2c`. The tested source has no published tree hash. This evidence applies only to the contributor's local integration and leaves the saved system grades unchanged.
