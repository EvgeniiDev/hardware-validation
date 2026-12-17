# J873g front USB hotplug and deep sleep on rtb-1

The [Linux #6759 contributor report](https://github.com/aurora-silicon/linux/pull/6759#issuecomment-7821653838) covers `6901a7f2b133e6479cd87000e31b68273c6d6a7c` on an M6 Mac mini (J873g, T8152) running Debian Aurora. This run is separate from the [main branch trial](20261218-linux-6748-front-hubs.md), where GPU preparation stopped deep sleep before USB suspend.

Both front hubs kept their original automatic power settings and zero autosuspend delay. The USB 2 hub (05ac:800f) stayed active with no children for 10.4 seconds. Reconnecting a keyboard and mouse device to a front USB-C port registered both HID functions on 7-1.1.

Two RTC deep sleep cycles completed, one before the empty-hub test and one after reconnection. The USB 2 hub retained the attached devices across each wake. The USB 3.1 hub (05ac:8010) re-enumerated on both wakes. Both hubs reported zero runtime suspended time, HDMI remained connected and no systemd units failed.

The USB 3.1 hub was empty throughout. SuperSpeed device enumeration and individual coverage of both front ports remain unverified.
