# J813 secure-boot read-only baseline

- Board: J813 (MacBook Air 13" M5 (T8142))
- OS + System FW: 27.2
- Aura: `1.0.0b21.3-ga50b4a4c`
- Kernel: Debian Aurora Testing `7.3.0-10-aurora (7.3.0-17)`

## Read-only measurements & policy state

- `/proc/device-tree/chosen/aurora,boot-security/compatible`: `aurora,boot-security-v1`
- `flavour`: `dev`, `stage1-flavour`: `dev`, `stage`: `stage2`
- `policy`: `off`, `uefi-secure-boot`: `off`
- Boot measurements present: 5 (`measurement@0` .. `measurement@4`)
- `/sys/kernel/security/lockdown`: `[none] integrity confidentiality`
- EFI variables: `SecureBoot=0`, `SetupMode=1`

Enforced chain (signed Stage 2 + UEFI Secure Boot + signed UKI + kernel lockdown) remains pending rollout tracked in aurora-silicon/aurora-platform#57.
