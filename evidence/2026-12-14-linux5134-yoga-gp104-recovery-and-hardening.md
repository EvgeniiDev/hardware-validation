# Lenovo Yoga GP104 Recovery, Network/Watchdog Hardening, and Linux #5134 Verification

- **Date:** 2026-12-14
- **Host:** Lenovo Yoga 7i 14IML9 (x86_64, Arch Linux `7.3.6-arch1-2`) with GALAX GeForce GTX 1080 EXOC (`GP104-400-A1`, `10de:1b80`, VBIOS `86.04.60.00.73`) eGPU over USB4
- **PR under test:** [aurora-silicon/linux#5134](https://github.com/aurora-silicon/linux/pull/5134) (`93a6bab68c01` -> fixed in `6bab055f797551`)
- **Classification:** Real kernel defect caught during live hot-unplug testing (`drm_mode_config_cleanup()` -> `drm_framebuffer_cleanup()` `LIST_POISON2` GPF Oops with active GDM), followed by a 6m12s shutdown hang under systemd's default 10-minute `iTCO_wdt` shutdown watchdog timeout.

## Root Cause (Journal Analysis of Boots `603252b0` and `062fbaac`)

1. During live `#5134` (`93a6bab68c01`, boot `603252b0`) testing with GDM active, PCI removal of `0000:04:00.0` passed TTM teardown with `0` `ttm_resource_manager_set_used` warnings, then triggered `WARNING: !list_empty(&dev->mode_config.fb_list)` in `drm_mode_config_cleanup()` followed by `Oops: general protection fault (0xdead000000000122)` in `drm_framebuffer_cleanup()` (`Fixing recursive fault but reboot is needed!`) when `gnome-shell` exited ([Linux #5134 comment](https://github.com/aurora-silicon/linux/pull/5134#issuecomment-7691347215)).
2. The subsequent `systemctl reboot` at `18:38:28` reached `systemd-shutdown[1]` at `18:38:55`, armed hardware watchdog `/dev/watchdog0` (`iTCO_wdt`) with systemd's default `10min` shutdown timeout, and hung in kernel reboot until `18:45:07` (6m12s).
3. Boot `062fbaac` started at `18:45:07` on one-shot `Boot0001`, started GDM and `sshd` at `18:45:11`, and obtained DHCP `10.1.1.64` (`CONNECTED_GLOBAL`) at `18:45:14`–`18:45:15` — right after the `18:44:59` SSH check that triggered the power-cycle escalation. No persistent Wi-Fi defect existed; GDM started 4 seconds before Wi-Fi reached `network-online.target`, and the escalation relied on ping/SSH without a 3-minute multi-signal probe.
4. Boot `6f454755` (`18:46:05`) returned to stock Arch `7.3.6-arch1-2` (`BootCurrent=0000`, `BootOrder=0000,2001,0002,2002,2003`, `GDM=active`, `0` failed units); stale `Boot0001` was deleted.

## Host and Harness Hardening Installed

1. **Network and SSH before GDM on every boot:**
   - `/etc/systemd/system/gdm.service.d/10-aurora-network-before-gdm.conf` (`Wants=network-online.target sshd.service`, `After=network-online.target sshd.service`)
   - `/etc/systemd/system/NetworkManager-wait-online.service.d/10-aurora-timeout.conf` (`NM_ONLINE_TIMEOUT=30`)
   - `/etc/NetworkManager/conf.d/10-aurora-wifi-reliable.conf` (`wifi.powersave = 2`) and `connection.autoconnect-retries=0` on the home Wi-Fi profile
   - Priority auto-DHCP wired Ethernet profile `aurora-usb-eth` (`connection.autoconnect-priority=100`, ready if a USB Ethernet NIC is attached; none is currently present on USB/PCI)
   - Verified on live one-shot boot `b2e8c611`: `sshd.service` started at `18:51:22`, `gdm.service` started 4 s later at `18:51:26`.
2. **Hardware shutdown watchdog and 5-minute network recovery watchdog:**
   - `/etc/systemd/system.conf.d/90-aurora-watchdog.conf` (`ShutdownWatchdogSec=90s` for `iTCO_wdt`)
   - `/usr/local/sbin/aurora-net-watchdog.sh` + `aurora-net-watchdog.timer` (`OnBootSec=5min`, enabled): verifies gateway/buildbox reachability 5 minutes after boot, attempts `nmcli` reconnect, and if still unreachable clears `BootNext` and reboots to default `Boot0000` (with interactive user-session and rate-limit guards on normal boots, bypassed on one-shot test boots).
3. **Multi-signal 3-minute reachability probe and Oops-safe reboot in loaders:**
   - Added `yoga_reachability_check.sh` checking direct SSH, ARP/neighbor table by IP and MAC (detecting DHCP IP changes), and mDNS (`RyanLaptop-Linux.local`) over a 180-second retry window; wired into `yoga_oneshot_load.sh` and `yoga_oneshot_5134.sh`.
   - Updated both loaders to issue `systemctl reboot --force` whenever `/proc/sys/kernel/tainted` has bit 7 (`128`, Oops/DIE) set.

## Post-Fix Exact-Head Verification — Linux #5134 (`6bab055f797551`)

- **Fix:** Moved `struct nouveau_display` to `drmm_kzalloc()` + `drmm_mode_config_init()` and split display HW/NVIF teardown into idempotent helpers called from `nouveau_display_destroy()` while NVKM is still alive.
- **Live Yoga GP104 verification (`boot a1220c4d`, `ttm.ko` `2177262C114A0ACDC79E712` + `nouveau.ko` `5E62F6E1F3155D2E2436FF4`, active GDM):**
  - Pre-removal GPU gate: `10/10` short VK + `10/10` heavy VK (`CRC_VALID=10/10`, `3116.0–3304.98 GFLOP/s`) + `8/8` Zink GL (`27.45–28.91 Gpix/s`), `0` faults.
  - Live PCI removal (`0000:04:00.0`) while `gnome-shell` (4x `/dev/dri/card2` + mmap) and `idle_vk` (open NVK device + 4 MiB GEM BO) held active handles, followed by late client exit, `gdm` restart, and PCIe bridge rescan (`0000:03:00.0`): **`0` kernel warnings, `0` `fb_list`/`filp_head` WARNs, `0` `ttm_resource_manager_set_used` WARNs, `0` `bar_flush` timeouts, `0` Oops** (`TAINT=12800` unchanged throughout).
  - Post-rescan GPU gate on the same boot: `10/10` short VK + `10/10` heavy VK (`CRC_VALID=10/10`, `3137.47–3292.09 GFLOP/s`) + `8/8` Zink GL (`26.54–28.66 Gpix/s`), `0` faults.

[Linux #5134 verification comment](https://github.com/aurora-silicon/linux/pull/5134#issuecomment-7691879266)
