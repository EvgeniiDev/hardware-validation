# Saved boot DMA observations, 15 December 2026

Seven Macs completed both checks on kernel 07adaadd88ab and Aura dev-8785b07e4bf4. The [audit at c4a1f8b4](https://github.com/aurora-silicon/aurora-platform/commit/c4a1f8b4a45daf309871b1de857cc6561bf4c5f1) ran at 23:38 AEDT with its default policy and again with `--no-direct-regions`. All seven failed both policies. Each completed pair had identical IOMMU group and PCIe records. Boot ID, kernel digest, default entry, empty next entry, enforcing SELinux and zero failed units matched before and after each completed check.

| Mac | SoC | DMA | DMA-FQ | Identity | MTP + HID | PCIe endpoints | Direct regions / KiB | Default (findings) | No direct (findings) |
|---|---|---:|---:|---:|---|---|---:|---|---|
| J413 | T8112 | 11 | 12 | 1 | identity | 2 DMA | 3 / 64 | FAIL (13) | FAIL (16) |
| J473 | T8112 | 12 | 13 | 0 | unobserved | 4 DMA | 0 / 0 | FAIL (13) | FAIL (13) |
| J615 | T8122 | 11 | 15 | 1 | identity | 2 DMA-FQ | 1 / 64 | FAIL (18) | FAIL (19) |
| J616s | T6040 | 12 | 20 | 0 | DMA-FQ | 3 DMA-FQ | 0 / 0 | FAIL (23) | FAIL (23) |
| J700 | T8140 | 30 | 0 | 0 | DMA | 2 DMA | 1 / 96 | FAIL (1) | FAIL (2) |
| J713 | T8132 | 14 | 12 | 1 | identity | 2 DMA | 0 / 0 | FAIL (14) | FAIL (14) |
| K114s | — | — | — | — | — | — | — | No result | Held |
| J316s | T6000 | 17 | 11 | 0 | unobserved | 3 DMA | 0 / 0 | FAIL (11) | FAIL (11) |

DMA means strict translation. DMA-FQ uses deferred invalidation. Identity denotes an identity mapping. MTP + HID reports the group shared by the input drivers when observed. PCIe counts cover enumerated non-bridge endpoints only. Direct regions include both direct and direct-relaxable reservations. A dash means no current observation.

* J616s reported DMA-FQ for the input group and all three PCIe endpoints. Neither sample showed an identity group.
* J713 reported an identity group for MTP and HID. Both enumerated PCIe endpoints reported DMA. These samples cannot establish coverage of unenumerated controllers or other boot configurations.
* J700 and J713 each had one missing SART supplier link finding. On J700 the 96 KiB direct reservation accounted for the additional refusal under the stricter policy.
* K114s had no usable report on the earlier revision and was excluded from the second run. Collection is on hold pending kernel validation. No reboot was requested.

The earlier [1fbede45](https://github.com/aurora-silicon/aurora-platform/commit/1fbede45eb31ecaa6f90611033ac77a849c44af6) measurements on these seven boots had the same groups and PCIe records. That revision passed J700 by default. The change in result reflects the audit classification. Neither table provides evidence of monitor isolation. P3 and physical attestation remain unverified.

## Retest at 60a39064

On 15 December at 23:54–23:55 AEDT the [updated auditor](https://github.com/aurora-silicon/aurora-platform/commit/60a39064abb74fcb6d460acdcaf88e0dad31f9ed) returned the same table for all seven completed rows on the same kernel and Aura revisions. Both policies reproduced the same finding counts by category. Saved boot checks before and after each pair agreed. J700 and J713 still reported a missing SART supplier link. That observation does not establish whether hardware filtering is active.

K114s remains excluded pending [kernel fix validation](https://github.com/aurora-silicon/linux/pull/6424). The separate synthetic joint-verifier test on that machine did not run the DMA auditor.
