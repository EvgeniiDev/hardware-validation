# J316s device-security recheck, 2026-12-17

- Mac: J316s (MacBook Pro 16" M1 Pro), headless, fw 27.2, saved default boot, kernel 7.3.0+ (EDGE 07adaadd88ab), Aura dev-8785b07e4bf4.
- `fwupdmgr security --json` → `FwupdError code 10: Host Security ID (HSI) is not supported`.
- Installed: fwupd-2.1.10-1.fc45 (stock Fedora). Available from repos: fwupd 2.1.10-1.fc45 and 2.1.8-1.fc45 only. No Aurora fwupd build is published.
- The fwupd from fedora-aurora#802 (merged 2026-12-14) returned 18 distinct HSI checks on this Mac from a /run build on 2026-12-15 ([20261215-device-security.md](20261215-device-security.md)). The signed package is still missing from the repo.
- Status: **partial**, blocked on publication. Tracked in https://github.com/aurora-silicon/fedora-aurora/issues/866 (this replaces #724).
