# Simultaneous footprint quotas exclude complete nonaligned Fano orbit 72

Research progress, 2026-12-20. Zhang, Yongxian.

Assume a norm-14 Fano field with the binary-rank-14 Baker split in a hypothetical SRG(99,14,1,2). On the old fourteen triple sites, fix one signed shore's equality-of-label matching pi to the unique disjoint-triple mate delta. Up to the T0 action, exclude the orbit of actual induced adjacency M=(0,3)(1,2)(4,7)(5,8)(6,11)(9,10)(12,13). Its weight is 42. This is one of the 612 normalized M in the delta-shore slice; all opposite-shore fibers and compatible signed labels in this orbit are covered. Its M has no pairs in common with pi. This does not exclude the entire slice or settle graph existence. The separate [previously excluded orbit 12](../2026-12-20-fano-delta-nonaligned-orbit12/README.md) is not counted here.

For input geometry 72 the portable complete ternary stage (64-bit mask, checked fourteen triples) yields 6,624 normalized seeds. Of these 4,872 have a negative integer quadratic-direction certificate, 718 lack sufficient single footprints, and 954 fail the forced twin/extension conditions. All 80 exceptional seeds are physically identified in the included terminal receipts and index manifest. The 35 old vertices are P=0..6, N=7..13, Z0=14..20, Y0=21..34. The remaining eight Z1 have no old neighbors; all old pair deficits must therefore be filled by the 56 remaining Y2 sites. An actual Y2 footprint f contains one P, one N, one Z0, two Y0; footprints are distinct because any two vertices have at most two common neighbors. The 28 unordered Z1 pair labels each have exactly two Y2 sites, the twins, with disjoint five-contacts. Thus the actual 56 footprints are also the disjoint endpoints of 28 candidate twin edges.

As in the baseline Fano real-kernel gate, every possible new row must annihilate the old real Gram kernel and have a nonnegative Schur diagonal. A rank-deficient core whose candidate feet omit a required old cell is impossible; this closes 36. In the mod-3 secondary ambient, dimension three and determinant class 1, the restriction to the eight old contrast vectors has rank three or two here. At rank three the old radical is zero in ambient space, so a twin difference must pair to zero with every old radical vector and its residual norm after projection must vanish. At rank two take a nonsingular old 2D part, whose orthogonal complement is a nondegenerate line with square class inverse to the old determinant (equal to that determinant over F3). Its only norm-zero vector is zero, so again every old radical vector maps to zero in the ambient space. However the projected difference now has either norm 0 or that line's nonzero square class; both possibilities MUST be allowed. This distinction is implemented in fano35-kernel-ternary-rank2.py. Twin compatibility also respects strict old-contact disjointness and real 2x2 PSD. This leaves five rank-three deficient old cells and one rank-two deficient cell, the latter at seed 2156 (e.g. old pair (2,7) needs one, has zero). For the other 38 no isolated cell deficit is needed for the conclusion.

For each old unordered pair c={i,j} define b_c=2-A_ij-(A^2)_ij using the 35-site induced adjacency. Assign any signed integer y_c; define w(f)=sum of y_c over the ten pairs inside a footprint f. If the full graph exists, the 56 actual sites must satisfy sum w(f) = L = sum b_c y_c. Let U be the union of endpoints of all remaining candidate twin edges and E the possible unordered twin edges. Two necessary upper bounds are
  (I) L ≤ sum over f in U of max(0,w(f)).
  (II) for any nonnegative integer z_f, L ≤ sum_{f in U} z_f + sum_{{f,g} in E} max(0,w(f)+w(g)-z_f-z_g).
The first uses distinct footprints. The second follows by summing over the actual matching and bounding its penalties by the total z on all endpoints, each used at most once. Both bounds are intentionally permissive: no solver's infeasibility verdict is used. For the 38 cores we provide actual integer weights, their independently computed L and right-hand capacity, and their positive integer difference. There are 29 failures of (I) and 9 of (II). The stdlib-only verification rebuilds the old adjacency, the demand of each pair, the 10-cell weights, the allowed endpoint union and every edge cost; it asserts L exceeds capacity. The 38 weight records and exact foot/twin arrays are supplied, along with fano35-delta72-complete.tsv listing all 80 exceptional indices exactly once by mechanism. The optional scipy LP is only a witness finder. Example: seed 4203 has ternary rank two and does not fail the isolated-cell gate; 975 possible footprints participate in 1,448 admissible twin pairs. Its matching certificate demands 46 units while even the relaxed upper bound is 45.

Reproduce from this directory (a standard-library fast verification, and an optional independent fresh reconstruction requiring NumPy/SymPy, a C++17 toolchain and GMP):

    python fano35-delta72-verify.py > rebuilt-manifest.tsv
    cmp fano35-delta72-complete.tsv rebuilt-manifest.tsv
    python fano35-delta-geometries.py
    c++ -O3 -std=c++17 fano35-partial-gram-fast.cpp -o stage1
    c++ -O3 -std=c++17 fano35-bulk-schur-v3.cpp -lgmpxx -lgmp -o stage2
    ./stage1 fano35-mate-delta-geometry.dat 72 73 > rebuilt-seeds.txt
    cmp fano35-delta72-clean-seeds.txt rebuilt-seeds.txt
    ./stage2 fano35-mate-delta-geometry.dat 0 < rebuilt-seeds.txt > rebuilt-terminals.txt
    cmp fano35-delta72-clean-results.txt rebuilt-terminals.txt
    OPENBLAS_NUM_THREADS=1 python fano35-delta72-verify.py --rebuild > from-scratch.tsv
    cmp fano35-delta72-complete.tsv from-scratch.tsv

The last command reconstructs every one of the 80 old kernels and all surviving footprint/twin lists (plus the 42 direct deficits), then checks the same 38 integer cuts without invoking an LP. Reordering strictly negative witness discovery can change a particular integer direction but never substitutes for verifying its negative value. Geometry numbering and all counts are local. No graph automorphism or global mod-7 rank is assumed.


Companion archive SHA-256: `2aa044698be4cf8ffc70a61d020b4013b141fdff01b877517269028f51977df8`.
