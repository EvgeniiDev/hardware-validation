# J313 · USB-C data and USB4 verification (2026-12-14)

- **Board:** MacBook Air 13" M1 (`apple,j313` / `apple,t8103`)
- **Stub:** macOS 27.2.1 (`26B131`)
- **Kernel:** stock Debian `7.3.0-10-aurora` (`#1 SMP PREEMPT_DYNAMIC Mon, 07 Dec 2026 14:51:19 +0000 aarch64`)

## Plain USB-C peripheral data (2026-12-14)
- Attached a Realtek USB-C Ethernet adapter (`r8152`) directly to the USB-C port on stock `7.3.0-10-aurora`.
- Interface enumerated cleanly over xHCI, came up `LOWER_UP` via NetworkManager (`Wired connection 1`, DHCP IPv4/IPv6), and sustained live SSH, package installs, and `aurora-wifisync` verification (`aurora-silicon/aurora-bless#17`) with zero USB/xHCI errors.

## USB4 / Thunderbolt peer link (2026-12-09)
- Previously recorded in `evidence/j313/20261209-board-rows.log` (`7.3.0-7-aurora`): `thunderbolt-apple-acio 381ac0000.cio` trained Gen2/3 lanes 0+1 to CL0 with USB4 peer host enumerated (`thunderbolt 0-1`).
