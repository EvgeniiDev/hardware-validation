# J413 (MacBook Air 13" M2, `apple,t8112`, G14G B0) — Witnessed EDGE `240a807d` Stage 2 Trial Interrupted (`2026-12-15`)

- **Scope:** Standalone witnessed Stage 2 EFI-marker trial (`edge-240a807d-s1r2`) of `aurora-silicon/linux@240a807d22a510d62d15d565683de1136839c2eb` (`7.3.0-64.fc45.aurora.aarch64`, Fedora 45 RPM extract from `aurora-silicon/fedora-aurora` run https://github.com/aurora-silicon/fedora-aurora/actions/runs/49452552627 artifact `16841258925`) paired with hosted Mesa `b1866b40098ce17927a7673756095c72dc4e79dd` overlay (https://github.com/aurora-silicon/mesa/actions/runs/49471403156 artifact `16849345149`) on OS/system firmware `27.2`. Kept strictly separate from saved default `735485e60c8c` (`status/j413.yml` retains `gpu: working` on the saved kernel).
- **Outcome:** **Interrupted / NO-GO** — trial boot `52e824e6-38fa-4f68-8390-bb800068fa2a` unexpectedly reset during the `run` phase before any GPU benchmark or overlay readback completed, and fell back cleanly via the spent marker to saved `735485e60c8c`. Stage 2 EDGE series halted immediately (no retries, no J473/J316s trials, no promotion).

## Verified Input Digests

- Kernel archive (`rpm-f45-kernel-aurora`, artifact `16841258925`): outer ZIP SHA-256 `d4f833da2d0a64fcad0034ec537d977f5fac4589577f3ff46d4c9d362a391ea6` (`332,811,935` B), `5/5` RPMs verified against `kernel-aurora.json`, `DERIVED.sha256` `151/151` OK, `2,008` `.ko` modules verified.
  - `vmlinuz-7.3.0-64.fc45.aurora.aarch64`: `20142b3017a82b2d404a257adb5ab571570dc3b42ed140b34caf310e565c839a`
  - `aurora.ko`: `062429634cf0fe42672a63d116c89abd4d5335e0938bc6488bc3cbc25a7c9608`
  - `appledrm.ko`: `163b10cb28e7fb59d9ba1669bdd9649ad391246e0cda6d14c0d2008b208ec3d7`
  - `t8112-j413.dtb`: `eee308fd78fd4058696f11bffcd020873c13f2c92e8e6b4124350414f42180db`
  - `t8112-j413-fw27.dtb`: `97e392c138a853e1b96fed06a28620197f669c10f51a385e7896bbb43bb736ef`
- Stage 2 `aura.bin` (`dev-8785b07e4bf4`): `03e90f8dae614df5e1bdb56faaf06d9b73430a538ad9e66201935e20d4b13100`
- Composed trial Stage 2 (`m1n1/edgetry.bin`, `14,796,797` B): `0017bb39b9f18be454cba9e1b76b2b0781ec3c75b7066a213fa1c609bdef9828`
- Staged Mesa overlay (`b1866b40098ce17927a7673756095c72dc4e79dd`, not reached before interruption): tarball SHA-256 `419dc8fbe3554c800292e71cd1196f099eaaaeb295d52515b0cffb0593afceab` (`libvulkan_aurora.so` `a6f21695...`, `libgallium-27.0.0-devel.so` `a9caf2a6...`).

## Three-Boot Chain

1. **Saved Before (`stage`):** `boot_id=f48cb8e3-b40b-4fee-9d88-e9d87ba5971f` (`7.3.0-735485e60c8c-49092825627.1-aurora-edge`, Stage 2 `dev-048369eb64c8`, `os_fw=27.2`, `sys_fw=27.2`, default & next Aurora, `boot_success=1`, empty `next_entry`, ESP `boot.bin` `e81d661e20bb8dc2cd7fdd5a47d75f9b70e046773244c7f1f0193afc9d0036e5`, `Enforcing`, `0` failed units).
   - *Prior read-only pre-check stop preserved:* Initial runtag `edge-240a807d-s1` exited before composing or writing any files on pre-existing `/boot/efi/m1n1/boot.bin.pre-edge-p12132312-735485e6`; all locks were released and runner updated to enforce exact `/boot/efi/m1n1/*` directory invariance under fresh runtag `edge-240a807d-s1r2`.
2. **Witnessed Trial (`arm` + interrupted `run`):** `boot_id=52e824e6-38fa-4f68-8390-bb800068fa2a` (`7.3.0-64.fc45.aurora.aarch64`, Stage 2 `dev-8785b07e4bf4`, `os_fw=27.2`, `sys_fw=27.2`, `chosen/aurora,trial=m1n1/edgetry.bin`, exact 2-line spent `/boot/efi/aura-try` `spent` / `m1n1/edgetry.bin`, `/boot/efi/m1n1/edgetry.bin` `0017bb39...`, saved `boot.bin` unchanged `e81d661e...`, verified `vmlinuz`, `aurora.ko`, `appledrm.ko`, `hidp.ko`, `uhid.ko`, `Enforcing`, `0` failed units).
   - `run` phase started at `17:11:06 AEDT`.
   - Health snapshot (`b18row.sh info trial`) recorded `17:13:19 AEDT` at uptime `240 s` (`oops=0`, `dart_faults=0`, `kerr_count=2` DCP init props `-2`, `speakerguardd-v2` active).
   - Installed Mesa identity printed (`vulkaninfo --summary`: `Apple M2 (G14G B0)`, `Mesa 26.3.0-devel (git-e186063e44), Borealis`), immediately followed by SSH disconnect (`Connection reset by peer`). No `gpubench-vk` output, no overlay execution, and no panic stack were recorded in that interval.
   - `3,403` retained journal lines on boot `52e824e6` ended at `17:12:37 AEDT` (earlier than the `17:13:19` health snapshot) with no panic, GPU fault, or orderly shutdown signature; `/sys/fs/pstore` was empty.
3. **Automatic Saved Fallback & Witnessed Cleanup (No Extra Reboot):** `boot_id=4f7784cb-ada5-46ae-977b-02ee77c1d028` (`7.3.0-735485e60c8c-49092825627.1-aurora-edge`, first kernel line `17:13:58 AEDT`, Stage 2 `dev-048369eb64c8`, `os_fw=27.2`, `sys_fw=27.2`, `aura-try: marker is spent`).
   - Stage 1 phram (`/dev/mtd0`) logged `[4.166714] pmu: panic counter at /arm-io/nub-spmi0:0e reg f702 was 1, cleared` on return.
   - **Mechanism, exact failing operation, and root cause remain unconfirmed.** (For follow-up triage, the `2a26332f..240a807d` delta includes `#6246` `g14_v27_2.rs`/`gpu/v27_2.rs` changes and Fedora RPM `.config` differs from `cloud-build` `07adaadd` `.config`; neither is proven as the cause here.)
   - Witnessed cleanup removed only this trial's spent marker, `edgetry.bin`, `fleet-edge-trial.conf`, unowned `7.3.0-64.fc45.aurora.aarch64` boot/module files, remote candidate, and trial timers without rebooting.
   - Post-cleanup state verified identical on saved `4f7784cb`: `boot_success=1`, empty `next_entry`, `Enforcing`, `0` failed units, `/boot 317 MiB`, `/boot/efi 198 MiB`, all `/boot/efi/m1n1/*` digests byte-for-byte identical to pre-arm (`boot.bin` `e81d661e...`, backups `1f9fbe57...` & `966f61ce...`). All three lock aliases released after independent verification.
