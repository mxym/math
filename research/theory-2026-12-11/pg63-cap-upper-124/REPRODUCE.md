# Fixed author package: upper 124 for #090

The proof, fixed certificates, and author computations establish an upper bound only; independent checks are separate from the full replay. Neither earlier fixed upper125 nor its published snapshot is changed.

The main proof is README.md, with 2026-12-11-pg63-N125-upper124-audit-details.md and two author-log files. The new proof scripts and optional boundary controls are listed below. Run the commands from this directory with the dated source filenames and exact UTF-8 bytes preserved. The three explicitly reused old geometry files keep their 2026-12-11-pg63-N126- prefix, from the prior fixed upper125 manifest, SHA pinned there. Primary projective input: Barát–Edel–Hill–Storme, JCMCC 49 (2004), [primary paper](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf) and §3's Hill–Jones citation. Do not use an earlier global exclusion instead of these local results.

## Reproduction

    python3 2026-12-11-pg63-N125-verify-all.py --list
    python3 2026-12-11-pg63-N125-verify-all.py --group no9
    python3 2026-12-11-pg63-N125-verify-all.py --group low
    python3 2026-12-11-pg63-N125-verify-all.py --group middle
    python3 2026-12-11-pg63-N125-verify-all.py --group high

The driver dry-list successfully listed 53 jobs. Run without -O. Native mode is Linux x86-64, Python 3, g++, and GNU ld; source uses g++ -std=c++17 -pipe -O3 -fPIC -mpopcnt and GNU ld shared to an anonymous Linux memfd. See the driver/author log for exact invocations and actual versions. Parallel sharding is supported by the pair verification CLIs; allow hours if running everything serially. The author replayed all mathematical ranges, both explicit transport geometries as appropriate, and the r4 four final shards; not a fresh end-to-end rerun of the monolithic driver after adding result assertions. Several fixed scripts add a final zero assertion/labels only to already-run mathematical cores; exact r4 final source was run itself in every shard, including from-start. Compound high proof uses both clipped color bounds and exact affine cap testing, as applicable by row.

Old geometry only: J9-K18-projective-cover-verify.py (b7391323de5e401227233adb46f14cfa2ea71c30e41f736500537341cd69f80e), J8-three-orbit-verify.py (db911b6baba6ac81e74897c264615f6693620b2f37aad7ef936dc19ec3b535cc), and max45-K18-J8-projective-cover-verify.py (9738707b423c1226c8e948431a49e8c6b7ae61a4c0d3330c77edae654eea2f03). All ambient thresholds N=125, fresh physical tails and new final combinations were proved separately. The earlier local good/bad classifications, H46/H47/H48 interfaces and K19/Q normalization are the unchanged scoped inputs cross-referenced by the N128 upper127, N127 upper126, and N126 upper125 manifests. The H42/H44 counterexample checks and Boukliev paper comparison are optional context, not premises.

For independent replay prioritize H43 no-other20 assumption, H44 ordinary common normalization, K17 all-flagged transport / reflag argument, the effective triangle bound with padding, and r4 exact row coverage. Terminal r4 sums are 444 orbits, 58,905 literal left deletions, 76,285 completed raw leaves, 76,229 charged hits, three unclipped candidates all eliminated by the true ≤23 per shore. First 160 replay session39481 ran the same fixed source and returned 19,805 orbital weight /1,689 leaves /1,689 hits /0 true. Fixed snapshot is an upper bound, not the exact cap maximum.

## SHA-256 (UTF-8 exact contents)

```
2026-12-11-pg63-N125-upper124-author-runlog.txt e12c0a399819e34d1cd52894e2314b9b8ccb5dc99d09952b205e1bbfd930089e
2026-12-11-pg63-N125-upper124-author-runlog-part2.txt 137fabcb42e21e6ddfbfea09c5305fddfc3d05ed8d02957359422b46eabc34eb
verify-all.py 483f5ec1c0b6305bbfef27a8f5153e530cf554d6a2622a37d8f6bb72620ae84c
bad20-physical-verify.py 990a27426bc958ed0304b4368d4ba2dc9402842c6003d443566ccaffa1e3630e
J10-physical-verify.py 1fb897e81d1a24d9a4a58929ac8c14044257b0ae931b9fec8a387ca852d8ac04
J9-H47-double-physical-verify.py d4a61f93c0db4c550ee35e247de692c0ad74bf06e9fa683ddb6392ec7634fca5
J9-H46-mixed-physical-verify.py 6da64e40bb4628d08316875ca0ada42efc7c8ad272018183bd9ca7131be48a0d
max44-K17-pairs-verify.py 738b23e342225042011e2b198207c8a835f5045a168565b720482694e4874c44
max45-K18-26-27-verify.py c2ba8abe172c1205c36159a35f2dcdc88bfb7d2e3b30c1ec39a4e3f7137a825b
Delta-triple-balanced28-verify.py b8583c4783cc520d18567486d892a2e221803c67313f7a4fab71f6443763136f
Gamma-triple28-verify.py 5964504169cb81511d75b42a9146a399b8400bd7f86071160654e8b29033e8e9
Delta-four-balanced40-verify.py 56120d8dbd096825faf74f43f01a7283c536068512e9e87c6e37e2be14c25ab5
Gamma-four-balanced40-verify.py 26b142163e6c6356947cbb9ebfd150ef1d32e6aa5fa7bb1b25057ab4884fb1b2
ordinary-K19-H44-classification-verify.py d3c8251bbe06f79193180bda2bdfa3033a1fa3c669c1c3ff42fc8b89c4676107
H48-double-K19-24-24-verify.py 6b49acc63d4bd19b57316e425a607457a47fa0775057766b44f3b88cd79e432e
Delta20-H43-classification-verify.py 3ff5f32e6fa91114f2d3c20bdff0eef5a8cacaddf0db1ff899a853c78be626ce
Delta-four-quota13-verify.py 5bf458c5a0c7089c1d5a11bcad111cbb0a3104011bbe1f65f767c9da31edc1f6
Delta-high-raw-verify.py 3ef4a096521f05b13a8d092428f6f3a29f9720138d386f790c92889c568ed223
Delta-high-coupled-footprint-verify.py 6483895c16013bc640e88de73b545227dbb9fcbf0b044eed90db182e40c4fee8
Delta-high-fractional-union-verify.py f12508e9a7ae479ea3a95f3bdcf4b24898e006f48abebec2880dc4e5c310c3a0
high-r5r6-negative-exact-verify.py beed07b1737a64e66ea73ae73bb4689723ed05ee971e3c3b3cbb3498bb5719eb
Delta20-H42-alien-witness-verify.py 53c5b1a4c5ccc9e53d3fbb8a31f673a822702d8f6e47301288a38d37fbeeff32
H44-witness-verify.py a2f650efc4e8120da564c9d2e93c956e03604ce76475921fffe93dff6f624cce
Boukliev-H44-verify.py f0dbdd73124a1132c3cf38c682f9e3d9cdc2cab2a9fef245cd3b4b7efefccf9a
J9-H47-H45-physical-verify.py 62ec36448a3b9e9b6ab246108f03235eb3cfb51197d9a940d88d2b8f02eceedb
J9-K18-balanced-26-27-verify.py 7e12b43994f78947865ae970330882f7a6987797a5684711666900107900ea9b
max44-K17-projective-cover-verify.py 11ae57825e65215db6606121c07fff3c4e23bdd8bbef209cb33cc5ebf0e5db77
```
