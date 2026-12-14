# J713 Linux stub upgrade preflight, 14 December 2026

## Actual Mac

The M4 Air booted Aurora Fedora Remix from p3 with OS and system firmware
27.2. Saved kernel 735485e60c8c, Stage 1 b8c198bd and Stage 2 dev-048369eb64c8.
The default stayed on p3. The display was connected. AC power, battery 100%,
SELinux enforcing, successful saved boot, empty next entry and zero failed
units were confirmed before release.

The Linux helper from [apfs 1f12bceb](https://github.com/aurora-silicon/apfs/commit/1f12bceb2429f8de2b040c0b023999befdb9e179)
and its matching service were cross-built and staged with the package
Makefile. The two staged files were installed directly on J713. Hash and
SELinux label checks passed. The service remains disabled. No RPM was
installed. This was a development installation.

Status found the installed p3 group, matching Stage 1 policy, both policy
files and no open upgrade. The p3 preview stopped on the hardware
qualification check. The explicit selector refused the running group and a
missing test volume. The unqualified flag also refused automatic selection
of the running group. The release list had no pinned channels.

## Creation previews

The current [installer catalog](https://github.com/aurora-silicon/aurora-installer/blob/f012ef113072ad45b7972a9747aa0fa376f3a3dd/macOS/Sources/AuroraAppleInstaller/NativeInspectionPolicySource.swift#L260-L263)
admits 26.6.2 as the earliest J713 source. Both Apple manifest hashes
matched the installer pins. The actual iBoot1 satisfied both checks.

On J713 I ran the installed helper's create plan twice with Apple TSS
against empty 10 GiB sparse files. These used plain Data for image mode
and skipped the owner sync. Both ended successfully with zero blocks
allocated. Each plan checked the real ESP and the existing aura/stage2.bin
path. No ticket, owner data or firmware is included here.

| Version | Build | Stage 1 | Personalized objects | Planned space |
| --- | --- | --- | ---: | ---: |
| 26.6.2 | 25G83 | b8c198bd | 21 | 1705 MB |
| 27.2 | 26B123 | 1.0.0b21 | 21 | 1952 MB |

Manual work included decoding the paired Recovery images, configuring
each raw Stage 1 for the actual ESP before wrapping it as Mach-O and
preparing the Finish Installation application and paired launcher.
The unconfigured Mach-O failed the initial plan. See
[installer #461](https://github.com/aurora-silicon/aurora-installer/issues/461),
[#488](https://github.com/aurora-silicon/aurora-installer/issues/488)
and [#490](https://github.com/aurora-silicon/aurora-installer/issues/490).

The GPT regions, p1 and p3 were backed up privately and verified against
independent device reads. The primary and secondary GPT checksums and
partition entries agree. GPT and p1 matched after the previews.

## Remaining evidence

No partition was resized or created. Encrypted creation, owner
authorization, policy commitment, Recovery pairing, an actual older
firmware boot, the in-place upgrade, return boot and cleanup remain
unproved on J713. Developer qualification overrides require manual
verification and finalization. An unchanged shipping command and
automatic cleanup require separate evidence.

## Full-size Stage 1 preview on J713 at 21:04 AEDT

The two earlier short wrappers demonstrated TSS personalization only.
T8132 requires the Aura execute-window layout. See
[installer issue 491](https://github.com/aurora-silicon/aurora-installer/issues/491).
The saved enrollment decoded to exactly the independently configured and
expanded b20 image. The older System boot.bin differs from that enrollment.

Installed the arm64 developer helper from
[APFS c877607](https://github.com/aurora-silicon/apfs/commit/c877607ff1e5dceb321e4508eaedf68d88620f98)
after checking the old executable backup. Its SHA-256 was
b11be051a7e152a9f60778e859f66d02e80c4fdccb7586076e47809f6ec42f1e.
The service remained disabled. Live inspection found only the existing
Aurora Fedora Remix stub at 27.2 (26B123). The proposed secondary name
correctly failed exact selection.

The new 25G83 create preview used a configured 153,190,400-byte b20
Mach-O, a launcher requesting compression, matched Stage 2 and Apple TSS.
The plan included 21 personalized objects, the application and the
physical media marker. The sparse regular file remained at zero allocated
blocks. This file uses plain Data. Encrypted APFS Data, owner enrollment,
policy changes and startup on a real secondary stub remain untested.
No partition layout, startup default or LocalPolicy changed.
