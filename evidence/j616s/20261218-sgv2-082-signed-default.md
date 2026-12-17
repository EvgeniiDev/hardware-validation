# J616s (MacBook Pro 16" M4 Pro, T6040) — Signed F45 Testing SGv2 0.82 + PipeWire aurora6 silent verification

- **Date:** 2026-12-18 (AEDT)
- **Machine:** J616s (`apple,j616s`, T6040, Fedora 45, fw `27.2`)
- **Kernel:** `7.3.0+` (`07adaadd88ab`, default cmdline, `boot_id=80d1eff9-d8e4-4f07-8a92-3a6873538d7c`, zero reboot)
- **Aura:** Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-8785b07e4bf4` (unchanged)
- **Repo:** Signed `aurora` Fedora 45 Testing (`gpgcheck=1`, `testing-f45-20261217.1`)

## Upgraded packages (exact 15 packages, `rpm -V` clean before and after)

| Package | Before | After |
|---|---|---|
| `speakerguardd-v2` | `1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45` | `1.0.0~alpha.2-0.82.20261216git2285f4a4ed1c.fc45` |
| `speakerguardd-v2-selinux` | `1.0.0~alpha.2-0.75.20261211gitb9a33b4ca07f.fc45` | `1.0.0~alpha.2-0.82.20261216git2285f4a4ed1c.fc45` |
| `aurora-speaker-upgrade` | `0.1-0.41.20261211gitb9a33b4ca07f.fc45` | `0.1-0.48.20261216git2285f4a4ed1c.fc45` |
| `aurora-audio` | `4.1-26.fc45` | `4.1-30.fc45` |
| `alsa-ucm-conf-aurora` | `10-12.fc45` | `10-15.fc45` |
| `pipewire*` (10 packages) | `1.6.11-1.fc45.aurora5` | `1.6.11-1.fc45.aurora6` |

- `/etc/dnf/versionlock.toml`: updated only the 10 `pipewire*` pins from `1.6.11-1.fc45.aurora5` to `1.6.11-1.fc45.aurora6` (all other 12 pins untouched; `aurora6` remains pinned).

## Silent startup & protection results (zero audible output)

1. Stopped `speakerguardd-v2-seat.path`, user PipeWire/WirePlumber/sockets/session, and `speakerguardd-v2.service` (verified inactive) before upgrading.
2. Upgraded the exact 15 packages from `aurora` (`gpgcheck=True`), verified `rpm -V` clean, ran system + user `systemctl daemon-reload` (`NeedDaemonReload=no` on all `speakerguardd-v2` and PipeWire units).
3. Ran `speakerguardd-v2-provision.service`, `speakerguardd-v2-mic.service`, `speakerguardd-v2-selfcheck.service`, and `speakerguardd-v2-switchtest.service` with PipeWire and the supervisor stopped (`Result=success`, `ExecMainStatus=0`).
4. Started user PipeWire (`pipewire.socket`/`speakerguardd-v2-graph.service`/`pipewire.service`, then `pipewire-pulse`/`wireplumber`/`speakerguardd-v2-session`), muted `sgv2.voicing.j616` (`id=46`) and asserted `Volume: 0.00 [MUTED]` as `@DEFAULT_AUDIO_SINK@` BEFORE starting `speakerguardd-v2.service`.
5. Started `speakerguardd-v2.service` and `speakerguardd-v2-seat.path`:
   - `self-check: j616s wiring 164e7a0d23003bab (derived), kernel 7.3.0+, params 8cc106205e97`
   - `V/I sense initialized: 12 switches enabled and read back`
   - `crossover declared to the kernel: true`
   - `j616s: card 1 (AppleJ616), speaker PCM 1 "Secondary" (1 substreams), blob 0x1b9c0bae at 11890 mV full scale`
   - `protection ready: every check holds; the protect stage idles until a stream starts`
   - Live `/usr/lib64/lv2/sgv2.lv2/libsgv2_lv2.so` mapped in PipeWire (zero `(deleted)`), RT threads live (`RR 20 sgv2-speakers`, `FF 70 speakerguardd`, `FF 10 sgv2-pcm`, `FF 10 sgv2-helper`).
   - Re-asserted `sgv2.voicing.j616` default sink at `Volume: 0.00 [MUTED]` and 0 active streams after supervisor start.
   - `BAD_SYS=0`, `BAD_USR=0`, `KERR=2->2`, `AVC_DENIED=0->0`, `SELINUX=Enforcing`, `FAILED=0`, saved boot entry and Stage 2 unchanged, zero reboot.

## Board status

- Cell remains **`partial`** pending the daytime audible sweep / opening-latency pass (`speakerguardd#417`, `speakerguardd#380`).
- **Note for daytime test:** `sgv2.voicing.j616` was intentionally left at `Volume: 0.00 [MUTED]` for night rules; the daytime audible pass must unmute it deliberately.
