# J615 speaker protection during a Fedora audio package change

On 18 December 2026, the MacBook Air 15 (M3, firmware 27.2) ran Fedora 45
on its saved kernel `07adaadd88ab` (7.3.0+) and Aura `dev-8785b07e4bf4`
with SGv2 0.82. The machine stayed on the same boot throughout the test.

The candidate from [fedora-aurora#896](https://github.com/aurora-silicon/fedora-aurora/pull/896)
at `8edd4427` was aurora-audio 4.1-31 (RPM SHA-256 prefix `a5d3ebdb`).
The test kept the speaker sink muted at zero. All five restart rounds showed
one real-time module in each PipeWire process and RR priority 20 on the
speaker thread. Across 12 silent cycles the monitor captured 555,520 frames
with zero nonzero samples. SGv2 logged 12 grants, 12 idle releases, zero
fault releases and zero resyncs.

The initial rollback to 4.1-30 (`b7d1b5e1`) returned 69. RPM verification
passed and both configuration files matched their original hashes, but
the speaker thread had normal scheduling instead of RR priority 20.
The readiness check timed out and the test unit failed. The sink remained
muted. Both RPMs run the same speaker stack migration after installation.

One staggered audio restart restored RR priority 20 on 4.1-30. After
clearing the failed test unit, the recorded state matched the pre-test
snapshot byte for byte (SHA-256 prefix `5fed0d42`), including zero failed
units, SELinux enforcing and the muted sink. The observer found no newly
changed service mask links.

The restart check counted zero invalid type ID 2 warnings. The wider
journal window, including rollback, contained six PipeWire connection
failures from the desktop portal and one GLib assertion.

**Speakers remain partial.** This test measured silence and scheduling.
Protected audible output still needs measurement. See the
[previous signed default test](20261217-sgv2-082-signed-default.md)
and [speaker tracker](https://github.com/aurora-silicon/speakerguardd/issues/415).
