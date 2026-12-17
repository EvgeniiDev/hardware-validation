# J615 internal Touch ID reader after the paired diagnostic

The internal reader returned on the saved Fedora 45 boot. At 15:35 UTC on 16 December (17 December in Sydney), fprintd 1.94.5-99.fc45.aurora5 reported one device and identified it as the Apple secure enclave fingerprint sensor. Both biometric device nodes were present and aurora-sep-ready was active.

```text
GetDevices   ao 1 "/net/reactivated/Fprint/Device/0"
Device name  s "Apple secure enclave fingerprint sensor"
```

## Boot history and scope

The previous diagnostic used a logging build of [Linux PR 6536](https://github.com/aurora-silicon/linux/pull/6536) based on `fbdfe8e19eb1` (7.3.0-aurora-6536dbg, kernel digest `8b771bfb6158`) and Aura Stage 2 `1.0.0b22` (combined image digest `62e0007dd725`). The diagnostic and saved return both restored the existing identities. Extra logging may affect timing. This diagnostic alone cannot qualify the release or establish whether the problem reported on other boards affects the production build.

After cleanup the saved boot `c7d2fba9` ran `07adaadd88ab` (7.3.0+, kernel digest `8797f7419806`) and Aura `dev-8785b07e4bf4` (Stage 2 digest `35147ed8e0be`), with OS and system firmware 27.2. The diagnostic kernel, modules and temporary boot image were absent. The before and after checks showed enforcing SELinux, no failed units, boot success set, next entry empty, AC connected and the display off.

This check covers device discovery after restoration. No finger was presented, no enrolment was changed and no external keyboard was tested. See the [earlier default boot and lid switch checks](20261215-promote-07adaadd-sweep.md).

## 18 December 2026 read-only calibration check

[Linux #6747](https://github.com/aurora-silicon/linux/pull/6747) lookup comparison on J615, firmware 27.2, kernel `07adaadd88ab`, Aura `dev-8785b07e4bf4`. The result covers the read-only comparison and unchanged reader service and device state. Fingerprint authentication was outside this check.

`PASS 3d0c3fb4815c aurora-sep-1-37.fc45.noarch`
