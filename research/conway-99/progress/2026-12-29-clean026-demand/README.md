# Two zero-mate pairs at a single 337 root share the defect bill: thousands of completely clean 026 matchings are forced

Zhang, Yongxian

Call an unoriented genuine 026 axis **clean** if each sign induces a matching plus isolated vertices and every internal edge of either sign has its triangle completed by the opposite sign. A clean axis with no internal edge is allowed but contributes no marked edges. Let N_c be the number of clean axes; R_c their marked-edge count, adding both shores. In the rank-38 entrance without 018 and with 026:

|337 fields B at most|fully clean marked edges at least|distinct **nonempty** clean axes at least|
|--:|--:|--:|
|4387|32371|4047|
|4500|26137|3268|
|4800|9625|1204|
|4900|4484|561|
|4950|1914|240|
|4987|12|2|

Also B≤5000 implies **at least 74,912 distinct clean axes** (possibly edgeless). This last bound does not imply positive marked edges for B=5000. None of the necessary populations is an exclusion.

**Physical accounting in all ranks and palettes.** Let T count all genuine unoriented 026 axes. On each axis write e for the common one-shore edge count, a for the number of shore edges with zero triangle cap (over both signs), w for the total P3 components on both shores, and r=2e−a−2w. The [two exact transfers](../2026-12-20-unit-26-37-transport.md) show e≤4 and give a true 337 for each a-mark and each w-mark. Their inverses give one a-mark per 337 rooted triangle of values (+1,0,0), and one w-mark at each common zero of the two 337 positive roots, at most one per 337. Taking both signs on each **unoriented** 026 accounts exactly once for the oriented negative marks of those maps. Put R=Σr and W=Σw. Thus r is the number of opposite-capped isolated edges, exactly 2e on a clean axis.

First bill only axes with a>0. For each of their a marks debit 1/a toward their count and r/a toward their marked-edge total. Fix one positive root p of a 337 b. Its four zero neighbors comprise m=0,1,2 pairs joined by edges inside the seven disjoint mate edges on Γ(p). If m=1 the sole receipt costs at most 1 and 7; the latter holds since a≥1. If m=2 name the pairs ab and cd. Under the transfer at pab the axis is represented by u=b−D_{pab}, with D=3I−A. It has u(p)=0,u(a)=u(b)=−1. Since c,d each see p and neither a nor b (the link is a matching), u(c)=u(d)=+1. Hence cd is another actual zero-capped same-shore edge, this time on the other sign. In particular **a≥2** on this specific receipt, and likewise for the one at pcd. No assumption that the two receipts are distinct axes is needed. Each costs at most 1/2 and (8−2)/2=3. In all cases the total debit at one root is at most 1 axis and 7 marked edges. There are exactly 2B roots.

The remaining unclean axes have a=0 and w>0. Debit 1/w and r/w per path mark, at most 1 and 6 because e≤4. There are at most W available path marks (some may already lie on axes with a>0 and are not debited). Therefore, without any rank or marking assumption,
```
N_c ≥ T−2B−W,            R_c ≥ R−14B−6W.
```
The second estimate cannot be obtained just by dividing the global triangle count by two: it is a per-receipt saving on the images of the roots with two mate pairs.

**Original-coordinate certificate.** Write C=238392a3654−9g and W=2860704a2813 as in [the established corrected stock](https://github.com/mxym/math/commit/4435a373446660f907fae44576a603251b3c3da7), so R=C−2W. Exact rational addition on the original 221 coordinates proves two affine lower bounds for C−8W−14B (112 and 113 multipliers) and one for T−2B−W (98). They hold on the whole second entrance, not just when a cap B was imposed in identifying a dual: the checker isolates and prints the nonnegative multiplier of that cap to recover the unconditional plane. Finally every clean axis contributes at most 8 marks, giving the last column.

Run `python3 -IBu verify.py` from this directory in the repository, or supply the original three file arguments `atlas.zip base.py stock.py`. Only Python's standard library is used; assertions must be enabled.
