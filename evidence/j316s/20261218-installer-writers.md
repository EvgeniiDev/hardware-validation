# J316s installer job writer tests

Both reports used a J316s M1 Pro running Linux 7.3.0+ on aarch64 with Python 3.15.2. The unprivileged runs used synthetic files in the user runtime directory. Each report records matching SHA-256 hashes for the archived writers and test module against the checkout.

| Report | Tested revision | Result |
| --- | --- | --- |
| [Installer #553](https://github.com/aurora-silicon/aurora-installer/pull/553#issuecomment-7808659831) | `ccc74e84232e41957b886ecab63975e1d7455eea` | 9 passed, zero skipped |
| [Installer #555](https://github.com/aurora-silicon/aurora-installer/pull/555#issuecomment-7808660431) | `07740ae6adad3a05ea594142ddb7a6ebf2f9b7f5` | 9 passed, zero skipped |

- `StagedObjectTests` on #553 covered preservation of the existing job on failed validation, readback, ambiguous volumes and partial read failures.
- `JobPersistenceTests` on #555 checked file, volume and directory flush order, injected sync failures and compared published bytes. The ordering test instrumented `syncfs`.
- Both runs included the same three `Stage1JobCompressionTests` regressions.

Neither run wrote to the real ESP, enrolled an owner or rebooted. These tests do not establish durability across power loss.
