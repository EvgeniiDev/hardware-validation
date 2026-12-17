# J416c fan release across idle suspend

The [Linux #6621 contributor](https://github.com/aurora-silicon/linux/pull/6621) tested both fans on the M2 Max with no Ftst unlock key. The combined kernel was `0733bce4307bbbd1be8ff7756e150820a772362d` with SELinux disabled. It also ran the [profile](20261218-linux-6622-profiles.md) and [guard](20261218-linux-6731-fan-guard.md) exercises.

| Exercise | Reported result |
|---|---|
| Individual and paired manual targets | Each fan spun independently. Both returned to zero after paired release. |
| 15-second lease | Both fans returned to the SMC at expiry and stopped. |
| s2idle | Fans were at 2,961 and 2,988 RPM before suspend. The kernel logged suspend entry and exit without release warnings. Both targets and speeds read zero before any write on wake and again three seconds later. |
| Manual control after wake | Fans reached 2,966 and 3,000 RPM and released back to zero. |

The contributor reports that cherry-pick `3cd3883da2f9a09255b68e51e3170c8d0cf199b9` has the same driver change as `999b8910e7fb09f8f23b2b9972a6a75c02486f87`, which tightens the tests. The latter revision still needs a hardware run. Deep sleep, live shutdown and another Mac remain unverified. This result leaves board ratings unchanged.
