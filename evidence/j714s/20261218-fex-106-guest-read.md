# J714s FEX guest code reads

The [FEX #106 contributor report](https://github.com/aurora-silicon/fex/pull/106) covers `fa6665d95aead6b2257529e7da0f41fab32ef086` on M5 Pro, kernel `7.3.0-ddc6c4e.j714s.fc44.aurora.aarch64`, with 4 KiB user pages. The build used Clang 22.1.8 with assertions enabled and LTO disabled.

| Six-thread test | Completed runs | Calls | Recovered SIGSEGVs | Deadlocks |
| --- | ---: | ---: | ---: | ---: |
| Initial run set | 5/5 | 214347 | 30370 | 0 |
| Disk cache and anonymous caching enabled | 3/3 | 167329 | 23759 | 0 |

The contributor reported passing FaultSafeGuestRead, DiskCache, WritePriorityMutex and DirectSyscallPassthrough suites. THE FINALS completed shader precompilation with 14 worker threads and no observed deadlock. This records one board and page size.
