# J714s device security reporting on the saved 27.2 system

On 17 December 2026 at 21:29 UTC, the isolated fwupd reporter returned 15
distinct security attributes, including six Apple checks. The installed
GNOME Settings panel remains unverified.

The Arch Linux ARM system ran the 27.2 stub with Aura Stage 1 and Stage 2
both at `1.0.0b21`. Linux was `7.3.0-m5-pr67` build 171, compiled on
27 November 2026 at 18:15:08 UTC. The recorded pr67 source tip is
`6bd9c511315f`. The saved kernel also includes the debug command support
used for recovery, so the exact build is identified here by its image.
The restored files matched the saved checksums.

| Saved input | SHA-256 |
| --- | --- |
| Image.gz | `ae2bd3d2408b4c45f319b2f632ccf35a2dd46f2009b732b0980f42a878e85075` |
| j714s.dtb | `e3eee3b26857d1e9edd38eeadc486e1f9ef343aae1e495b376464889bb6c5132` |

GNOME Settings 50.4-1 was installed. Neither fwupdmgr nor fwupdtool was
installed and no fwupd daemon was running. I verified the package hashes
and detached signatures using the Aurora project key and the installed
Arch Linux ARM keyring. The stock libraries lacked libcrypto.so.4 and the
required libxmlb symbol version. I extracted those libraries with the
reporting tools into temporary storage.

| Package | SHA-256 |
| --- | --- |
| ALARM fwupd 2.1.10-2.4 | `cc058dff7ff34cb4002cb6e23c550146e1d6b0f7f6d967ba95a9ee7317b7bb99` |
| passim 0.1.13-1 | `3f89970afd27cf32dd98693768748acd8b01db26e35e627b3a9b6dc86ca095f4` |
| openssl 4.1.1-1 | `2f201469046a709735bab331dffee38f0b60577a8cbd013e5c23311a1682dad6` |
| libxmlb 0.3.30-1 | `6f3869b8ab4cd55cdf9af45d321f394fb0568146d3ef2f7e02ad1bb4b7a8b19c` |

I ran `fwupdtool security --json` unprivileged in bubblewrap with all
capabilities dropped, read-only host mounts, temporary state, no system
bus or network and no read access to the root block device. The tool and
the local filter both exited successfully. Only allowlisted attribute
names, results, flags and counts were retained from the report. The
temporary files were removed. No packages were installed, no daemon
started and no policy or firmware changed.

| Attribute | Result | Flags |
| --- | --- | --- |
| Apple.BootChain | not-enabled | runtime-issue |
| Apple.CtrrPolicy | not-enabled | runtime-issue |
| Apple.FullSecurity | not-enabled | runtime-issue |
| Apple.Sep | found | runtime-issue, success |
| Apple.Stage1Manifest | found | runtime-issue, success |
| Apple.Stage2 | not-found | runtime-issue |
| Fwupd.Plugins | not-tainted | runtime-issue, success |
| Iommu | enabled | success |
| Kernel.Lockdown | unknown | missing-data, runtime-issue |
| Kernel.Swap | not-enabled | runtime-issue, success |
| Kernel.Tainted | tainted | action-config-os, runtime-issue |
| Linux.RootLuks | not-enabled | runtime-issue |
| Tpm.Version20 | not-found | none |
| Uefi.BootserviceVars | unknown | missing-data |
| Uefi.SecureBoot | not-found | missing-data |

All 36 IOMMU groups reported DMA. Apple.Stage2 is the reporter's
signature check. The running Stage 2 version was readable independently.
Sandbox visibility can affect missing-data results. The installed daemon
and GNOME panel still need comparison. Secure boot, attestation and the
final kernel require separate evidence.
