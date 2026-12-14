# K114s linux#6133 standby Thunderbolt domains, 2026-12-14

What: bare-metal row on K114s (MacBook Pro 14" M5 Pro OLED, T6050) for linux#6133
(`thunderbolt: apple: expose standby domains while ACIO ports are idle`, kernel head
3d7c2901; PR head 9731c062 only adds a host-test stub). Lane MAC-K114S. Tainted: no.

How:
- Kernel: saved EDGE `7.3.0-735485e60c8c-49092825627.1-aurora-edge` (kits/kernel/20261213-edge-735485e6).
- Modules: 735485e6 + cherry-picks of 8c732535 and 3d7c2901 (clean), worktree
  /srv/aurora/fast/o/MAC-K114S/tb6133-edge (a9e88c4a). Built `thunderbolt.ko` and
  `thunderbolt_apple.ko` only, with the EDGE config (CONFIG_RUST disabled: no Rust in
  drivers/thunderbolt and no CONFIG_RUST use in include/). The cloud kernel 49216892979 had been queued for 2.5 h.
  The kept `.ko` files, `modules.sha256` and `module-buildids.txt` are here.
- Gotcha: turning off CONFIG_DEBUG_INFO_BTF_MODULES changes `struct module`
  (`include/linux/module.h`). Modules built that way hang the boot. The Apple watchdog
  armed by systemd-shutdown resets the Mac 2 min later and it falls back to the saved entry.
  A stock-source control built the same way failed too. Keep BTF_MODULES=y and
  build with `KBUILD_BUILTIN=` (BTF generation is skipped). `.gnu.linkonce.this_module` = 0x500, same as stock.
- Deploy: a one-shot BLS entry on the same kernel with a copy of the production initramfs
  that holds the two modules (thunderbolt loads in the initramfs via typec). The entry had the
  cmdline marker `aurora.test=tb6133b`. A control boot of the repacked initramfs with stock modules passed.
  Build-ids at runtime: thunderbolt a785f1b0, thunderbolt_apple a4316df7 (stock: 54978961 / 3a3dda68).

Results (nothing attached to any USB-C port; stored Intel TBT5 device disconnected):
| | stock 735485e6 | 735485e6 + #6133 |
|---|---|---|
| /sys/bus/thunderbolt/devices | empty | domain0/1/2 + 0-0/1-0/2-0 (acio 2a1ac0000, 2a9ac0000, 381ac0000) |
| boltctl domains | none | 3 domains, security iommu+user |
| bolt SecurityLevel | "unknown" | "user" |
| s2idle (rtcwake rtc1 20 s) | - | PASS, 3 domains kept |
| deep (rtcwake rtc1 30 s) | - | PASS, 3 domains kept |
| failed units | 0 | 0 |
| Settings > Privacy & Security > Thunderbolt | - | Direct Access ON + stored "Intel TBT5 / Disconnected" (k114s-6133-thunderbolt-page.png) |


Screenshot: [20261214-linux6133-thunderbolt-panel.png](20261214-linux6133-thunderbolt-panel.png)

```
7.3.0-735485e60c8c-49092825627.1-aurora-edge
aurora.test=tb6133b
a785f1b0e727a54081d909a4669b74aeccc2f103 thunderbolt
a4316df72bcfebd4e2fe44fbbdb1619be58d2286 thunderbolt_apple
8196
total 0
drwxr-xr-x. 2 root root 0 Dec 14 17:44 .
drwxr-xr-x. 4 root root 0 Dec 14 17:44 ..
lrwxrwxrwx. 1 root root 0 Dec 14 17:45 0-0 -> ../../../devices/platform/soc@200000000/2a1ac0000.acio/domain0/0-0
lrwxrwxrwx. 1 root root 0 Dec 14 17:45 1-0 -> ../../../devices/platform/soc@200000000/2a9ac0000.acio/domain1/1-0
lrwxrwxrwx. 1 root root 0 Dec 14 17:45 2-0 -> ../../../devices/platform/soc@200000000/381ac0000.acio/domain2/2-0
lrwxrwxrwx. 1 root root 0 Dec 14 17:45 domain0 -> ../../../devices/platform/soc@200000000/2a1ac0000.acio/domain0
lrwxrwxrwx. 1 root root 0 Dec 14 17:45 domain1 -> ../../../devices/platform/soc@200000000/2a9ac0000.acio/domain1
lrwxrwxrwx. 1 root root 0 Dec 14 17:45 domain2 -> ../../../devices/platform/soc@200000000/381ac0000.acio/domain2
 * domain0 0000aca1-0200-0000-ffff-ffffffffffff
   |- bootacl:  0/0
   `- security: iommu+user

 * domain1 01000000-0000-0000-ffff-ffffffffffff
   |- bootacl:  0/0
   `- security: iommu+user

 * domain2 02000000-0000-0000-ffff-ffffffffffff
   |- bootacl:  0/0
   `- security: iommu+user

s "user"
/sys/bus/thunderbolt/devices/domain0 security=user
0-0
deauthorization
```
