# Exact bare-zero cap inventory removes the 300σ penalty

Zhang, Yongxian · 2026-12-20

Use the [preceding missing-clean-caps proof](./initial-cap-price.md) with the old residual E. At a point let q be the number of bare zero axes: exactly one incident zero cell, and no V, preservations or reversals on this axis. Every good eligible double edge needs one such cap axis; one physical axis can certify only the edge between its two signed neighbours. Hence the number of good double edges is ≤Σq, without any assumption about their cap points being globally distinct. Previously Z0 counted all zero cells and q≤2z_x at each root.

Starting from the older count of eligible ends Σ(c−N), restore every locally dirty 2V sign (N) but debit one *poor clean* axis when its positive-side U count is >0 and its opposite U count equals 2. To verify this refund at an actual 2V edge: when both ends dirty, both losses were fictitious. When just one is dirty, the true opposite (clean) end has d_pos>0 because the U at the dirty end are at least the V multiplicity on its other physical sign. If its d_opp≥3, its reserved two nonpair flags in L are unused precisely because this edge is not eligible (at its dirty end). They provide 228, sufficient for the 114 refund. If d_opp=2, the new poor-axis debit cancels the 114 refund. The d_opp cannot be smaller. Real bad eligible edges still cost their own 228 in distinct triangles by the existing proof. Reorientations can change neither the dirty/clean signs nor bare zero axes; an adjusted bare-preservation axis had no V or zero to start with. Thus, letting p be the number of poor clean axes, an available independent lower bound is
    E ≥ Σ[m′+114L+114(c−p)−57v−228q].
No 57 per V angle is included here. The same 228 bad-cap fee has not been spent twice.

The exact point statement is
    m′+114L+114(c−p)+228(2z_x−q) ≥114v.
To reproduce it with the accompanying parametric integer code run beta=0, aval=228, where the extra point expression 114r−aval·o is exactly 456z_x because r=4z_x+2o at the root. The stage-one DP has 483 balanced nonempty bins, of which 17 negative coarse prices need the exact stage. Its full (v,r,margin) list is:
0 2 9999999
0 4 0
0 6 228
1 0 9999999
1 2 9999999
1 4 40
1 6 10
2 0 9999999
2 2 74
2 4 20
3 0 0
3 2 30
3 4 168
4 0 40
4 2 178
5 0 188
6 0 168

The large sentinel marks diagrams that do not exist even locally, not a positive graph lower bound. As before, the exact pass only relabels abstract axes within one point and never presumes a symmetry of the SRG. Combining the two displayed inequalities yields
    E≥228V−456Z0,
equivalently 7h_cov+28δ+112V−47σ−19Z0≤7B. If V is large and Z0 small this is stronger than the 60σ price; the two may be intersected but not added.
With Zmax=δ−9j−2k−3ell≥0 from the actual selected heavy sides, E≥228V−456Zmax. At n3=1641 the new gate leaves 51 (g,V) pairs / 8,680 source rows from the same previously filtered table. In particular, the g=50 class consists only of (V=51,z=0,y=80,H=158,E=6252) and (V=52,z=1,y=81,H=144,E=6520), where z=3σ. The minimum V is still 26. No full endpoint elimination or graph nonexistence is asserted.

Replay: g++ -O3 -std=c++17 bare_domain.cpp -o domain; g++ -O3 -std=c++17 bare_exact.cpp -o exact; ./domain 0 228 > bounds.txt; ./exact 0 bounds.txt 228 > checked.txt (17 rows; no negative values).


Use `python3 endpoint.py` for the exact 70→57→51 arithmetic comparison, retaining all [previous source inventory constraints](../2026-12-20-pure-source-inventory/).
