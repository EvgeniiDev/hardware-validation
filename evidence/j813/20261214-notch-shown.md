# J813 · Display notch shown mode (2026-12-14)

- **Board:** MacBook Air 13" M5 (`apple,j813` / `apple,t8142`)
- **Aura:** `1.0.0b20-gfaaeed17` (Stage 1 & Stage 2), U-Boot `2026.07`, stub `27.2`
- **Kernel:** stock Debian `7.3.0-10-aurora` (`#1 SMP PREEMPT_DYNAMIC Mon, 07 Dec 2026 14:51:19 +0000 aarch64`)

## Result
- On stock default boot (`user4k=on`, default Debian Aurora kernel cmdline), `apple-dcp` reports:
  `apple-dcp 286e00000.dcp: Detected display with notch of 64 pixel (shown)`
- Combined with the earlier hidden-notch verification (`2560x1600@60`, `asahi,show-notch=0`, `evidence/j813/20261209-board-rows.log`), both hidden and shown notch modes are verified on J813 with `0` failed systemd units.
