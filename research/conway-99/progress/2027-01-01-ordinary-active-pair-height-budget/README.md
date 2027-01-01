# An active-pair budget for both shores of an external ordinary line

Zhang, Yongxian

At a station c of a putative station-rank-38 SRG(99,14,1,2), let m be its through ordinary 016 lines, k its active tips (neighbors lying with c on an ordinary line), j the number of complete mate pairs among the active tips, and s the number of distinct full-square tip pairs. Let z be the number of ordinary lines external of height two at c. Write I for the total number of occurrences of their tips on unused edges from c. Among the nonempty unused tips, let d be their number, w their *actual* number of mate pairs, and v=binom(d,2)−w. The gap count

    G = binom(k,2) − j − s − m

is the number of active nonmate pairs not selected by any through line. Let R* count single half-squares missing c with both wings on unused edges to c. Then on every palette

    z ≤ G + 2v + 12w,
    I ≤ z + 2v + 12w + min(G,R*),
    I = 2z + R* − G*,       0 ≤ G* ≤ G,       0 ≤ R* ≤ v.

Here G* counts same-sign shores of the z lines for which both tips are active. None of the new bounds assumes that generic nonedges cannot carry *two* opposite ordinary lines. The coefficient two uses only the [no opposite triple theorem](../2027-01-01-ordinary-no-opposite-triple/README.md). If that theorem is not assumed, use three in place of two (or two when no genuine 018 exists) in all opposite-pair bounds below; the equality for I is unchanged.

## Actual local counts

The [height-flow theorem](../2027-01-01-ordinary-height-flow/README.md) proves that each through line selects five full pairs and one private pair on its four negative tips at c, oriented positive at c. A private pair cannot belong to a different through line. Thus precisely s+m distinct active nonmate pairs are selected. An external height-two ordinary line has two tips on each shore. Each same-shore pair has c as one of its common neighbors, the other one being in the line. By the rank-38 same-shore theorem two distinct lines sharing a same-shore pair (after aligning signs) must contain both common neighbors. Hence the two pairs of any external line are unavailable to every through line and to every other external line. In particular each all-active such pair spends a *different* gap.

At each exterior line let i,j be the tip counts of its two shores on the nonempty unused tips, sorting the two counts in this paragraph only. Empty tips cannot lie on ordinary lines. Thus a shore with count zero has both tips active. A shore with count two gives a half missing c: the tips and their other common neighbor are in the line. This is a *single* half, since a second half on this square would have to include c and one unused edge. Conversely every single half counted by R* arises in this way: its two endpoints force ordinary height two at c. Thus the actual six populations n_ij, 0≤i≤j≤2, satisfy

    Σ n_ij = z,                         Σ(i+j)n_ij = I,
    Σ([i=0]+[j=0])n_ij = G* ≤ G,       Σ([i=2]+[j=2])n_ij = R* ≤ v,
    Σ ij n_ij ≤ 2v + 12w.

The last sum counts *opposite*-sign pairs, with multiplicity, at the same station. Each nonmate pair is a physical nonedge and carries at most two opposite ordinary lines. Each mate pair carries at most twelve exterior height-two lines, by the individual unused-edge incidence bound in height-flow. The sorting forgets signs only between shores, not within them; there is no division by two in these sums.

Each line either spends an active gap or involves at least one opposite-sign unused-tip pair. This proves the upper bound on z. For one shore, i=1−[i=0]+[i=2], giving the identity for I. Finally i+j≤1+ij except at (0,2), where the deficit is one. Each such exception consumes one active gap *and* one R* mark, proving the second bound. The [half-square transfer](../2027-01-01-ordinary-half-square-transfer/README.md) inequality for O+z already subtracted R*: do not subtract the same mark again. For a conservative mate bound replace w by any upper bound and v by binom(d,2) minus that upper bound in 2v+12w; if additionally using R*≤v use its actual v (or keep R*≤binom(d,2)).

For k=12,j=5,m=23,s=36 or 37 the two unused tips are nonmates, G=2 or 1, so z≤4 or 3. For k=11,j=4,m=19,s=32 and k=11,j=5,m=18,s=32 the gap count is zero: *both* shores of every external high line hit an unused tip. These examples are local consequences, not exclusions of those signatures. Run `python3 -IB verify.py` for the complete per-line signatures and small integral population checks. No external inputs.
