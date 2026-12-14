# J313 · Internal Touch ID enrolment and verification (2026-12-14)

- **Board:** MacBook Air 13" M1 (`apple,j313` / `apple,t8103`)
- **Aura:** `1.0.0b20-gfaaeed17` (U-Boot `2026.07`)
- **Kernel:** stock Debian `7.3.0-10-aurora`
- **Packages:** `fprintd 1.94.5-4+aurora1`, `aurora-sep 1.28`

## Sensor & Calibration Bring-up
- `apple-mesa spi1.0` bound at `8000000 Hz`, mode 1 (`CPOL=0 CPHA=1`), data-ready IRQ configured.
- `apple_sep 242400000.sep` loaded the Mac's factory calibration directly from `iBootSystemContainer` via its built-in APFS reader (`sensor: apple/mesacal-j313.bin is not packaged; using this Mac's factory calibration from its iBoot System Container`).

## Interactive Enrolment (`fprintd-enroll`)
- Enrolled `right-index-finger` on `/net/reactivated/Fprint/Device/0` (`Apple secure enclave fingerprint sensor (press)`).
- Kernel `apple_sep` recorded:
  - `sbio: user 1000 now has 1 enrolled identity in the enclave`
  - `enrol: opt-in completed user catacomb state Some(7)` / `post-user master catacomb state Some(7)`

## Interactive Verification (`fprintd-verify`)
```text
Using device /net/reactivated/Fprint/Device/0
Listing enrolled fingers:
 - #0: right-index-finger
Verify started!
Verifying: right-index-finger
Verify result: verify-match (done)
```
- Kernel `apple_sep` confirmed `verify: enclave matched identity <redacted> (host index present)`, `scrd: unlock policy after the match: satisfied true, generation 1`, and `sbio: template update persisted (user, then master)`.
