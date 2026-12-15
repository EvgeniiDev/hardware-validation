# J316s (MacBook Pro 16" M1 Pro, `apple,t6000`, G13S C0) — Hosted `07adaadd88ab` (`2a26332f` + `#6253`) Witnessed 27.2 GPU Qualification (`2026-12-15`)

- **Scope:** Standalone witnessed Stage 2 EFI-marker trial of the hosted `07adaadd88ab` stable candidate on OS/system firmware `27.2`. Kept separate from the saved default `488bd03352d9` (`status/j316s.yml` retains `gpu: partial` for the earlier saved-kernel cold-boot device loss until a qualifying EDGE kernel promotes to saved default).
- **Source & Build:** `aurora-silicon/linux@07adaadd88abfb8a267ce1dbe38487df10395319` (`2a26332f` + `#6253`), hosted ARM64 `cloud-build` run https://github.com/aurora-silicon/cloud-build/actions/runs/49415514144 (`7.3.0+`).
- **Verified Kit Digests (`SHA256SUMS` + `DERIVED.sha256`):**
  - `vmlinuz-7.3.0+`: `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37`
  - `aurora.ko` (stripped): `f91c8d40a39fbdb05dc73c0385e95980f26bc9a245dec2763b167145a5cf521f`
  - `t6000-j316s.dtb`: `023dc047b61ac5cc95f7578e9067311c20631cd5ce365bcd0ab9a1c8faaf8551`
  - Stage 2 `aura.bin` (`dev-8785b07e4bf4`): `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`
  - Composed trial Stage 2 (`m1n1/edgetry.bin`, `4738988` bytes): `0096324e9263dd7139ce94bb1b7d4c39ba3614461c48155d320ef80e00ed3886`

## Three-Boot Chain

1. **Saved Before:** `boot_id=53a4fdd3-4559-4ea2-82fa-35ad6cfe8130` (`7.3.0-488bd03352d9-49145209430.1-aurora-edge`, Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-0b0660152462`, `os_fw=27.2`, `sys_fw=27.2`, default & next Aurora, `boot_success=1`, empty `next_entry`, ESP `boot.bin` `edf891c02165b74559cfba4075798f8ad716a5c21be74986556daf9a35c4a1f9`, `/boot/grub2/custom.cfg` `5024bab1aae61311067d6e41d097e60e83a777bd47559bd72b0691f2ca22f2b2`, `Enforcing`, `0` failed units).
2. **Witnessed Trial:** `boot_id=fc06701a-4a5b-4d0c-83e4-c397176cc3bc` (`7.3.0+`, Stage 2 `dev-8785b07e4bf4`, `os_fw=27.2`, `sys_fw=27.2`, `aurora,trial=m1n1/edgetry.bin`, exact 2-line spent `/boot/efi/aura-try` `spent` / `m1n1/edgetry.bin`, `/boot/efi/m1n1/edgetry.bin` `0096324e9263dd71...`, saved `boot.bin` unchanged `edf891c02165...`, installed `vmlinuz-7.3.0+` `8797f7419806...` & `aurora.ko` `f91c8d40a39f...`, `Enforcing`, `0` failed units, `0` SELinux AVCs, `0` GPU faults).
   - *Prior refused arm preserved:* At `15:02:43 AEDT`, the pre-arm package-manager guard refused to arm (`GUARD OFF`, zero EFI writes, zero reboot) while `dnf-makecache.service` logged four entries `15:02:42.920–43.337` and exited cleanly at `15:02:43.383`. Both saved (`5945/5945`) and trial (`5946/5946`) module trees matched their archives with zero newer files; exact triggering PID was unconfirmed, and the retry reused the arm reference before rebooting at `15:03:45 AEDT`.
3. **Restored Saved:** `boot_id=8ecb54b8-935a-49d5-b778-59acc8a75d47` (`7.3.0-488bd03352d9-49145209430.1-aurora-edge`, Stage 2 `dev-0b0660152462`, `trial=none`, `os_fw=27.2`, `sys_fw=27.2`, saved ESP `boot.bin` `edf891c02165...` and `/boot/grub2/custom.cfg` `5024bab1aae6...` unchanged, `/boot/efi/aura-try`, `/boot/efi/m1n1/edgetry.bin`, `/boot/*7.3.0+*`, and `/lib/modules/7.3.0+` all absent, `boot_success=1`, empty `next_entry`, `Enforcing`, `0` failed units, `0` AVCs). All four machine lock aliases were held continuously through independent post-restore verification and released at `15:15:48 AEDT`.

## GPU Verification Results (Installed vs Overlay Kept Separate)

All 16 `gpubench-vk` runs returned `status=ok` and `check.valid=true` with `0` GPU faults:

- **Installed Fedora 45 Mesa (`/usr/lib64/libvulkan_asahi.so`, `VK_LOADER_DEBUG=driver` verified):**
  - `render.light` depth 4 (`kind=tri`, pool coherency): **3/3 PASS** (`submits=3104, 4079, 4212`, exact CRC 3/3).
  - `compute.heavy` depth 4 (**3/3**, `submits=160, 160, 160`) + depth 1 (**3/3**, `submits=224, 227, 225`): **3/3 `outcome="good"`** (`rows=["pass","pass","pass","pass"]`).
- **Separate Mesa `1f64fff6` overlay (`/run/pr6246-gpu/overlay/usr/local/lib64/libvulkan_asahi.so`, SHA-256 `bef825e680a327a91fa3f4b7cb101d03aee8141d8481e01c86bd024486bb5ab3`, `VK_LOADER_DEBUG=driver` verified):**
  - `render.light` depth 4 (`kind=tri`, pool coherency): **3/3 PASS** (`submits=2927, 3167, 2870`, exact CRC 3/3).
  - `compute.heavy` depth 4 (**3/3**, `submits=160, 160, 160`) + depth 1 (**1/1**, `submits=241`): **1/1 `outcome="good"`** (`rows=["pass","pass","pass","pass"]`).
