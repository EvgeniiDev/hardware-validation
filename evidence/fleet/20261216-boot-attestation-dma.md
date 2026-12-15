# Saved boot DMA checks on 16 December 2026

From 00:12 to 00:13 AEDT the read-only auditor in [Platform main](https://github.com/aurora-silicon/aurora-platform/commit/214d554a2f7b658f9e6426a673079262f0dc10c5) ran with the default policy and again with `--no-direct-regions` on seven saved boots. The audited program matches [85's main parent with 88](https://github.com/aurora-silicon/aurora-platform/commit/611b9467f3176f348515d166d1c494c16e43b9fa). K114s remains excluded from DMA collection.

| Mac | SoC | DMA | DMA-FQ | Identity | MTP + HID | PCIe endpoints | Direct regions / KiB | Default (findings) | No direct (findings) |
|---|---|---:|---:|---:|---|---|---:|---|---|
| J413 | T8112 | 11 | 12 | 1 | identity | 2 DMA | 3 / 64 | FAIL (13) | FAIL (16) |
| J473 | T8112 | 12 | 13 | 0 | unobserved | 4 DMA | 0 / 0 | FAIL (13) | FAIL (13) |
| J615 | T8122 | 11 | 15 | 1 | identity | 2 DMA-FQ | 1 / 64 | FAIL (18) | FAIL (19) |
| J616s | T6040 | 12 | 20 | 0 | DMA-FQ | 3 DMA-FQ | 0 / 0 | FAIL (23) | FAIL (23) |
| J700 | T8140 | 30 | 0 | 0 | DMA | 2 DMA | 1 / 96 | FAIL (1) | FAIL (2) |
| J713 | T8132 | 14 | 12 | 1 | identity | 2 DMA | 0 / 0 | FAIL (14) | FAIL (14) |
| K114s | — | — | — | — | — | — | — | No result | Held |
| J316s | T6000 | 17 | 11 | 0 | unobserved | 3 DMA | 0 / 0 | FAIL (11) | FAIL (11) |

The group counts, direct regions and findings match the [15 December results](20261215-boot-attestation-dma.md). Seven machines failed both policies. The PCIe column counts non-bridge endpoints only. DMA-FQ indicates deferred invalidation. A failed policy leaves isolation unproven. These counts do not demonstrate a device reading protected memory.

Each completed pair used saved 07adaadd88ab and dev-8785b07e4bf4. The boot ID, kernel hash, default and empty next entry, enforcing SELinux, boot success and zero failed units matched before and after. No install or reboot.

## SHA-256 of internal reports

| Mac | Default | No direct regions |
|---|---|---|
| J413 | `ecbda6a96d219978477ea5563fbca8fcf576e2139420683110e874aeda03869f` | `62d166aa9ee24277b3662c59b79556022d6a73589172d7b9069dc3d2559ddfb8` |
| J473 | `1fe157b6b6bcd542cd149a4647f85b104d028ff148f97d09df253ed2e516b69b` | `20a087b044d370854328020a5a7ab01845730d564d7ee71d9310571df458ef1a` |
| J615 | `efa3a416f70e08492af21e6fba323613a6a0154cea727345736699eeb4598de1` | `3f8aeecddd3d23cd0927ee9cbb40f0f4977fe6df53f565be4517cc4585730d30` |
| J616s | `cea1c5b4bb19903fb194eec4307d70cac0dab7d377893bb41698bae31431a104` | `69e61a7fb42f5ad49128d9a581d06424a67ecc38f53c94f11f09b6ec27c5183c` |
| J700 | `edf20082fb7b7327a1e27ec58bdf04bf408fa7ce2e1ef97140428c881e7a729d` | `d5e68acb72332093064ab513f5fa8fab27bd36b1728829629d0aafb7fdecd3c5` |
| J713 | `ee6680a4d5b195b97f7278fd832f4727580528ea93832496a4cb183c5395d618` | `d7c807fff1dba4d8a70f60986e1a1e5191882b8341eed4aa28f81dc7427dfb17` |
| J316s | `b6bb7de185bc53ee875b7007678fe51f51dab150f8e5498ea999ead94ccaf9ac` | `8bcd66d349eb241f20f2228f799bd9d872ac49b23919aa0762798ab781df340a` |

## Storage controller classification on J700 and J713

At 00:16 AEDT we repeated both checks with [Platform 90 at 44dd5c05](https://github.com/aurora-silicon/aurora-platform/commit/44dd5c056eccaf7bec3c5b5598dd0207ca54889d). The updated auditor recognizes the storage controller's SART supplier under a generic device node name. The saved boot, command line, IOMMU groups, PCIe records and policy inputs matched the earlier runs. Each report lost exactly one missing-supplier finding. No DMA configuration changed.

| Mac | SoC | DMA | DMA-FQ | Identity | MTP + HID | PCIe endpoints | Direct regions / KiB | Default (findings) | No direct (findings) |
|---|---|---:|---:|---:|---|---|---:|---|---|
| J700 | T8140 | 30 | 0 | 0 | DMA | 2 DMA | 1 / 96 | PASS (0) | FAIL (1) |
| J713 | T8132 | 14 | 12 | 1 | identity | 2 DMA | 0 / 0 | FAIL (13) | FAIL (13) |

J700 now passes the default audit. Its single 96 KiB direct region still fails the stricter policy. J713 retains one identity group and 12 groups with deferred invalidation. Neither result establishes P3 isolation or qualifies hardware attestation.

| Mac | Default SHA-256 | No direct regions SHA-256 |
|---|---|---|
| J700 | `6f35d4e8bdd04e8881338c1332d0b15d109f593558945941b86b7a09ed46230d` | `d3b51c11f6990fd5a319b26ff971ee4b2d1e60a0b4ec8cd00fe9565d90ad9d51` |
| J713 | `28beee057dced6b511f7e57245142758055f9300737f852409765f513cd5569a` | `e8d3b5ad96ff48193edd4217de1273eccab54d13700c0332896ca789a28283b8` |
