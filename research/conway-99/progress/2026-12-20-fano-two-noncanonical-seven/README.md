# Two noncanonical matchings cannot occupy more than seven disjoint-triple pairs in total

Research progress, 2026-12-20. Zhang, Yongxian.

In the binary-rank-14 norm-14 Fano split for a hypothetical SRG(99,14,1,2), let M be the actual matching on the fourteen Y0 sites, pi the equality-of-parent-label matching of either one signed shore, and delta the canonical matching of disjoint Z0 triples. Set a=|pi ∩ delta| and b=|M ∩ delta|. **If pi and M are both different from delta, then a+b ≤ 7.** This is an overlap sum, not a bound on |pi ∩ M| and not a theorem about general graphs with arbitrary parameters. If either matching equals delta, this note makes no claim about (7,1)/(7,2). The two ordered parameter pairs (3,5) and (5,3) are treated separately.

By the [earlier two-high-alignment result](../2026-12-20-fano-delta-four-alignment/README.md), min(a,b)≤3. A noncanonical perfect matching cannot coincide in six pairs with delta: the two leftover vertices force the seventh pair. Consequently a,b≤5 under the hypotheses, and a+b≥8 would force (a,b)=(3,5) or (5,3). The common edges of M and pi all belong to delta because an actual edge may have just one common neighbor, already its shared parent. There must be at least one such common edge for each of the two parameter pairs (3+5>7).

The independent standard-library geometry replay enumerates all 23,412 labeled perfect matchings whose endpoints share at most one triple coordinate, by pairing the first remaining site with every permitted partner. Of these 693 meet delta in exactly three pairs and 21 in exactly five. In each order, remove shared edges outside delta and quotient by the order-42 coordinate group of the unique T0. In either order, the exact labeled counts at k=|pi ∩ M|=1,2,3 are 2079,8316,2394, and the respective orbit counts are 53,198,63. The k=3 layer already has a separate complete exclusion for arbitrary assignments ([previous 688-orbit proof with portable replay](../2026-12-20-fano-binary-fiber-matching-two-bound/README.md)); it is not counted anew. The remaining 53+198 per order give 502 geometries to be resolved here. The complete selected geometry rows and per-geometry checksums/counters are supplied.

The same portable template enumerator, now filtering precisely these rows, yields 185,637 full ternary-admissible signed labels for the 106 one-common-edge geometries; seven need the low-rank kernel check and all seven have a deficient mandatory footprint cell. For the 396 two-common-edge geometries there are 121,254 such full labels; two need that secondary check. One already lacks enough real/kernel-compatible contacts; the other, geometry 13531 / batch seed 246 (index 6134 in the bulk k=2 canonical chunk), has ternary rank two and 441 real-compatible single footprints. Its old regular ternary two-space has a nondegenerate one-dimensional orthogonal supplement in the necessary square-discriminant three-space. Thus the old Gram radical pairs to zero with any twin difference and the remaining ternary norm must be either zero or the regular determinant's square class, not just zero. This leaves 283 endpoints of 231 possible twins, but each of the three different old cells (1,12), (3,11), (16,33) requires one endpoint and has zero. Their required valencies, scalar modulus and positive-semidefinite filters are checked by the included replay. No case remains; the two new orders together cover 306,891 normalized labels. No real or modular-7 global rank or global symmetry is imposed.

The compact archive supplies source, selected geometry rows, and a per-geometry manifest. The small companion archive contains the complete input of the nine low-rank residual cases and an independent verifier: extract it into a separate directory and run `OPENBLAS_NUM_THREADS=1 python verify-nine.py` (Python with NumPy/SymPy for the real and ternary checks). The bulk search can be reproduced from the compact archive; full raw batch outputs are not needed for fresh generation and are not included in these two archives.

For a fresh search, regenerate the unfiltered input universes first, compile the portable binaries and run the checkpoint-aware driver from empty output directories:

    c++ -O3 -std=c++17 fano35-one-geometries.cpp -o geo1
    ./geo1 fano35-mate-one-geometry.dat > geo1.log
    python fano35-two-geometries.py > geo2.log
    c++ -O3 -std=c++17 fano35-partial-gram-fast.cpp -o fano35-partial-gram-fast
    c++ -O3 -std=c++17 fano35-bulk-schur-v3.cpp -lgmpxx -lgmp -o fano35-bulk-schur-v3
    OPENBLAS_NUM_THREADS=1 python fano35-delta53-campaign.py
    OPENBLAS_NUM_THREADS=1 python fano35-delta53-verify.py --last9

The first two input generator invocations must follow their documented output convention (file vs stdout); see the file entry points. NumPy/SymPy are needed only for extra real kernel and ternary checks. The nine low-rank residues and final rank-two recheck, the fully named (3,5)/(5,3) denominator, and the previous min≤3 proof are separate parts of the argument. The new manifest's SHA-256 is 3c96bae86770a81d1edb7fbb916a96e2900e2ebf8b4bafe9d9a1791f7483a186.


Archive SHA-256: compact `3dee2b6351f6421500eddca32cfea785045533a31fb2609e6a88018d06f5616e`, nine-leaf replay `b8ca19db0b1e1fe29abd7491aa3e20c1d425d037d4147b1576622346faf94c20`.
