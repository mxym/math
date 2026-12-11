# Binary Sidon sets in dimension twelve: upper bound 77

This proof rules out 78 points; the previously known lower bound 66 is unchanged. The result is not the exact maximum. The key reduction is to find an actual 46-point eleven-section whose XOR lies outside the ambient XOR line. Its actual 30-point half has real peak-normal rank at most 9. An exact finite search is needed only for that low-rank K8 branch, not all ordinary rank-10 cases.

Start with [proof.md](proof.md). The four finite endpoints are [Q22](q22/README.md), [T20](t20.md), [K9](k9.md), and [K8](k8.md). Every source is indexed in the original archive order. The quick check certifies catalogue and terminal integrity, not independent exhaustion; full replay recomputes the physical searches. Numerical complete leaves are not counted as legal if they fail the exact signed caps.

## Dependencies and fixed archive links

- [Original full nine-dimensional affine catalogue and mass proof](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/README.md#2-certified-source-classes). [Archive](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/Sidon11_exact48_v1.zip), git blob `ca20bb5717a3a397b810db43ea18dd3e42ff201f`. Its `d9.txt` SHA-256 is `07437663dfc421d915982716164cdfaa407c5de02c6dc319fe6fd539b269c534`. The native drivers embed these exact raw bytes. For the 738 C21 rows, preserve the order of rows and points, format decimal entries with single spaces and lines with terminal LF: SHA-256 `165bd60d03fddf3db548d28e0fc79a373cfcd5bbbc0f7f6c9755e7485e279c5c`. Compact JSON without LF sorting points within each row instead yields SHA `c65fbd8905a4b91a99e2aca5f59bcc2fe816bfcfc639a8537b07fae5b5e9d965`.
- [The 475 marked A30 chart archive](https://github.com/mxym/math/blob/be641233656ba6b3adc083f51693f63a4a2325f2/research/theory-2026-11-20/binary-sidon-twelve/upper80/Sidon12_no81_upper80_v1.zip), git blob `dc3be5cb7b55e56c1a19d2e79fcf4c4be3531198`, SHA-256 `37080023c020f2be050b5d376327f0a7a53b2d6bb4d8289e47cb1baf76708e1f`. The `representatives20.txt` bytes SHA-256 is `6cfc0780a3611eeb9268e2256848f1a43307eb12af80d88f3843bc4871cdd351`. The 60,338 explicit affine transforms and trace are in that archive, not downloaded during default replay; the T20 scripts embed its certified representatives.
- [Prior eleven-cap46 stability proof](https://github.com/mxym/math/blob/7b88fc83fc56b211f7f6a0e55f8955fffdd621ee/research/theory-2026-11-20/binary-sidon-eleven/exact48/stability47/README.md), and [the prior H46 max-ten29 exclusion](https://github.com/mxym/math/blob/1b0d053b4eca9c8c0fe364673cbaa7df06a2d574/research/theory-2026-11-20/binary-sidon-twelve/upper79/README.md) in §(I); the latter [fixed archive](https://github.com/mxym/math/blob/1b0d053b4eca9c8c0fe364673cbaa7df06a2d574/research/theory-2026-11-20/binary-sidon-twelve/upper79/Sidon12_no80_upper79_v1.zip) has SHA-256 `2b20bed8bdb697e0e9850e46b6125c458acd1c3bae93427697ee4c55cb7297`. Independent proofs and code inputs are not assumed to be newly recomputed by this package.

## Replaying

On x86-64 Linux use Python 3.10+, a recent Node.js, GCC C++17 and GNU binutils. Keep assertions enabled. Quick checks use only the included files:

```sh
sha256sum -c SHA256SUMS
python3 analytic-check.py
python3 k8-check.py k8-0-368.json k8-369-737.json k8-prelude.js k8-driver.js
python3 check-finite.py
(cd q22; python3 check.py)
```

Full per-branch commands and half-open sharding options are in the linked notes. The K8 search's limit sets an absolute exclusive end in its selected-owner list; the K9 limit is an absolute exclusive end in the unfiltered U9 list; the T20 limit is the **length** of a consecutive source range. Do not merge numerical shards on unequal source flags, or accept an exit code without checking both the true owner interval and zero legal leaves. Check exact counter provenance in the source index.

Executable SHA-256 identities after bytewise concatenating with no inserted separator (the prelude already ends with LF):
- K8: `deaee25fe64f352dc2851b7ae8d99851db010dabbc34a328ae535e663ac9e8e2`
- K9: `264ad2f0261efe83de5f883f29b9fb508f7b326700552b21254a40d7ad50590c`

The original exact driver bodies are unchanged; the published preludes correct a generic input-header comment only. The combined previous evidence identities were `667d903075df748200be923ffa8e76559e6c8dab4389ea25495cedaa42965835` for K8 and `41e7d32464ce485491a32233917c1ece68ed79eada3023aa9c98d09b6fa9f7a9` for the uniform native K9 engine. Recompile standard native code locally; no binary executables or system-dependent search snapshots are required.
