# J615 speaker protection after the signed SGv2 0.82 update, 17 December 2026

**The silent default retest passes; the audible measurement is still pending.** This follows the [0.82 trial and the 0.75 return](20261217-sgv2-082.md), where the installed 0.75 verifier refused the graph once at boot after a PipeWire follower resync at about 190 s.

## Installed packages

The M3 Air 15 ran Fedora 45, firmware 27.2, Linux 7.3.0+ (`07adaadd88ab`) and Aura `dev-8785b07e4bf4`. On 17 December at 22:45 AEDT, dnf installed these packages from the signed Fedora 45 Testing repository, naming each one so the kernel and Aura stayed unchanged:

- speakerguardd-v2 and speakerguardd-v2-selinux 1.0.0~alpha.2-0.82.20261216git2285f4a4ed1c
- aurora-speaker-upgrade 0.1-0.48.20261216git2285f4a4ed1c
- aurora-audio 4.1-30, alsa-ucm-conf-aurora 10-15, PipeWire 1.6.11-1.fc45.aurora6

The package scriptlet reported that this Mac is gated for v2 and switched to v2.

## First production boot

Boot 27874e18 was the first ordinary boot after the update. Read-only checks at 236 s uptime:

| Check | Result |
| --- | --- |
| speakerguardd-v2 | active, 0 restarts, "protection ready: every check holds" at 20.06 s |
| provision, seat, mic, selfcheck, switchtest, sleep, upgrade units | all Result=success, exit 0 |
| resync / xrun / stale / refused lines (system and user journals) | 0 |

The same check right after the package restart on the earlier boot (a4fa852c) also showed protection ready and 0 resync, xrun or fault lines.

No sound was played. The audible output measurement still needs a daytime window. Until then the cell stays partial.

Raw logs: store `traces/audio/20261217-j615-f45testing-sgv2-082/` (not tainted).
