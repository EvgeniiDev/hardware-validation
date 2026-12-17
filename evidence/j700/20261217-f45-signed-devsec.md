# J700 (MacBook Neo, T8140) — Signed F45 Testing Device Security & 27.2 Saved Checks

**Device Security is working on the default 27.2 Fedora 45 installation.** After upgrading `fwupd` and `gnome-control-center` from the signed Fedora 45 Testing repository (with no kernel, Aura, Stage 2, Mesa, or audio package changes and no reboot), `fwupdmgr security --force --json` reports all 19 distinct Apple Silicon / host security attributes cleanly.

## Environment

- **Date:** 2026-12-17 22:51 AEDT
- **Board:** `apple,j700` / `apple,t8140` (MacBook Neo, A18 Pro)
- **Kernel:** `7.3.0+` (`07adaadd88ab`, `vmlinuz-7.3.0+` SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`)
- **Firmware / Boot:** OS/system FW `27.2`, Aura Stage 2 `dev-8785b07e4bf4` (`boot-ctxr.bin` SHA-256 `b54decfbe057b65d5fb747fcb3c7fe46fefbfa4ace641703abc21ae4698213fa`), boot `50835019-0402-40d5-9cbc-f8cce9b1d4c4`, `saved_entry` unchanged, `next_entry` empty, `boot_success=1`, SELinux `Enforcing`, `0` failed units.
- **Upgraded packages (signed Fedora 45 Testing):**
  - `fwupd-2.1.10-1.fc45.aurora4.aarch64` (plus `fwupd-plugin-uefi-capsule-data`, `fwupd-plugin-modem-manager`)
  - `gnome-control-center-51.1-1.fc45.aurora8.aarch64` (plus `-filesystem`)
- **Unchanged packages:** `aurora-sep-1-39.fc45.noarch`, `mesa-aurora-vulkan-drivers-26.3.0-46.fc45.aurora.aarch64`, `speakerguardd-v2` `0.75`.

## Device Security Result

- `fwupdmgr security --force --json` returned 20 `SecurityAttributes` covering 19 unique `AppstreamId`s (`Host Security ID: HSI:INVALID:arch[aarch64] (v2.1.10)`):
  - **Runtime:** `org.fwupd.hsi.Kernel.Swap=enabled`, `org.fwupd.hsi.Apple.Sep=found`, `org.fwupd.hsi.Apple.Stage1Manifest=found`, `org.fwupd.hsi.Fwupd.Plugins=not-tainted`, `org.fwupd.hsi.Kernel.Tainted=not-tainted`, `Apple.BootChain=not-enabled`, `Apple.FullSecurity=not-enabled`, `Linux.RootLuks=not-enabled`, `Apple.Stage2=not-found`, `Apple.CtrrPolicy=not-enabled`, `Kernel.Lockdown=not-enabled`, `Uefi.NxCompat=not-enabled`, `Uefi.SecureBoot=not-enabled`.
  - **HSI-1..3:** `Uefi.BootserviceVars=locked`, `Bios.CapsuleUpdates=not-enabled`, `Tpm.Version20=not-found`, `Iommu=enabled`, `Mtd.Locked=not-supported` (two SPI NOR devices), `Uefi.MemoryProtection=locked`.
- Before/after boot ID, `vmlinuz-7.3.0+` hash, `boot-ctxr.bin` hash, `saved_entry`, `next_entry`, SELinux `Enforcing`, and `0` failed units were identical.
- These individual attributes report the system's live state; opt-in Secure Boot enforcement and measured boot attestation are tracked separately under `secure-boot` and `boot-attestation`.

## Silent 27.2 Subsystem Re-checks (Same Boot)

Refreshed from the 26.6.2 control receipt (`rtb1-90175092.txt`) back to live 27.2 firmware evidence (combined with the 2026-12-16 27.2 functional run in [20261216-edge-07adaadd-8785b07e.md](20261216-edge-07adaadd-8785b07e.md)):

| Feature | 27.2 Result on `07adaadd88ab` (2026-12-17) |
| --- | --- |
| `ane` | `/dev/accel/accel0` present, `ane_t6021` bound (200/200 H17 execute pass in `20261216-edge-07adaadd-8785b07e.md`). |
| `battery` | `macsmc-battery` `Full`, `100%`, `4.410 V`, `charge_control_end_threshold=100`. |
| `bluetooth` | Controller powered `yes`, `0` Bluetooth/HCI errors in dmesg. |
| `mics` | Silent capture enumeration: `AppleJ700Mic` (`hpai` HQAI + `lpai` LPMic) and PipeWire source `MacBook Neo Microphone raw array (internal)` present (no playback; full capture in `20261214-edge-735485e6-media.md`). |
| `nvme` | `APPLE SSD AP0512Z 465.9G`; 16 MiB `O_DIRECT` write + readback SHA-256 MATCH. |
| `sensors-aop` | `iio:device0` (`aop-sensors-als`) bound and readable (`raw=0` under dark cover). |
| `sep` | `aurora-sep status` ALL PASS (`T8140/J700`, `aurora-sep 1-39`, warm bootstrap, `variant5`, 12/12 endpoints, `keystore open`, `keybag present`, `xart enabled`, `os-identity explicit`, `os-uuid-pin present`, `hwrng` live 32 B + `/dev/hwrng` 32 B, `touchid ready`, `aurora-sep-ready active/success`, 0 errors/warnings). |
| `smc` | `macsmc_hwmon` / thermal sensors: 100 `temp*_input` channels active. |
| `usb-pd` | `tps6598x-source-psy-1-0c` `online=1 type=C [PD]`, `macsmc-ac` `online=1 Mains`. |
