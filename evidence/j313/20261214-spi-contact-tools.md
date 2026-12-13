# J313 · SPI trackpad contact reporting

[Linux 6060](https://github.com/aurora-silicon/linux/pull/6060) reports a one-shot M1 Air boot at `60cc64e8b308d4591550a7f71cb7b33b88b1058f` with its matching device tree and normal arguments. Hyprland started with zero failed units. The live SPI child was present, with a width maximum of 65,534, pressure resolution of 1 and tool type range of 0–15. The prior kernel and device tree reached the desktop again with the tool axis absent.

The 26 passing HID KUnit cases are separate from the boot. Two earlier calibration sessions on the same Air retained 59 intentional paths and marked 30 of 30 deliberate palm paths by the second surface report. A fresh hands-on comparison at this revision remains open. These observations establish the exposed input capabilities only. No grade change.
