# M1 Pro saved boot · 15 December 2026

**Enforcement remains opt-in.** The [earlier enforcing trial](20261207-secure-boot-enforce.log) ran with temporary owner keys. This comparison read the saved system without changing boot files, keys or policy.

| Readback | Observation |
|---|---|
| Saved and running kernel | 07adaadd88ab, release `7.3.0+`, saved image SHA-256 `8797f741980601da87e34906928d8f6816f9b9b08d17d0440057944b9ecdfd37` |
| Stage 2 | Aura `dev-8785b07e4bf4` with [U-Boot 5c0d5fe1](https://github.com/aurora-silicon/u-boot/commit/5c0d5fe1a22) per the promotion receipt |
| Linux boot record | Unverified, both stages off. Three entries cover the kernel, device tree and unsigned next stage. No U-Boot entries. |
| UEFI | Boot record unknown. The EFI SecureBoot variable reads 0. |
| Kernel | Lockdown none, module signature enforcement N, kexec disabled flag 0 |
| State before and after | Same boot and saved kernel, next entry empty, SELinux enforcing, zero failed units |

The saved GRUB entry matched the independent readback of the same boot. The check read the Aurora boot security files in sysfs, the EFI variable, kernel policy attributes and GRUB environment. The saved U-Boot revision predates [the record space fix](https://github.com/aurora-silicon/u-boot/pull/86). Repeat the check after that change reaches the saved image. This run cannot establish the behavior of the updated loader.
