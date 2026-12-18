# Mac mini M2 (J473) 07adaadd88ab Wake-on-LAN and Wi-Fi 6 GHz refresh

On 18 December 2026 (13:58 to 14:00 AEDT), `wake-on-lan` and `wifi-6ghz` were re-verified on J473 running the saved Fedora 45 installation (`7.3.0+` at `07adaadd88ab`, Stage 2 `dev-8785b07e4bf4`). No reboots, package changes, or display modesets occurred.

## Environment

| Item | Value |
| --- | --- |
| Machine | Apple Mac mini (M2), `apple,j473` (T8112) |
| Stub firmware | 27.2 (OS + system) |
| Linux kernel | `7.3.0+` (`07adaadd88ab`) |
| Stage 2 | `dev-8785b07e4bf4` (`boot_id=bb9250da-7f14-40cb-a38e-83c64865db8c`, saved `m1n1/boot.bin`) |
| SELinux / systemd | `Enforcing`, `0` failed units |

## Wake-on-LAN (`end0`, `tg3`)

- Pre-check: `ethtool end0` reported `Supports Wake-on: g` / `Wake-on: g`; `/sys/class/net/end0/device/power/wakeup` = `enabled`; `apple-pmu-rtc` = `rtc1`.
- Sleep + wake: scheduled `s2idle` (`rtcwake -d rtc1 -m freeze -s 60` safety fallback), waited 10 s for sleep, then sent UDP magic packets (ports 9 and 7, x3) to `end0`.
- Result: SSH returned **4 s** after magic packet (well before the 60 s RTC fallback); `suspend_stats/success` `0 -> 1`, `fail = 0`; `pm_wakeup_irq = 136` (`PCI-MSI-0000:00:02.0 0 Edge PCIe PME, aerdrv`); kernel log recorded `PM: suspend entry (s2idle)` -> `PM: suspend exit` -> `tg3 end0: Link is up at 1000 Mbps, full duplex`; `boot_id` unchanged; `0` kernel faults.

## Wi-Fi 6 GHz (`wld0`, `brcmfmac`)

- AP fixture: temporary local `mt7925u` 6 GHz LPI HE20 WPA3-SAE AP (`Aurora6G-Test`, channel 5, `5975 MHz`, `op_class=131`, PMF required, DHCP `192.168.66.0/24`), torn down immediately after the run.
- Client state: `brcmfmac` firmware `01-875a2d8a`, stock regulatory state (`country 00: DFS-UNSET`), PHY 6 GHz channels enabled (`5955.0 MHz [1]`, `5975.0 MHz [5]`).
- Discovery & association (`ipv4.never-default yes`, wired `end0` untouched): passive `5975 MHz` scan hit on attempt 1 (`rc=0`, `hit=1`); WPA3-SAE join succeeded on `5975.0 MHz`, signal `-30 dBm`, RX `286.7 MBit/s`, TX `258.0 MBit/s`, IPv4 `192.168.66.59/24`.
- Connectivity (`ping -I wld0 -c 20 -i 0.2 -W 2 192.168.66.1`): `20/20` received, `0%` packet loss, RTT min/avg/max/mdev `7.814 / 12.103 / 16.328 / 2.839 ms`.
- Cleanup: temporary NM profile deleted (`wld0:wifi:disconnected:`, `end0:ethernet:connected:`), `0` kernel faults, `boot_id` unchanged.
