# Excluding B=100,200 on the rank-38 terminal-six face

Zhang, Yongxian.

We remove B=100,200, the immediately preceding [verified upper endpoint](../2026-12-22-terminal-six-upper-tree-100200/README.md). With the prior lower bound this gives **99,385≤B≤100,199** (difference 814) on the rank-38 six-family face only. This is not a nonexistence proof.

The [complementary upper cases](../2026-12-22-terminal-six-upper-tree-100228/README.md) are already below this B. Thus the two branches here are Q=1,T=E=H=0 with shared-zero flag G=0 or 1. The [fixed-extension 335 mod-five gap](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) and global G335≡5B (mod 7) imply G335≥10. This is the only additional nonnegative row. Global G014 is not assumed zero: the exact G=1 proof visits G014/2=1 as well as zero.

The two trees have 9 and 11 integer interval nodes with 3 and 4 empty leaves. Branch forms G014/2, L20, PV, Crel2, modG333, Crel1, modG335, G123, and PI have the same integral interpretations as in the pinned original low endpoint verifier and its [proof of integrality](../2026-12-22-terminal-six-low-tree-99381/README.md). Every node is an exact identity in its original-chart equality quotient: positive combinations of original rows and the new 335 inequality, plus signed coefficients of branch equalities. The verifier checks all children of the inward-rounded interval; no LP optimizer is required in verification.

Run `python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT` with the identical eight SHA-pinned sources as in the preceding upper proof (Python 3.9+, FLINT optional). The two certificate gzip hashes are checked before traversal. The independent exact verifier returned all 20 nodes and seven empty leaves, with no unresolved case.
