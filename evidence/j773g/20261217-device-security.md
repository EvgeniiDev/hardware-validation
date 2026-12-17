# J773g device security reporting on 27.2

On 17 December 2026 I ran a read-only check on the restored KDE system.
This boot used the [ALARM #784 CI package](https://github.com/aurora-silicon/alarm-aurora/pull/784)
at 0218dc7b, Linux e5ad5200035c (`7.3.0-1-73-ARCH`), the matching J773g
DTB and Aura Stage 2 `1.0.0b21-10-gf05476d7`. Both firmware versions were
27.2. This is separate from the [paired -74 trial](20261217-paired-74.md).

The system lacked fwupdmgr and GNOME Settings. I verified both package hashes
and detached signatures against the installed distribution keyrings, then
unpacked only the required files in a temporary directory.

| Input | SHA-256 |
| --- | --- |
| ALARM fwupd 2.1.10-2.4 | `cc058dff7ff34cb4002cb6e23c550146e1d6b0f7f6d967ba95a9ee7317b7bb99` |
| Arch Linux ARM passim 0.1.13-1 | `3f89970afd27cf32dd98693768748acd8b01db26e35e627b3a9b6dc86ca095f4` |

I ran `fwupdtool security --json` as an unprivileged user in a network-isolated
sandbox with capabilities dropped, read-only host mounts and temporary state
directories. No package was installed and no firmware was changed. Only
attribute labels, results and flags were retained. I removed the temporary
files after the check.

| Reported attribute | Result |
| --- | --- |
| Apple.Sep, Apple.Stage1Manifest | found |
| Apple.BootChain, Apple.FullSecurity, Apple.CtrrPolicy | not-enabled |
| Iommu | enabled, all 32 observed groups reported DMA |
| Fwupd.Plugins | not-tainted |
| Kernel.Swap, Linux.RootLuks, Kernel.Lockdown | not-enabled |
| Kernel.Tainted | tainted |
| Tpm.Version20 | not-found |
| Uefi.BootserviceVars | unknown, missing data |
| Uefi.SecureBoot | not-found, missing data |

All 14 reported attributes were distinct. The kernel reported advisory state
`unverified`, UEFI status `unknown` and lockdown `no`. Sandbox visibility can
affect missing-data results. This is partial evidence of the reporting path.
The installed daemon and individual checks in the GNOME Device Security
panel still need verification. Secure boot and remote attestation remain
separate checks.
