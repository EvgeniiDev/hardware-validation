# J813 · USB-C data and dual-port USB4 verification (2026-12-14)

- **Board:** MacBook Air 13" M5 (`apple,j813` / `apple,t8142`)
- **Stub:** macOS 27.2.1 (`26B131`)
- **Kernel:** stock Debian `7.3.0-10-aurora` (`#1 SMP PREEMPT_DYNAMIC Mon, 07 Dec 2026 14:51:19 +0000 aarch64`)

## USB4 / Thunderbolt 40 Gbps (both front and rear ports)
- Verified across merged `aurora-silicon/linux#2238` ([issuecomment-7125035606](https://github.com/aurora-silicon/linux/pull/2238#issuecomment-7125035606)) and `aurora-silicon/aurora-silicon.github.io#86`:
  - Both front (`acio0` / `1c50000000.pcie`) and rear (`acio1` / `1c60000000.pcie`) USB-C ports enumerate an external Ugreen USB4 NVMe enclosure (`nvme1n1`) at `20.0 Gb/s x2` (40 Gbps).
  - Verified 4 GiB checksummed reads at `3.0-3.3 GB/s`, idle replug, replug under active read (`6.8 GB` at `3.2 GB/s`), flipped cable orientation, s2idle freeze/resume, and 8 s / 20 s deep sleep cycles with zero DART faults.

## Plain USB-C peripheral data (2026-12-14)
- Dual xHCI USB 2.0/3.0 root hubs bound (`Bus 001..004`, `evidence/j813/20261209-board-rows.log`).
- On stock `7.3.0-10-aurora` (2026-12-14), attached a Realtek USB-C Ethernet adapter (`r8152`) directly to USB-C; interface enumerated over xHCI, obtained DHCP IPv4/IPv6 leases, and sustained live SSH + package traffic with zero USB/xHCI errors.
