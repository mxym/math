# Finishing the global-rank-38 test on the 17,024 labelled orbit-74 Fano cores

Research progress, 2026-12-20. Zhang, Yongxian.

Use the [previous 14-site seven-adic Gram test](../2026-12-20-fano-seven-jordan-secondary/README.md) and the identical geo-74 data. All 17,024 fixed-input cores failed k=5; 15,457 also failed k=7. Here the other 1,567 all fail k=7, so this **entire specified input family** cannot be embedded in a graph with global rank 38. This is not a claim of eliminating rank 40, rank 42 or all Conway graphs; some inputs also fail other, earlier tests.

For a candidate new Y₂ vertex, the footprint in the old 35 sites is exactly five distinct sites: one positive signed site a, one negative b, one triple point z (among the old seven), and two Y₀ indices i,j. This is the 8/56/35 Baker subcase; the remaining two triple sites of the new vertex lie in the unfilled 8-set. Enumerate all 7³·binom(14,2) choices before filtering. An old-old pair touched by it needs positive common-neighbor deficit 2−Auv−(A²)uv. For an old site v the incidence in its neighborhood plus [v in the footprint] is ≤2: those are necessary bounds from the strongly regular equation. No value, orientation or adjacency of the two other new triple sites is needed for the Gram on this single Y₂ vertex, and no new-new adjacency is assumed. All unseen choices are therefore allowed as a superset. Distinct new vertices cannot have the same footprint because they would already share five old neighbors.

Form the full 15-by-15 principal Gram using the old 14-by-14 from the companion. The appended diagonal is 36−6B(a,b); its off-diagonal against old index h is

    12−21[h∈{i,j}]−7[z∈T_h]−9([P_h=a]+[N_h=b])−3(B(P_h,b)+B(a,N_h)).

Apply the same necessary second-layer rank/discriminant test with k=7. If fewer distinct surviving feet contain a given old pair than its deficit, the core fails. For all 1,567 residual cores this suffices; the optional twin check is never needed. Of the reported first deficient cells, 849 needed one and had zero, 298 needed two and had zero, and 420 needed two and had one. The first example, row 6 (input numbering from zero): the pair of old indices 0 and 8 requires two. Of all 51 locally graph-legal feet containing both, **none** pass the full 15-by-15 matrix test.

A fast C++17 congruence split (all masks 64-bit where needed) records the first deficient cell and its achieved/required counts for each residual input. An independent Python replay enumerates each *reported cell* directly from physical indices, without reading the C++ candidate list or transformations, and rebuilds each full matrix from scratch. It checks all 17,024 old matrices and **84,178** full candidate matrices in the 1,567 cells, confirming the exact tally above. No numerical rounding or timeout rejection. Reproduce in the directory of the preceding orbit-74 package (the same seed and geometry files):

    c++ -std=c++17 -O3 fano35-seven-foot.cpp -o seven-foot
    gzip -cd fano_delta_schur13/0074.seeds.gz | ./seven-foot fano35-mate-delta-geometry.dat 74 7 > receipts.txt
    python3 fano35-seven-single-check.py fano35-mate-delta-geometry.dat 74 fano_delta_schur13/0074.seeds.gz receipts.txt

The published output contains one line per input in the original order. For REJECT_SINGLE its final four integers are old vertex u, old vertex v, actual surviving footprint count, required count. REJECT_OLD reports second rank and character. The C++ entry for k=9 is an optional experiment and is not needed or claimed by this certificate.


Companion supplement SHA-256: `7b1e53e25939aae292eb44eb0f66af7a2260cee8eb89798fdb9597a22b0b7db7`.
