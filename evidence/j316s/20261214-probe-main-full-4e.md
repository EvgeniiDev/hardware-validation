# J316s Linux Full-Security Main + Paired-Recovery LocalPolicy Probe (0x52 + 0x4E + TSS snuf)

On 14 December 2026 at 13:59 AEDT on J316s (MacBook Pro M1 Pro, T6000, system firmware 27.2), a non-destructive Linux-side transaction probe proved that the Secure Enclave accepts both Full-Security paired-recovery (`0x52`, mode 1) and Full-Security main (`0x4E`, mode 1) LocalPolicy creation from normal Linux boot mode `0` when the device-personalized Apple TSS IM4M carries `Ap,SoftwareNonceForUpdateFreshness` (`MANP.snuf`) bound to the open SEP transaction's proposed local-policy nonce (`0x0B`).

## Environment and kit

| Field | Value |
| --- | --- |
| Machine | J316s (T6000, system firmware 27.2, stub OS 27.2 / 26B123) |
| Test boot | One-shot GRUB boot `e6a2dd1f-e968-496d-84ba-f0e18e461aa2` of `7.3.0-488bd03352d9-49145209430.1-aurora-edge` with `systemd.mask=aurora-sep.service systemd.mask=aurora-sep.timer` |
| Kernel PR | [aurora-silicon/linux#6128](https://github.com/aurora-silicon/linux/pull/6128) (`d88bec2f9ab4b4`, `OP_CREATE_MAIN = 0x4E` in `/dev/sep-pnon`; 463/463 `apple_sep*` KUnit tests pass) |
| APFS / helper PR | [aurora-silicon/apfs#114](https://github.com/aurora-silicon/apfs/pull/114) (`e24aede`, `aurora-stub policy --probe-main-full`) |
| Tracking issue | [aurora-silicon/aurora-installer#466](https://github.com/aurora-silicon/aurora-installer/issues/466) |
| Kit hashes | `aurora-stub` `362d8d705c5f70bdc2e0539641fe157bb704b246c83ce815282cf31f6b2ee936`; `apple-sep-pnon4e-488bd033.ko` `337298fdd32b171c0a8965f73ce3891292068ba9899a38ef640a3e964fc1c287`; `apfs.ko` `8ce952a88771f21d7caad00f82b13b1acb42263a714a84839caaa5faa206c1e8` |

## Live SEP transaction output

Executed locally on J316s with a fresh random 16-byte scratch volume group UUID, zero APFS writes, and mandatory `0x04` transaction reset:

```text
probe-main-full: boot mode 0
probe-main-full: owner proof accepted
probe-main-full: personalized IM4M 6122 B (snuf = proposed lpnh)
probe-main-full: 0x52(mode=1 Full) result=0x0 (0)
probe-main-full: recovery policy 2760 B
probe-main-full: 0x4E(mode=1 Full) result=0x0 (0)
probe-main-full: main policy 2778 B
probe-main-full: 0x44 verify_pairing(m0, r0) = true
probe-main-full: 0x13 resign recovery=2793 B main=2811 B
probe-main-full: 0x44 verify_pairing(m1, r1) = true
probe-main-full: 0x50 check(SFR ticket) recovery=0x0 main=0x0
probe-main-full: transaction reset ok (zero disk writes)
```

## Post-probe verification and restore

- Zero APFS writes to `iSCPreboot`, `p3` (checkpoint `2625`), or `p8` (checkpoint `68`); both live groups retained their original LocalPolicy pairs intact.
- Restored `/boot/grub2/custom.cfg` byte-exact (`dd43e991...`), removed `/var/lib/aurora-test/probe4e` and `/usr/local/sbin/probe4e`, and rebooted cleanly into stock `7.3.0-488bd03352d9-49145209430.1-aurora-edge` (`boot_id=84105de9-b461-48d5-a9f8-3fa01b0c8951`, Stage 2 `dev-0b0660152462`, default `Aurora`, `next_entry` empty, SELinux `Enforcing`, 0 failed units, stock `apple_sep`, `/dev/dri/renderD128` active).

## Scope and remaining work

- This receipt covers the non-destructive `--phase txn` SEP transaction and `0x04` reset only.
- Live `write + commit` of a Full-Security main + paired-recovery LocalPolicy pair onto a test volume group, pre-commit `boot/<nsih>` staging with the `snuf`-bound ticket, and a cold-boot 1TR enrollment confirming zero iBoot "verify startup disk" prompt remain to be proved in Step 2.
