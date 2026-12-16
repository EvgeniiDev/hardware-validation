# J615 (MacBook Air 15" M3, T8122) — `linux#6536` (`fbdfe8e19eb1`) `/dev/sep-attest` Hardware Validation

- **Date:** 2026-12-16
- **Board:** `apple,j615` (`apple,t8122`, MacBook Air 15" M3)
- **PR / Commit:** `aurora-silicon/linux#6536` at exact head `fbdfe8e19eb1c28fadd2983c6ae999c18b955edd`
- **Build:** Hosted `aurora-silicon/cloud-build` run `49728432514` (artifact `16974891282`), `kernel.release=7.3.0-aurora-6536v5`, `vmlinuz` `90881d5bab389a6a`, `5,948` modules (`SELinux` dry-run drift `0`), `apple-sep.ko` `c17d68166d4287b2`
- **Stage 2 / Firmware:** Kernel-only one-shot on saved Stage 2 `dev-8785b07e4bf4` (`35147ed8e0be8355`, not stock `b21.1`, no `#883`), OS/system firmware `27.2/27.2`, default cmdline, silent, zero sleep
- **Trial boot:** `64a74d6f-b9f1-44b2-b90e-7817b96d516a` (up in 32 s, `SELinux=Enforcing`, `FAILED=0`, `next_entry` consumed, `/dev/sep-attest` `0600 root:root`)

## Probe & Verification Results

All 29 field checks (`grade-6536.py`) and both ECDSA verification suites (`verify-sep-capture.py`) passed on the same boot (`64a74d6f`):

- **Device permissions:** `/dev/sep-attest` mode `0o600` (`0:0`), non-root open refused (`EACCES`, `errno=13`).
- **`SEP_ATTEST_GET_INFO`:** `version=1`, `sks_ready=1`, `pnon_available=1`, `machine_refkey_present=1`, `handoff_active=0` (expected on saved Stage 2 `dev-8785b07e4bf4`), `csr_locked=0`, `mbl_len=0`.
- **`PNON` reads:** valid selectors `0x26` (`4,132 B`, `hrPB`), `0x36` (`16,420 B`, `hrPB`), `0x3e` (`36 B`, `hrPB`) succeeded; invalid selectors `0x00`, `0x0e`, `0x37` refused (`EINVAL`).
- **`MBL` read:** refused (`ENODATA`) with `mbl_len=0` on saved Stage 2.
- **`DAK` attestation & SPKI:**
  - `16 B` salt: `1,353 B` DER returned -> **`ACCEPT` (`4/4` ECDSA signatures verified, `tbpm_match=True`, `chip_match=True`, `nonce_match=True`, `tamper_rejected=True`)**.
  - `32 B` salt: `1,372 B` DER returned -> **`ACCEPT` (`4/4` ECDSA signatures verified, `tbpm_match=True`, `chip_match=True`, `nonce_match=True`, `tamper_rejected=True`)**.
  - Invalid salt lengths `15 B`, `33 B`, `48 B`, `49 B` all refused (`EINVAL`).
  - Read-only SPKI fetch succeeded (`120 B`); SEP files unchanged.
- **Scope note:** Apple X.509 `dcrt.der` chain check was NOT RUN; raw JSON/DER/SPKI/PNON bytes are redacted from this public record.
- **Kernel journal (`journalctl -b -k`):** `1,072` lines, `0` warnings/oops/BUG/SEP errors, `SELinux=Enforcing`, `0` failed units, remote scratch removed (`REMOTE_SCRATCH_ABSENT=YES`).

## Restoration

Restored to saved `7.3.0+` (`boot_id=93961642-a667-4f2d-9440-6575165de25e`, up in 31 s). Confirmed `ALL_CREATED_PATHS_ABSENT=YES`, `TRIAL_FILES=0`, `GUARD_FILES=0`, `DEADMAN_STATE=inactive`, `boot_success=1`, `next_entry` empty, `/boot` `493 MiB` free, `/boot/efi` `249 MiB` free, `SELinux=Enforcing`, `0` failed units, `/dev/sep-attest` absent on saved `7.3.0+`, and all four saved boot hashes unchanged (`vmlinuz` `8797f741`, `initramfs` `b68539b4`, `stage2.bin` `35147ed8`, `boot.bin` `ac4bd9b3`).
