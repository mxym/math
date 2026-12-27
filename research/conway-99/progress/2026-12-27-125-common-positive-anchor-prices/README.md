# Common positive anchors: small distance shells for genuine 125 pairs

Zhang, Yongxian

Let Y,Z be genuine 125 fields in a hypothetical SRG(99,14,1,2); d=||Y−Z||². Fix *any* subset S of their common positive vertices, not necessarily the full intersection. Write k=|S|, e=e(S), D_S=Σ_{s∈S}(3I−A)e_s. Both positive shores are matchings, with at most two edges. The following transfer works in all ranks and palettes:

    F=D_S−Y−Z,      charge(F)=k−2,
    ||F||²=100−15k+2k²−14e−d.

Indeed d_s·Y=d_s·Z=9 on S, and ||D_S||²=21k+2k²−14e. At each point of S the value of F is 1−deg_S(s), so the k−2e isolates in S are known positives and the endpoints of its e edges are known zeros. For k≥2, ΣF(F+1)=||F||²−11(k−2); the named positives spend 2(k−2e). This recovers the bound d≤122−28k+2k²−10e from [the common-shore witness inequality](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c) and identifies all equality outputs explicitly. Higher-rank absence of a *true* equality shell now makes the bound strict. We do not claim the numerical interior bound is new.

**Small anchor count: stronger than that witness bound.** The usual neutral and charge-one floors give:

| Common anchor pattern | What follows |
|---|---|
| A single positive | d≤66 |
| Two nonadjacent positives | d≤64; equality gives a true 014 on whose positive shore both anchors lie (after orientation). |
| A positive edge | d≤50 unless Y+Z is exactly D_S, the ordinary common-edge reflection; in that exceptional case d=64. |
| Three independent positives | d≤52; equality yields a true 121 with all three in its positive shore. Thus at most 7g distinct 3-sets can attain 52, because a 121 has five positives and only one positive edge. |
| A positive edge and one further isolated positive | d≤38. In particular no two fields at distance ≥40 share a positive edge *and* any other positive. |

For k=1 use the opposite charge-one orientation; for k=2 the neutral field cannot be zero when an anchor is isolated; for k=3 the floor is 21 irrespective of e. The minima and the positive-shore shape of a genuine 121 are recalled in [the isolated 121 star theorem](../2026-12-26-121-positive-star-code/README.md).

**Four independent common positives.** Such a pair always has d≤42. At 42 the charge-two F is genuine 230 and its positive shore is *exactly S*. In the absence of a true 230 such a pair has d≤40. At 40, F has norm 32: its four known positives leave just two units of excess in ΣF(F+1). Thus there is either a fifth positive, giving a true 232, or a unique negative double z and all other entries are −1 or 0 outside S. In the latter case F+d_z has charge three and norm 35 and takes value +1 at z. Its excess is two, so it is a true 335 with z as its only positive. Its ten negative neighbors at z and its four zero neighbors follow from its eigenrow; the four zero neighbors are exactly S when undoing the shift. Therefore the number of **distinct independent four-sets** attainable at d=40 is at most 5U₂₃₂+U₃₃₅, where populations have the ordinary positive-charge orientation. This is not a bound on the number of decompositions per set or per field. The injective relation between a prescribed 335 and its four zero neighbors does not assert any candidate set is realized.

For comparison, at k=4 with e=1 or 2 the old d≤32 or 22 equality similarly produces a genuine 226 (two isolated positives) or 222 (no positives). In general equality gives a signed-unit field whose whole positive shore consists precisely of the isolated anchors, unless k=2 and the charge and norm both vanish. This is a graph-theoretic shell receipt, not a claim of global exclusion.

**Use on the two no-230 rank-38 supports.** At a fixed clean key, any far pair (d≥40) sharing two extra positives in addition to the two positive key sites can only have d=40 (and pay the preceding 232/335 inventory); if those four contain an edge no such far pair exists. In a ≥42 subfamily, every pair shares at most one extra positive. This conclusion does not require tightness, an independent whole positive shore, or agreement about which negative gate is clean.

Run `python3 verify.py` for the exact arithmetic and equality-shape checks.