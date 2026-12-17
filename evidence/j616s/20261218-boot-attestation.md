# J616s boot attestation on 18 December 2026

**Partial.** Both trial challenges passed on the paired boot with a sealed log. The kernel-only trial confirmed that valid signatures alone cannot satisfy the measured boot verifier. The [previous paired diagnostic trial](20261217-boot-attestation.md) used a different Stage 2 and kernel.

## Kernel-only control

The one-time boot used [Linux #6705](https://github.com/aurora-silicon/linux/pull/6705) at `c8ac7b988c5a487da6bf1caf6f09560b988ffa2d` and Aura `1.0.0b21-ga50b4a4c`. The SHA-256 of the kernel was `8ac8a5cab9acd21c1abeddbc6c6fa8da9a2d66b80ab925c69622b7b60d753bba`. The trial booted `7.3.0-aurora-6705` with SELinux enforcing and zero failed units.

The probe matched the trial boot ID. Linux attached to the SEP without a Stage 2 handoff. The device was root-only and denied access to an unprivileged caller. The measured boot log read returned ENODATA. The lab key matched the previous J616s capture.

| Trial nonce | Signature checks | Strict check without log | Earlier J616s log substituted offline |
|---|---|---|---|
| 16 bytes | 4/4 passed | Rejected | Rejected, slot absent |
| 32 bytes | 4/4 passed | Rejected | Rejected, slot absent |

Both substitutions used the genuine log from a previous boot of this Mac. The current signed data lacked its slot. The paired classifier therefore failed as expected on this control. The saved kernel returned on a distinct boot with boot success set. After cleanup the saved snapshot and guard state matched preflight, the trial paths were absent and the next entry was empty.

This trial establishes no default boot acceptance, remote freshness or Apple-backed proof of key origin. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Paired boot

The second trial kept the kernel, boot entry, device tree and U-Boot unchanged. Aura `dev-c0f172cdac44` supplied the handoff. The staged files were hashed before reboot. On the new boot the candidate and entry hashes matched, the one-time marker was spent, SELinux was enforcing and zero units failed.

| Input | SHA-256 |
|---|---|
| Aura | `2525a0b2dfd49fdd49f8e42d2a121cf54ab756e837d504e04cf9e062d5113e18` |
| Device tree | `78500773f986398afb351e3d45c62b8ae848de2b2b59922cbff6cdf28c4a35d7` |
| U-Boot | `34df061ce229c79a0b5b1ae48b5cb193881bc3a7f9d947952f0847e23799c89d` |

The root-only probe reported an active handoff, a locked slot and a 728-byte measured boot log. The lab key matched the earlier J616s capture. Both collector-generated challenges (16 and 32 bytes) passed four signature checks each, the sealed log check, the device tree and U-Boot comparisons and a test CoRIM round trip.

| Offline control | Refusals | Check |
|---|---|---|
| Changed nonce | 2/2 | Signed challenge mismatch |
| Earlier J616s log | 2/2 | Sealed digest mismatch |
| Wrong device tree witness | 1/1 | Device tree hash mismatch |
| One changed U-Boot witness byte | 1/1 | U-Boot hash mismatch |

The log's kernel field measures U-Boot. These offline changes do not establish Linux image, command line or module enforcement. One fingerprint enrolment was visible. This trial did not exercise fingerprint authentication, suspend or hibernation.

## Fresh remote challenge

On the same paired boot, the buildbox generated a new 32-byte nonce and streamed the collector over SSH once. The buildbox verifier accepted the response in **1.35 seconds**. It used the previously recorded J616s public key and the device tree and U-Boot witnesses recorded before the trial. All four signature checks and the test CoRIM round trip passed.

An independent replay confirmed that the quote and nonce differed from the earlier probe while the 728-byte measured log and booted policy matched. Seven offline substitutions against this fresh response were rejected.

| Substitution | Refusals |
|---|---|
| Changed nonce or earlier probe nonce | 2/2 |
| Another Mac's public key or booted policy | 2/2 |
| Previous J616s boot log | 1/1 |
| Wrong device tree or U-Boot witness | 2/2 |

This tests remote freshness for a one-time SEP CSR trial over a lab connection. The verifier relies on prior lab enrolment. It does not establish Apple-certified key origin, resistance to a malicious owner, a TPM 2.0 quote or a release-signed reference manifest. The saved installation still needs its own attestation run.

## Saved return after the paired trial

The Mac returned to the saved kernel on a distinct boot. Boot success was set, the next entry was empty, SELinux was enforcing and zero units failed. The saved boot snapshot and guard state matched preflight after the trial files were removed.

## Repeat paired boot after two deep resumes

Before preflight, the lab signed a one-hour ES256 reference manifest using the preceding paired trial's image hashes and an earlier policy observation. The lab recorded the SHA-256 of the signed CoRIM as `a63c87868c85873e587c033df2180fd9d8d8bc109ebfc2be5fd1cc5074bde78f`. Independent checks before arming matched the staged image, device tree, U-Boot, kernel and boot entry to the preceding paired trial.

| Deep cycle | Journal interval (AEDT) | Success counter | Failures |
|---|---|---|---|
| 1 | 03:10:07–03:10:24 | 0 → 1 | 0 |
| 2 | 03:16:05–03:16:23 | 1 → 2 | 0 |

The boot ID stayed constant. The SEP handoff and one fingerprint enrolment remained visible. Both intervals covered the scheduled RTC alarm. Neither journal identified the wake source.

After the second resume, the probe generated new 16-byte and 32-byte challenges. Both quotes passed all four signature checks with the earlier lab public key. The sealed 728-byte log matched the five expected SHA-384 values and verdicts. Changing the expected digest of each event in turn caused five refusals.

The previous-stage event reported an unsigned next stage. Stage 2 reported policy off, state unverified and development flavour. The kernel event measured U-Boot. This checks post-resume lab attestation with a disposable publisher key. It establishes neither a fresh remote challenge after resume nor enforcement of a signed Linux image. Physical tamper tests and release admission remain open.

The saved kernel returned on a distinct boot. The one-shot marker and candidate were absent. After cleanup the default boot and guard snapshots matched preflight, the next entry was empty, SELinux was enforcing and zero units failed.
