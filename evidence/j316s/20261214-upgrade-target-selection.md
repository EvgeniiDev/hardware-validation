# J316s dual-stub upgrade preview on 14 December 2026

At 20:02 AEDT Linux was running from the original Aurora stub (p3) on
kernel 488bd03352d9. System and OS firmware were 27.2. The two installed
stubs each reported 26B123, a manifest-bound Stage 1 object, a matching
main policy and a Recovery policy. No update was pending for either group.

I ran the packaged ARM64 helper from [apfs 567a20ff](https://github.com/aurora-silicon/apfs/commit/567a20ff2d5610e2ccdc2dcb4030b2b99423862f)
from a staging directory. I checked the following results before installation.

| Read-only check | Result |
| --- | --- |
| Status without a target | Booted Aurora on p3 |
| Status by name and by volume group UUID | Both selected Aurora 27.2 FullTest on p8 |
| Preview naming p3 explicitly | Refused to stage the running group |
| Preview naming an absent older stub | Refused without selecting a replacement |
| Preview naming p8 | Found p8 and stopped at the unqualified firmware entry |
| Stage 1 release list | No packaged channel signing keys |

This run left the default, policies and stubs unchanged. There was no new
enrollment, firmware migration or reboot. The earlier [direct FullTest boot](https://github.com/aurora-silicon/hardware-validation/blob/9ca7daf30878be36271cbc6b53c6dbf53c0acdae/evidence/j316s/20261214-fulltest-main-policy-enrol-boot.md)
and [in-place upgrade](https://github.com/aurora-silicon/hardware-validation/blob/8545c90c80ccd84527644a8f1883d04697c80c99/evidence/j316s/20261213-upgrade-272.md)
remain the boot evidence. The shipping upgrade still needs qualification
and [authenticated Stage 1 releases](https://github.com/aurora-silicon/aurora-installer/issues/488).
