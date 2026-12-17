# k114s secure-boot default readback (2026-12-17)

Read-only, default install, no reboot. Host k114s (MacBook Pro 14" M5 Pro, T6050), kernel `7.3.0+` (saved 07adaadd88ab), Aura package 1.0.0~b17-2.fc44, SELinux Enforcing.

- UEFI Secure Boot: `SecureBoot disabled`, `Platform is in Setup Mode`.
- Kernel lockdown: `[none] integrity confidentiality`.
- Boot measurements: `/proc/device-tree/chosen/aurora,boot-security` (compatible `aurora,boot-security-v1`, flavour `dev`) carries 5 `measurement@N` nodes plus the Apple security-mode properties (`apple,secure-boot`=1, `apple,effective-security-mode-ap`=1).

Result: measurements present, enforcement off. Same shape as J713 and J316s (`partial`, aurora-platform#57). Enforcing Secure Boot is owned by SECBOOT-SHIP (aura#904/#906, linux#6536/#6653 merged); the enforce row needs the next Stage 2 and kernel as the saved boot.
