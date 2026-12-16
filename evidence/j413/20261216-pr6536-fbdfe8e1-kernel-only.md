# j413 (MacBook Air 13" M2, T8112) — linux#6536 exact-head kernel-only SEP attestation row

- **Date:** 2026-12-16 19:33–19:44 AEDT
- **PR & exact head:** `aurora-silicon/linux#6536` at `fbdfe8e19eb1c28fadd2983c6ae999c18b955edd`
- **Build & artifact:** `aurora-silicon/cloud-build` run `49728432514` (`7.3.0-aurora-6536v5`, `Image` `90881d5bab389a6a...`, `t8112-j413-fw27.dtb` `97e392c138a853e1...`, `t8112-j413.dtb` `eee308fd78fd4058...`, `5,948` modules, `apple-sep.ko` `c17d68166d4287b2...`)
- **Saved firmware & Stage 1/2 (untouched):** Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-8785b07e4bf4` (`/boot/efi/m1n1/boot.bin` `96639195b2caa569...`), macOS OS/system firmware `27.2/27.2`, iBoot `mBoot-20457.41.3`.
- **Mode:** One-shot kernel-only trial on saved Stage 2 (`handoff_active=0` expected; no Stage 2 swap, no sound, no default startup change; deadman armed and disarmed before restore).
- **Privacy:** Serials, ECIDs, hostnames, and raw DER/PNON blobs omitted (retained privately under `0700` on the buildbox).

## Trial Boot & `/dev/sep-attest` Verification (`PASS`, `29/29`)

- **Trial boot:** `boot_id=5a9165f8-ea1f-4a6b-abc8-de3b060e28ae`, `uname=7.3.0-aurora-6536v5`, returned in `34 s` (`19:37:47` -> `19:38:21 AEDT`), `SELinux=Enforcing`, `failed_units=0`, `AC=1`, `battery=100%`, `wld0:wifi:connected`, `next_entry=` empty (one-shot consumed), `saved_entry=94373803a51445d0ac819938bea1778a-7.3.0+`.
- **Kernel journal (`journalctl -b -k`, `970` lines):** `0` Oops / BUG / Call Trace / panic lines, `0` SELinux AVC denials; `apple_sep` ready in `3,116 ms` (`12` endpoints: `cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac`, key store open, Touch ID restored `1` enrolled identity across reboot).
- **Device permissions & ABI v1 (`ATTEST_INFO_CMD`):**
  - `/dev/sep-attest`: mode `0600`, `root:root`; non-root open refused with `EACCES` (`errno=13`).
  - `version=1`, `sks_ready=1`, `pnon_available=1`, `machine_refkey_present=1`, `handoff_active=0`, `csr_locked=0`, `mbl_len=0`.
- **PNON reads:**
  - Allowed tags: `0x26` (`4,132 B`, `hrPB`), `0x36` (`16,420 B`, `hrPB`), `0x3e` (`36 B`, `hrPB`) — all `PASS`.
  - Disallowed tags: `0x00`, `0x0e`, `0x37` — all rejected with `-EINVAL`.
- **Measured boot log read (`ATTEST_MBL_READ_CMD`):** returned `-ENODATA` (`PASS`, expected on kernel-only saved Stage 2 without `/chosen/aurora,sep-handoff`).
- **DAK CSR & SPKI (`ATTEST_DAK_CSR_CMD` / read-only SPKI):**
  - Valid nonces: `16 B` (`1,353 B` DER) and `32 B` (`1,370 B` DER) — both `PASS`, returned nonce matches.
  - Invalid nonce lengths: `15 B`, `33 B`, `48 B`, `49 B` — all rejected with `-EINVAL`.
  - DAK SPKI read-only: `120 B` (`PASS`).
  - SEP files unchanged across probe; remote temp directory removed and verified; boot ID unchanged (`5a9165f8`) at probe end.
- **Offline cryptographic verification (`aurora-platform#99` `sep_stage1/verifier.py` via `verify-sep-capture.py`):**
  - `16 B` capture: **`ACCEPT`** — `4/4` ECDSA signatures verified (`osk_blob_by_dak_spki`, `aa_blob_by_dak_spki`, `self_blob_by_self_spki`, `outer_tbs_by_osk_spki`).
  - `32 B` capture: **`ACCEPT`** — `4/4` ECDSA signatures verified (`osk_blob_by_dak_spki`, `aa_blob_by_dak_spki`, `self_blob_by_self_spki`, `outer_tbs_by_osk_spki`).
  - **Honest scope limit:** `x509_dcrt_chain=NOT RUN` (no Apple BAA `dcrt.der` or external BAA root anchor is available on a Linux-only host).

## Saved Return & Separate Observation

- **Restored saved boot:** `boot_id=03c84184-6700-409c-8439-84caab802535`, `uname=7.3.0+`, `os_fw=27.2`, `sys_fw=27.2`, `stage2=dev-8785b07e4bf4`, `saved_entry=94373803a51445d0ac819938bea1778a-7.3.0+`, `next_entry=` empty, `boot_success=1`, `SELinux=Enforcing`, `AC=1`, `battery=100%`, `wld0:wifi:connected`, `/boot` `317 MiB` free, `/boot/efi` `198 MiB` free.
- **Cleanup & saved integrity:** All four trial paths (`/boot/vmlinuz-7.3.0-aurora-6536v5`, `/boot/initramfs-7.3.0-aurora-6536v5.img`, `/lib/modules/7.3.0-aurora-6536v5`, trial BLS entry) removed and verified absent; all six saved file hashes (`boot.bin`, `boot.bin.pre-edge-p07adaadd-j413-1753`, `vmlinuz-7.3.0+`, `initramfs-7.3.0+.img`, `aurora.ko`, saved BLS entry) match pre-trial `saved-before.txt` byte-for-byte.
- **Separate saved-return observation (not part of the 29/29 trial checks):** At `19:42:43 AEDT` during saved `7.3.0+` return, `speakerguardd-v2-switchtest.service` hit a `StartPost` timeout (`failed_units=1` at the exact instant of the restore script's post-return snapshot, causing the restore runner to exit `rc=4` before writing its marker; root cause unconfirmed). Two seconds later at `19:42:45 AEDT`, systemd cleared the condition and `speakerguardd-v2.service` transitioned to `active (running) supervising` without manual intervention, leaving `failed_units=0` and all core services (`speakerguardd-v2`, `gdm`, `NetworkManager`, `bluetooth`, `aurora-sep`) active on independent readback.
