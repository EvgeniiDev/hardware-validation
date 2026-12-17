# K114s AP-side `apple,dptx-aux` production row (default cmdline + deep sleep x2), 17 December 2026

Verified `aurora-silicon/linux#6708` (`feat/apple-dptx-aux-main` at exact PR head `3a088bf251319e1055cea568fa7dc2069de5de30`, rebased on `main` `1b1c6ae613d4`) on K114s (MacBook Pro M5 Pro, T6050) with the Satechi 13-in-1 MST hub attached on USB-C (ATC1), driving an Elgato HD60 S (HDMI) and MSI MPG 325CQRXF (DP).

## Measurements

- **Kernel command line:** Exact saved default command line (zero extra kernel/module parameters; `appledrm` exposes no development parameters).
- **AP-side DisplayPort AUX controllers:** Both T6050 AUX controllers probed cleanly and entered runtime suspend when idle:
  - `29c260000.aux`: `DisplayPort AUX ready (ufp=5 xbar_src=9)`, `power/runtime_status=suspended`
  - `29c264000.aux`: `DisplayPort AUX ready (ufp=6 xbar_src=10)`, `power/runtime_status=suspended`
- **External display:** `card1-DP-2` connected and enabled (`1920x1080@60`, 12 modes, 128-byte EDID `14e1:0001`), zero DCP crashes, zero failed systemd units, SELinux Enforcing, `pstore` backend `ramoops` (0 entries).
- **Deep sleep x2 (`mem_sleep=s2idle [deep]`, `rtcwake -d rtc1 -m mem -s 15` via `apple-pmu-rtc`):**
  - Cycle 1: `suspend_stats/success` `0 -> 1`, `boot_id` unchanged (`780df127`), `aux_bound=2` (`status=suspended`), `dcp_crash=0`, `failed=0`, `card1-DP-2` connected/enabled 12 modes.
  - Cycle 2: `suspend_stats/success` `1 -> 2`, `boot_id` unchanged (`780df127`), `aux_bound=2` (`status=suspended`), `dcp_crash=0`, `failed=0`, `card1-DP-2` connected/enabled 12 modes (`sink back (connector DP-2, mode 1920x1080@60), 3624 ms after the resume`).
- **Buildbox HDMI capture proof (after deep sleep x2):** V4L2 timings locked at `1920x1080` progressive, `148500000 Hz` (`60.00 fps`), CTA-861, Rec. 709; captured frame SHA-256 `3294b9f2f72a8f125130082173ab2868277ac97f787dab033587a41cfa6cefae`.

## Reproduction and recovery

- One-shot kernel `7.3.0-aurora-dpmstaux` built from `3a088bf251319e1055cea568fa7dc2069de5de30`, matched Stage 2 trial candidate (`fa8142e33c8c3d95`, Aura `dev-8785b07e4bf4`, U-Boot `2026.07-g5c0d5fe1a222`, replacing only `t6050-k114s.dtb` `5c1a653f4dbc`; note that this `main`-rebased DTB also carries intervening `main` DT commits beyond K114s's saved EDGE DTB in addition to `dptx0_aux`/`dptx1_aux`).
- SHA-256 prefixes: kernel `5037193d364b3409`, modules archive `6bdca187f23ea99e`, DTB `5c1a653f4dbca8ae`.
- Lifecycle: saved `72469da6-b706-4995-9e77-721af8cae20d` -> trial `780df127-6421-44bf-a2f3-64ca5dde1768` -> saved return `b991a140-b527-42b7-838f-773a78ce0eac` (`7.3.0+`, `boot-ctxr.bin 78f374d3` unchanged, `saved_entry=70e36b2ba01b46258c69ca005845f8cf-7.3.0+`, `boot_success=1`, empty `next_entry`, SELinux Enforcing, 0 failed units, all trial files removed).
