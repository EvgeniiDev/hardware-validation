# J713 deep sleep with a Thunderbolt dock

The [Linux #6746 author](https://github.com/aurora-silicon/linux/pull/6746)
reports a partial run on the 13-inch M4 MacBook Air. Integration kernel
`e2138dae9e03` combined the series with [Linux #6660](https://github.com/aurora-silicon/linux/pull/6660)
at `43fe72217f3c`. The author reports that the driver, sleep and device tree
changes match `edebac1f0682`.

- A mapping-only trial faulted on the eighth deep sleep.
- An earlier revision with sleep pass-through completed 38 cycles before a manual stop.
- On the integration kernel, 53 consecutive `rtcwake -m mem` cycles completed
  without MTP DART faults, restore failures, or reported timeouts for the
  coprocessor, keyboard, trackpad or TLB commands.
- Cycle 54 ended in a Thunderbolt controller restart panic
  (`Apple CIO: resume failed -62`). The author saw no preceding MTP errors.

The planned 60 cycles did not complete. This result does not establish an
exact-head pass for #6746 or coverage for J604 or J715.
