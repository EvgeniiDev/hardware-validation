# J313 capture indicator themes and suspend

The [Linux #6729 contributor](https://github.com/aurora-silicon/linux/pull/6729) tested [bf04bb888b7aec3e88b05a7f9a335545cd468f10](https://github.com/aurora-silicon/linux/commit/bf04bb888b7aec3e88b05a7f9a335545cd468f10) on a J313 M1 MacBook Air with OS firmware 13.5 (22G74), system firmware 27.2 and a 2560 × 1600 basic panel at 2× under Hyprland.

| Check | Reported result |
| --- | --- |
| Access controls | Read-only descriptors rejected mutations with `EPERM`. Locked mode rejected a downgrade and `camera=on`. |
| Sprite uploads | 32 × 32 packed inputs with strides 0 and 128 worked. So did 24 × 24 padded inputs with strides 112 and 160. |
| Invalid updates | Transparent, undersized and clipped inputs were rejected. The active custom badge remained visible with `uncovered=0`. |
| Display power | DPMS off revoked active microphone capture. DPMS on restored the custom indicator. |
| Suspend | One 8-second s2idle cycle succeeded with zero failures. After wake, the indicator read `mic 2400 1500 24 24 custom`. Reset restored `mic 1120 0 320 32 bar` with `uncovered=0`. |

The contributor reported zero failed systemd units and no UBSAN, FORTIFY or DCP DART faults. This hardware result covers the basic panel. The fallback colour and cache regressions were separately tested under QEMU.
