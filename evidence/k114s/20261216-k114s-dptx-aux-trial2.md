# K114s (T6050) `apple,dptx-aux` and DPCD MST Probe — Diagnostic Trial #2 (2026-12-16)

Run by DP-MST (self-witnessed diagnostic, ORCH5 20:31 rule); receipt written by MAC-K114S (K114s owner) after DP-MST stopped, from DP-MST's own trace `traces/display/20261216-k114s-dptx-aux-probe-r2/` and the owner/HANDSON-DRIVER saved-state checks.

## Scope & Build

- **Target:** K114s (MacBook Pro 14-inch, M5 Pro / T6050), Fedora 44.
- **Saved baseline before the trial:** `7.3.0+`, `boot_id=f0a5d6c7-3cfe-4893-afc4-cbad9668732a` (Trial #1 return), Stage 2 `m1n1/boot-ctxr.bin` `78f374d3`.
- **Trial kernel kit:** `kits/kernel/20261216-dpmst-aux-r2`, `7.3.0-aurora-dpmstaux`, source `3ea34332215333ca69e2c11eafdaed1ebbc53c16` (Trial #1 plus a crossbar route-enable fix), `vmlinuz` `b80654f2ebc16972`, modules tarball `55dc10655f37f932`. Versus Trial #1 only `apple-dptx-aux.ko` (`2f2ee9bf`) and `mux-apple-display-crossbar.ko` (`025ff826`) differ (HANDSON-DRIVER compared all 5952 modules).
- **Matched-DTB one-shot Stage 2 candidate:** `m1n1/msttry.bin` `0f9c11291086e43b` (same as Trial #1).
- **Fixture:** Satechi USB-C hub on Type-C port1 (DP alt mode, ATC1).

## Observed Results (Trial Boot `9399c715-e9c9-4ef1-a029-5403213afaea`)

- **Boot health:** `AURORA_TRIAL=m1n1/msttry.bin`, pstore backend `ramoops` (0 entries), SELinux Enforcing, 0 failed units, 0 DCP crashes, 0 DCP warm-restart failures.
- **DT:** `aux@29c260000` and `aux@29c264000` (`apple,t6050-dptx-aux`) present and enabled.
- **AP AUX pre-HPD read:** still fails: `MST probe (ap-aux ATC1 dfp=0): DP_DPCD_REV(0x000) read incomplete/failed: -5` (status `sta=0x3 ch=0x1 rx=0x1 buf=0x1`). The route-enable fix did not change the result. Cause unconfirmed.
- **DCP-side DPCD read:** `dpcd_rev=0x12 mstm_cap=0x00 mst_cap=0` (sink reports no MST capability), same as Trial #1.
- **DRM outputs:** one external output, `card1-DP-2` connected and enabled (12 modes, 128-byte EDID, 1920x1080@60 over 2 lanes at 8.1 Gb/s); `card1-eDP-1` enabled; all other DP and HDMI connectors disconnected. Physical number of monitors on the hub unconfirmed (no visit).

## Saved Return

- Return boot `97f125b9-bbf2-4e30-b881-fcb0836431c0` at 20:59:38; DP-MST's restore record read `boot_success=0` immediately after boot.
- Owner check 21:22:41: `boot_success=1`, `next_entry` empty, `systemctl is-system-running` = running, 0 failed units, no `aura-try` / `edgetry.bin`, `boot-ctxr.bin` `78f374d3`.
- Owner check 22:08 and HANDSON-DRIVER SSH 22:09: saved hashes match, no trial kernel/modules/BLS entry or timers left, DP-2 (12 modes) and eDP-1 (26 modes) enabled. DP-MST's stale locks released by the owner at 22:08 (DP-MST lane had exited).

Not tainted: our own counters and kernel log lines (no firmware strings quoted).
