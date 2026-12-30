# Fourteen native Hoffman sets: 4,797 strict population obstructions

In a rank-38 Conway graph, suppose there are at least fourteen native Hoffman 22-sets but all their centered real vectors span at most eleven dimensions. The [published binary front](../2026-12-30-j14-binary-front/README.md) gives an ordered list of 4,807 necessary rank-eleven intersection graphs, after choosing eleven independent members. Here 4,797 of these graphs cannot occur. This is not a proof that all 4,807 fail.

For each candidate let b be the fourteen-bit membership mask of an actual vertex, x_b its nonnegative multiplicity. We use precisely the masks and integral upper and lower bounds of the front. There are 99 vertices, each set contains 22, each pair has the specified intersection 1 or 8. A triple with a singleton pair has intersection at most 1. A triple with all pair intersections eight has intersection between 3 and 4 inclusive, by the triple-eight lemma used in the front. Thus all the rows in the verifier are necessary for the actual graph on these same fourteen sets.

The checker turns equalities into both inequalities and applies the supplied nonnegative integer multipliers. For each certified graph the resulting left-hand coefficient of every physical mask is nonnegative, but the combined right-hand side is strictly negative (minimum absolute gap 2,736). It verifies each of the 59,736 nonzero terms, with no floating point, optimizer or tolerances. There are ten preserved graph indices (zero-based in the hashed front output): 202, 1870, 1871, 2050, 2077, 2157, 2245, 2729, 4002, 4104. "Preserved" does not mean realizable.

Run `python3 -IBu verify.py` in the repository, or pass the published front directory as the first argument. The default rebuilds the complete front from zero, then independently regenerates its full physical mask intervals, checks input and certificate hashes and verifies every integer price. A second positional argument may instead name a directory containing the already checked and hash-pinned `survivors.tsv`; this skips only the front reconstruction. Requires C++17 and Python 3 standard library.

Zhang, Yongxian.
