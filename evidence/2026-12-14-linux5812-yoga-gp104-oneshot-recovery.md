# Lenovo Yoga GP104 One-Shot Recovery and Exact-Head Verification — Linux #5812 and #5933

- **Date:** 2026-12-14
- **Host:** Lenovo Yoga (x86_64, Arch Linux `7.3.6-arch1-2`) with GTX 1080 (GP104) eGPU over USB4
- **PRs under test:**
  - [aurora-silicon/linux#5812](https://github.com/aurora-silicon/linux/pull/5812) (`d7dfe8e697171bdb690d3091c71f3f97400bbbc1`)
  - [aurora-silicon/linux#5933](https://github.com/aurora-silicon/linux/pull/5933) (`7d51a34add69a86e93739fb97916250573c4a8a9`)
- **Incident classification:** Harness bug (SSH argument splitting truncated the temporary one-shot EFI `BootNext` entry before `initrd=`); zero driver or GPU regression.

## Incident and Recovery

1. During the 18:11 AEDT one-shot reboot from stock `7.3.6-arch1-2` (before any candidate module was staged or loaded), `ssh ... bash -s -- "$CMDLINE"` split the kernel command line on whitespace so the temporary `Boot0001` entry stored only the `root=` token without `initrd=`. The stock kernel panicked early (`VFS: Unable to mount root fs on unknown-block(0,0)`).
2. Physical power-cycle with the eGPU attached booted cleanly into the untouched default `BootOrder` (`0000,2001,0002,2002,2003`, stock Arch `7.3.6-arch1-2`, `GDM=active`, `0` failed units). `efibootmgr -v` confirmed the truncated `Boot0001` optional data; `Boot0001` was deleted.
3. Replaced the ad-hoc invocation with `work/pascal-fan/recovery/yoga_oneshot_boot.sh`, which constructs the command line on-target in Python, invokes `efibootmgr --create-only` with list arguments, and verifies byte-for-byte UTF-16LE optional data from `efibootmgr -v` before setting `BootNext` or rebooting.

## Post-Fix Exact-Head Verification

- **Linux #5812 (`d7dfe8e69717`, `srcversion 10CCB7F7ED42041ADB94CFD`, `config=NvPmuLs=1`):**
  - PMU LS RTOS, GP104 automatic fan (`429 RPM`), Stage 3 PMU NAFLL (`max core 1797 MHz`), and INA3221 co-existed cleanly (`0` boot fault lines).
  - `FB_PAUSE` vs PMU RPC stress: `10/10` idle MCLK park (`14.81–15.00 W`) / unpark (`40.57–41.56 W`) cycles with `727` concurrent 50 ms PMU polls (`0` errors, `0` faults).
  - Manual fan control: `5/5` edge cases PASS (`-EBUSY`, `-EINVAL`); manual `65%` -> `65.17%` BAR0 (`1556 RPM`), `85%` -> `84.99–85.00%` BAR0 (`2048–2056 RPM`), `10%`/`0%` clamped at VBIOS floor (`30.47–31.97%`, `0 RPM`), clean return to automatic.
  - Cold-start paired 22 s VK ALU load: `auto` `3257.73 GFLOP/s` (`83.22 °C`, `1809 RPM`, `74.70%` BAR0, `0` clock-guard trips) vs `floor10` `3247.09 GFLOP/s` (`83.28 °C`, `1809 RPM`, `74.90%` BAR0, `0` clock-guard trips).
  - GPU clock/power gate: `10/10` short VK + `8/8` VK ALU (`3212.64–3291.02 GFLOP/s`) PASS.
- **Linux #5933 (`7d51a34add69`, `srcversion 6010AC73BFC67CEDE8B54D7`, default PRE_OS):**
  - PRE_OS fan curve preserved (`div=1000..1003`, `duty=30.20% -> 70.90%` across `43 -> 83 °C`), `10/10` short VK + `8/8` VK ALU (`3192.23–3343.63 GFLOP/s`) PASS, `0` nouveau/therm/fan/clock faults.
- **Final restoration:** Clean reboot back to stock Arch `7.3.6-arch1-2`, `GDM=active`, `0` failed units, GP104 bound to stock `nouveau`, `BootCurrent=0000`, `BootOrder=0000,2001,0002,2002,2003`, no `BootNext` or `Boot0001`. Independently verified read-only over SSH.

[Linux #5812 verification comment](https://github.com/aurora-silicon/linux/pull/5812#issuecomment-7691117329) · [Linux #5933 verification comment](https://github.com/aurora-silicon/linux/pull/5933#issuecomment-7691117762)
