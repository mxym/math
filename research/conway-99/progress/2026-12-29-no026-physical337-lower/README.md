# At rank 38 missing 026 forces at least 1,655 genuine 337 fields

Zhang, Yongxian. In any putative SRG(99,14,1,2) of rank 38 over the seven-element field, if no signed-unit 026 exists, the number B of actual positive-charge norm-37 (337) fields is at least **1655**, regardless of any 018/020 inventory. This excludes positive populations 1…1654, not all positive populations. Previously the uniform lower bound across the entire no-026 domain was 52 and the D≥69 subdomain had a stronger lower bound. No assumption setting B equal to zero occurs below.

Use the [53 original-coordinate occupancy invoices](../2026-12-29-no026-complete337flags/README.md) on the true 337 fields, the [at-most-ten actual Fano lines](../2026-12-26-rank38-fano-ten/README.md), and the [018 orthogonal five cap](../2026-12-29-016-native-orthogonal-five/README.md) in the same-residue decomposition argument of the [preceding price](../2026-12-29-no026-forces-337/README.md). Also, the [all-rank nonunit 125 correction](https://github.com/mxym/math/commit/5796f5beb8685ed86dc35e256db43448f71ba92d) gives 2E125−2A125+2Hraw−Jraw≤10D (among its other implications). The two classical weaker 125 rows Jraw−2Hraw≥−16D and Hraw≤A125+E125+16D are included with their [original definitions](../2026-12-27-125-exact-nonunit-triple/README.md). Here A125=344U125 and E125=693·344·a772 count respectively actual unit fields and their positive edges, not raw shells and not distinct host edges.

The six D windows cover 0…141; the three J windows cover the original Hoffman count 0…42. Thus all 6106 integer (D,J) pairs are covered, without fixing these coordinates to their numerical optimizer and without any cutoff on 020. Each of 18 rational certificates is reconstructed on all 221 coordinates, with strictly positive coefficients for inequalities and unrestricted coefficients only for identities. The global weakest exact bound is
```
B ≥ 59647858830840954387455117894796757 / 36051904244361947556762296207568 > 1654.
```
In particular B≥1655 by integrality. The aggregate is 2278 nonzero multipliers.

Run `python3 -IB verify.py` in the published checkout. Alternatively give (in order) the atlas ZIP, base verifier, stock checker, station replay.tar.gz, optionally the physical 337 flag checker. Only Python's standard library is required; the checker does not invoke or trust a floating-point optimizer.
