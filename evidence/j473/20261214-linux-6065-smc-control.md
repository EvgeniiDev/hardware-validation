# J473 regression check for the J713 SMC rails

In the [paired hardware run](https://github.com/aurora-silicon/linux/pull/6065#issuecomment-7677149347), the M2 Mac mini booted the J473 device tree from [Linux #6065](https://github.com/aurora-silicon/linux/pull/6065) at `4c7ec78e0f080231ef18a2d8bc963cb72929951b` on 14 December 2026. This is a control for the [J713 rail tests](../j713/20261214-linux-6065-smc-rails.md). The J473 DTB matched the installed tree byte for byte. The one-shot trial image also matched the saved image. The run used Aura `dev-048369eb64c8` and EDGE `7.3.0-735485e60c8c-49092825627.1-aurora-edge`.

All 47 power, voltage and current inputs returned nonzero readings from `macsmc_hwmon` across 14 power, 20 voltage and 13 current channels. The monitor also listed 45 temperature inputs and one fan. All eight CPUs were online, SELinux was enforcing and no units failed. The trial logged zero oopses and DART faults and two DCP service matching errors on channels 1 and 5.

The paired J713 readings are two samples from the same trial. The sample quoted in the PR had 37 nonzero voltages and 22 nonzero currents. The separate read-error check in the J713 evidence had 36 and 21 respectively. Both samples read every power, voltage and current input.

The saved kernel entry and image matched after reboot. The sole difference in the two state records was `boot_success` changing from 0 to 1. No trial marker remained, SELinux was enforcing and zero units had failed. In `traces/kernel/20261214-gx-rows-dt6065/`, SHA-256 prefixes are `2acf532ddcd6a7c7` for the embedded DTB, `b3ab5cec7eedad52` for the image, `02db605d0ebe5785` for the J473 hwmon readings, `97e5b101063cb616` before the trial and `58466652cec1f614` after the return. The saved SMC grade is unchanged.
