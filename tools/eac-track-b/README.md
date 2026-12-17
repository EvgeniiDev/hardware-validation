# Track B remote boot check

Use a trusted Linux verifier host with SSH access to the board. No buildbox
access is needed. Wait for Testing publication, check the installed package
and boot receipts against the published candidate, then obtain board-owner
clearance for this check. Do not enroll or change boot settings.

## Prepare once

Use Python 3 with cryptography and cbor2 installed in its environment,
OpenSSL, SSH and GNU timeout. The target needs Python 3, timeout and an
existing noninteractive SSH account with read access to /dev/sep-attest.
Verify the host key independently. From this directory run

    echo '855b1222b5fbd7c5f7a1505fa2b11292fce006f658fd9d89f5b8344cea4d6362  track-b.tar.gz' | sha256sum -c -
    mkdir kit && tar -xzf track-b.tar.gz -C kit
    (cd kit && sha256sum -c SHA256SUMS)

The archive contains readable Python source including the collector and
verifier. Platform sources are from [59838f81](https://github.com/aurora-silicon/aurora-platform/tree/59838f810c2b6da95f08a7f805715abcc96d620d/attestation).
See the individual SPDX headers, COPYING and the bundled LICENSE.

Set BOARD to the lowercase board ID and SSH_ALIAS to its pinned SSH alias.
Set WITNESSES to a private directory containing a previously authenticated
dak-spki.der and expected.json with the following fields.

| JSON member | Trusted input |
|---|---|
| board | Same lowercase board ID |
| uname | Expected kernel release string |
| dak_sha256 | Independently recorded SHA-256 of the DER public key |
| dtb | SHA-384 of the board's exact DTB input |
| uboot | SHA-384 of the U-Boot input measured under the kernel label |

Use lowercase hex. Do not derive witnesses from the response being tested.
If an input is missing, record the blocker and leave the row open.

## Run once per cleared board

    timeout 55 nice -n15 python3 -BI kit/check.py "$BOARD" "$SSH_ALIAS" "$WITNESSES"

The host generates a fresh 32-byte challenge and streams the collector to
the board without installing software. A zero exit reports LAB_CONTINUITY_ONLY.
Save the sanitized JSON with the capture time, exact package revisions and
boot evidence. Keep all witness files private. Any nonzero exit, timeout or
missing JSON leaves the check incomplete. Do not relax signature requirements.

The check verifies four signatures, the fresh nonce, policy binding, sealed
log replay and the two digest witnesses. It does not authenticate the Linux
image or prove Apple key origin, enforcement, DMA isolation or release approval.
The CoRIM round trip uses observed values and a disposable key. The installed
package and boot evidence must be reviewed separately.
