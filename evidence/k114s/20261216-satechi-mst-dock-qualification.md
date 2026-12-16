# Lab MST Dock Qualification (Satechi 13-in-1 USB-C Slim Hub) & K114s SST Baseline

- **Date:** 2026-12-16
- **Hub under test:** Satechi 13-in-1 USB-C Slim Hub (single USB-C host plug; DisplayPort 1.4 + HDMI 2.0 + HDMI 1.4 outputs; no model/serial printed on underside).
- **Reference host (x86 Linux, i915):** Lenovo Yoga (`Linux 7.3.8-arch1-1`, `boot_id=2c18f777`, `0` failed units; `intel_pmc_mux` + `typec_displayport` loaded for USB-C DP Alt Mode).
- **Apple Silicon baseline target:** K114s (MacBook Pro 14" M5 Pro, T6050) running saved `7.3.0+` (`apple-dcp` + `drm/asahi`).

## 1. x86 Linux (i915) Qualification on Lenovo Yoga

AUX device: `/dev/drm_dp_aux2` (`AUX USBC3/DDI TC3/PHY TC3`), connector `card1-DP-2` (2-lane DP + USB 3.2 split).

### Single sink attached (HDMI: Elgato capture, 1920x1080@60)
- `DPCD 0x000..0x00F`: `12 14 c2 81 01 1d 01 81 38 2d 04 00 00 00 81 00`
  - `DP_DPCD_REV` (`0x000`): `0x12` (DP 1.2)
  - `DP_MAX_LINK_RATE` (`0x001`): `0x14` (HBR2, 5.4 Gbps/lane)
  - `DP_MAX_LANE_COUNT` (`0x002`): `0xc2` (2 lanes, enhanced framing + TPS3)
  - `DP_DOWNSTREAMPORT_PRESENT` / `DP_DOWN_STREAM_PORT_COUNT` (`0x007`): `0x81` (1 downstream port reported)
- `DP_MSTM_CAP` (`0x021`): `0x00` (MST **not** advertised; hub operates in single-stream pass-through).
- `DP_BRANCH_OUI` (`0x500..0x502`): `00:e0:4c` (Realtek), `DP_BRANCH_DEV_ID` (`0x503..0x508`): `44 70 31 2e 34 00` (`"Dp1.4"`), `DP_BRANCH_HW_REV` / `FW_REV` (`0x509..0x50b`): `10 83 01`.

### Two sinks attached (HDMI: Elgato 1920x1080@60 + DisplayPort: MSI MPG 325CQRXF 2560x1440), no replug
- `DPCD 0x000..0x007`: `12 14 c2 81 01 1d 01 82` (`DOWN_STREAM_PORT_COUNT` flips `1 -> 2`).
- `DP_MSTM_CAP` (`0x021`): `0x01` (**MST advertised**, bit 0 set).
- `DP_SINK_COUNT` (`0x200`): `0x42` (2 sinks).
- DRM connectors (`i915`, witnessed on `2c18f777`):
  - `card1-DP-6`: `connected` (MST child stream 1)
  - `card1-DP-8`: `connected` (MST child stream 2)
  - Two independent MST streams active over the single USB-C cable.

**Qualification verdict:** Confirmed working DisplayPort MST branch hub (Realtek `00:e0:4c` `"Dp1.4"`). Two downstream sinks must be attached for the hub to advertise `DP_MSTM_CAP` bit 0 (`0x01`); with one sink it falls back to SST pass-through (`0x00`).

## 2. K114s (M5 Pro, T6050) Saved-Kernel SST Baseline

Same Satechi hub and same two sinks (Elgato HDMI + MSI DisplayPort) moved to K114s `typec port1` on saved `7.3.0+`:
- Type-C: DP Alt Mode entered (`partner altmode svid ff01 active=yes`; USB billboard reports `DisplayPort mode 0 configured`).
- `apple-dcp` external link (`ext 1`): HBR3 x 2 lanes (`8100 Mb/s`, DSC off), 12 modes, single EDID `14e1:0001` (Elgato), mode `1920x1080@60`.
- DRM: single external connector `card1-DP-2` (`connected`, `1920x1080`).
- Physical display output (visual check): both the Elgato capture and MSI DisplayPort monitor light up with the **cloned** `1920x1080@60` SDR stream (hub in SST mirror mode). No MST topology management or independent second stream is active on the current DCP path.
