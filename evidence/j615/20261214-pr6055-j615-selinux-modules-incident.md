# J615 One-Shot Trial Incident — Linux PR #6055 (`548b36d12623f7`)

- **Date:** 2026-12-14
- **Board:** J615 (Apple MacBook Air 15-inch, M3, 2024; `apple,j615`, `apple,t8122`)
- **PR / Kernel under test:** [aurora-silicon/linux#6055](https://github.com/aurora-silicon/linux/pull/6055) (`548b36d12623f7b50e2e685c6468792c650ef85b`, [cloud-build 49203919480](https://github.com/aurora-silicon/cloud-build/actions/runs/49203919480), `7.3.0+`, `Image-7.3.0+.gz` SHA-256 `9a057340f8107d68c16b56cf9a57e9c9f75457ccaeb9b4e6608848f8daed0a12`)
- **Classification:** **Harness bug (missing SELinux relabel on staged `/usr/lib/modules/7.3.0+`); zero kernel regression**

## Timeline

1. **16:45 AEDT (`05:45:28 UTC`):** One-shot trial `next_entry=pr6055-548b36d1` booted on J615 (`boot_id b4430f4b-ad41-4686-9c9c-f4ce043837f9`, `saved_entry` untouched as `69a6cf506c21409daae09715a0f96ba4-7.3.0-735485e60c8c-49092825627.1-aurora-edge`).
2. **16:45–16:50 AEDT:** J615 reached `graphical.target` with `sshd` listening and `0` kernel oops/panics, but was unreachable at `10.1.1.120` (`No route to host`). `PASCAL-BOOST` reported the machine offline in `ORCH5-INBOX.md` and `MAC-J615.md` and released locks.
3. **16:59–17:00 AEDT (`05:59:55–06:00:28 UTC`):** Clean power-off initiated from the local GNOME session (`systemd-logind: poweroff requested from client PID 1975 ('gnome-session-s')`) followed by power-on into the untouched saved EDGE kernel (`boot_id 2cf31c3d-1cc3-4c80-98ce-ca9f18d450b8`, `7.3.0-735485e60c8c-49092825627.1-aurora-edge`).
4. **17:03–17:05 AEDT:** `PASCAL-BOOST` pruned `/boot/vmlinuz-7.3.0+-pr6055`, `/boot/initramfs-7.3.0+-pr6055.img`, `/boot/loader/entries/pr6055-548b36d1.conf`, and `/lib/modules/7.3.0+`, verified saved EDGE (`Enforcing`, `FAILED=0`, `boot_success=1`, `next_entry` empty, `627M` free `/boot`), and released locks; independently confirmed read-only by `HANDSON-DRIVER` at `17:05:33 AEDT`.

## Root Cause (from `journalctl -b b4430f4bad4146869c9cf4ce043837f9`)

The ad-hoc staging helper (`work/pascal-boost/stage3-diag/mac_oneshot_reg.sh`) extracted `modules-7.3.0+.tar.zst` to `/usr/lib/modules/7.3.0+` and ran `restorecon -RF` only on `/boot/{vmlinuz,initramfs,loader/entries/...}`, omitting `/usr/lib/modules/7.3.0+`.

Every `.ko` under `/usr/lib/modules/7.3.0+/` was therefore labeled `unconfined_u:object_r:lib_t:s0` instead of `system_u:object_r:modules_object_t:s0`. Under `SELinux=Enforcing`, the kernel logged **109 `avc: denied { module_load }` denials** (`permissive=0`), blocking `rfkill.ko` (and thus `cfg80211`/`brcmfmac` Wi-Fi) along with `tun.ko`, `nf_tables.ko`, `qrtr.ko`, `zram.ko`, etc.:

```text
Dec 14 05:45:33 m3-mba audit[943]: AVC avc:  denied  { module_load } for  pid=943 comm="(udev-worker)" path="/usr/lib/modules/7.3.0+/kernel/net/rfkill/rfkill.ko" dev="nvme0n1p6" ino=4647985 scontext=system_u:system_r:udev_t:s0-s0:c0.c1023 tcontext=unconfined_u:object_r:lib_t:s0 tclass=system permissive=0
Dec 14 05:46:18 m3-mba audit[1236]: AVC avc:  denied  { module_load } for  pid=1236 comm="modprobe" path="/usr/lib/modules/7.3.0+/kernel/net/rfkill/rfkill.ko" dev="nvme0n1p6" ino=4647985 scontext=system_u:system_r:kmod_t:s0 tcontext=unconfined_u:object_r:lib_t:s0 tclass=system permissive=0
Dec 14 05:46:18 m3-mba NetworkManager[1091]: <info>  [1797227178.5833] manager: (lo): new Loopback device (/org/freedesktop/NetworkManager/Devices/1)
```

With all Wi-Fi kernel modules blocked by SELinux, NetworkManager brought up only `lo`. On J473 (wired Ethernet), the same `mac_oneshot_reg.sh` flow still came up over Ethernet. On J616s (`brcmfmac` Wi-Fi), booting the exact same `#6055` (`548b36d1`, build `49203919480`, `Image-7.3.0+.gz` SHA-256 `9a057340...`) via `edge-checked-read.sh` (which relabels `/lib/modules/$REL` and stages matched DTBs + `trial-guard` + dead-man) succeeded cleanly with `wifi_state=connected`, `wifi_ping=ok`, `Enforcing`, `FAILED=0`, `OOPS=0`, and live `modprobe nouveau` / `modprobe -r nouveau` PASS (`boot 0d8677c3` -> byte-identical restore `41af8960`).

## Harness Fix & Prevention

1. Fixed `work/pascal-boost/stage3-diag/mac_oneshot_reg.sh` to run `restorecon -RF /usr/lib/modules/7.3.0+` alongside `/boot/*` and assert `ls -Zd /usr/lib/modules/7.3.0+` carries `modules_object_t` before arming `next_entry`.
2. Standardized all subsequent non-tethered Wi-Fi Mac one-shot trials on `work/linux/NOTCH-PRIVACY/kernel-privacy-validation/edge-checked-read.sh` (which enforces module SELinux relabeling, matched DTB composition via `aura-try`, `aurora-trial-guard`, and a 30-minute next-boot-only dead-man timer).

## Local Trace Artifacts

- `traces/gpu/20261214-pascal-6055-macs/j615-boot-b4430f4b.log`
- `traces/gpu/20261214-pascal-6055-macs/j615-b4430f4b-avc-proof.txt`
- `traces/gpu/20261214-pascal-6055-macs/README.md`
