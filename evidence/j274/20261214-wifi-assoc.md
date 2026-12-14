# J274 · Wi-Fi AP association and gateway ping (2026-12-14)

- **Board:** Mac mini M1 (`apple,j274` / `apple,t8103`)
- **Aura:** `1.0.0b20-gfaaeed17` (Stage 1 & Stage 2), U-Boot `2026.07`, stub `27.2`
- **Kernel:** stock Debian `7.3.0-10-aurora` (`#1 SMP PREEMPT_DYNAMIC Mon, 07 Dec 2026 14:51:19 +0000 aarch64`)

## Result
- `brcmfmac` (`0000:01:00.0`, `BCM4378/3`, firmware `18.20.511.0.7.8.207`, FWID `01-2606388a`) loaded TxCap and platform calibration blobs cleanly with `regulatory.db-upstream` active.
- `wld0` associated to a local WPA2 access point via NetworkManager (`state=connected`), obtained IPv4 DHCP and IPv6 SLAAC leases, and passed 5/5 ICMP echo replies to the default gateway (`0% packet loss`, rtt min/avg/max `7.232/8.651/11.816 ms`).
