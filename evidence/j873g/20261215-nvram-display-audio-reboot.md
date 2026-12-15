# J873g (Mac mini M6) — NVRAM, Display Audio, Reboot/Watchdog, and HDMI-CEC Probe (2026-12-15)

- **Board:** `j873g` (Mac mini M6, T8152, Stub 27.2)
- **Kernel:** `aurora-silicon/linux@main` `599ff4008dd2` (plus saved `7.3.0-10-aurora` before/after)
- **Aura Stage 2:** `1.0.0b21-g8785b07e` (one-shot trial) / `1.0.0b21` (saved)
- **Attached HDMI sink:** EIZO EV2780 (2560x1440, CTA-861 rev 3 audio block `09 07 07` LPCM 2ch, HDMI VSDB PA `1.0.0.0`)

## 1. NVRAM (`nvram` -> `working`)

- `aurora-nvram` on `/dev/mtd/by-name/nvram` (`/dev/mtd3`) listed 32 existing variables.
- Wrote `system:aurora-hv-test=j873g-ok` on saved `7.3.0-10-aurora`, rebooted into `599ff4008dd2`, and read back `system:aurora-hv-test=j873g-ok` (reboot persistence confirmed).
- Deleted `system:aurora-hv-test` with `aurora-nvram delete`; subsequent read returned `VariableNotFound` and variable count returned to 32.

## 2. Display Audio (`display-audio` -> `working`)

- ALSA exposes `card 8: HDMI [Apple HDMI], device 0: Apple HDMI` and `card 9: USBC [Apple USB-C DisplayPort]`.
- `card 8`: `HDMI/DP Jack = on`, ELD populated with `EV2780` (LPCM 2ch 32/44.1/48 kHz 16/20/24-bit).
- PipeWire exposes `alsa_output.platform-audio-controller-1.HiFi__HDMI1__sink` (`s24-32le 2ch 48000Hz`).
- Pre-sleep silent playback (`aplay -D plughw:8,0 -f S16_LE -r 48000 -c 2 -d 5 /dev/zero`): `rc=0`, 0 XRUNs, 0 errors.
- Deep sleep (`rtcwake -d /dev/rtc0 -m mem -s 6`) resumed with `av_service_connect: starting audio service, plugged:1`, `HDMI/DP Jack = on`, and post-sleep 5 s silent playback `rc=0` (`snd_hwparams_to_dma_slave_config: 0`, `dmaengine_slave_config: 0`).

## 3. Reboot and Hardware Watchdog (`reboot` -> `working`)

- Clean warm reboots (`systemctl reboot`) verified across `599ff4008dd2` trial and saved `7.3.0-10-aurora` boots.
- `/dev/watchdog0` ioctl verification:
  - `WDIOC_GETSUPPORT`: `ident='Apple SoC Watchdog' options=0x8180 fw_ver=0`
  - `WDIOC_GETTIMEOUT`: `30`
  - `WDIOC_SETTIMEOUT(10)` -> `10`, `WDIOC_KEEPALIVE` -> ok, restored to `30`, magic close `'V'` -> `1`.
- Live hardware expiry self-reset: armed `/dev/watchdog0` with `WDIOC_SETTIMEOUT=5` and held fd open unpetted after `sync`. Hardware reset fired cleanly and booted directly back into saved `7.3.0-10-aurora` (`boot_id` changed, Ethernet and Wi-Fi up, 0 failed systemd units). Power-off not exercised remotely.

## 4. HDMI-CEC Probe (`hdmi-cec` -> remains `partial`)

- `/dev/cec0` (`driver=apple-dcp name=32ae00000.display`, `avail_log_addrs=4`, `caps=0x34e`) reports `phys_addr=1.0.0.0` via `GetEdidAttrs`.
- Claiming a playback logical address on the attached EIZO EV2780 (desktop monitor without a live CEC responder) timed out polling LA 4/8/11/12/13 (`tx_status=0x00a0`, `la[0]=255`). Live bus TX/RX remains untested pending a CEC-capable TV/AVR sink.
