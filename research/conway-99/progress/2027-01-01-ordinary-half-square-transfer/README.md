# Half-filled squares cancel ordinary height transfers

Zhang, Yongxian

In any putative station-rank-38 SRG(99,14,1,2), count genuine ordinary 016 lines up to sign. No short-field family is assumed absent. At station i, write m,k,j,s for its through lines, active tips, complete active mate pairs, and distinct full tip-pair labels. Let z count external ordinary lines of height two. Write O and I for the actual sums of outgoing and incoming height transfers on unused edges as defined in the [ordinary height transport theorem](../2027-01-01-ordinary-height-flow/README.md). Set

    U = 84−s−2m,                 B = binom(14−k,2)−(7−k+j),
    A = max(0,s+2m−binom(k,2)+j).

Thus U is the number of remote stations sharing no same-sign ordinary source with i; B counts pairs of nonmate unused tips and all their remote labels lie in the U missing positions. Among the d nonempty unused neighbors of i write t for the number of mate pairs, B' = binom(d,2)−t. Nonempty means on at least one ordinary line. The new pointwise bounds include

    O ≤ m+U−B,
    O−I ≤ m−2z+U−B−R*,
    z ≤ m+U−B−A + c B' + 12t,       c=3, or 2 if no true 018.

Here R* is the number of single half-filled squares with i missing and both its neighboring corners on unused edges to i. In particular for k=12,j=5 and both unused tips nonempty, we have z≤m+2U−21 (another unit less without 018). At U=1 the three loads m=21/22/23 therefore permit only z≤2/3/4, or ≤1/2/3 without 018. These are necessary local bounds, not an exclusion of the corresponding stars.

## Four physical corners

Each nonedge has two common neighbors; they are nonadjacent, since otherwise an adjacent pair would have two common neighbors. Thus the nonedge determines a unique induced square. Say a line is *full* on a square if it contains its four points. Say it is a *half* if it contains exactly three corners. They form an alternating length-two path in the ordinary core, with a middle corner opposite the missing one and two same-shore endpoints. A line with both ends of a diagonal on the same shore must contain one or both of its other corners: in the ordinary core all same-shore pairs have at least one common internal neighbor. The ordinary [same-shore theorem](../2026-12-28-rank38-ordinary-016-cap142/README.md) says that two lines aligned on a given same-shore pair must both contain both common neighbors. Consequently a half cannot coexist with a full, two halves cannot miss the same corner or opposite corners, and there are at most two halves on a square. In a double half their missing corners are adjacent. These statements concern the full line family, not a selected subfamily. A line taking a diagonal on opposite shores does not count as covering that diagonal.

Write S1,S2 for the numbers of squares with one and two halves. Each ordinary core contains eight weak same-shore pairs on each shore; each yields exactly one partial square. Thus S1+2S2=16D for D ordinary lines. A single half has exactly one uncovered diagonal (middle to missing), and two different such squares cannot determine the same physical nonedge, so S1≤ΣU/2. This is the earlier [private-arrow count](../2026-12-28-rank38-private-arrow-wing/README.md) with the all-palette same-shore theorem. We need the following refinement by corner role.

At i let R, P and X count the **single** half squares having i as their missing corner, middle, or endpoint, respectively. R+P≤U. At most R* of these R+P can use the B labels: there i cannot be a middle, and if it is missing then both neighbors are unused. Therefore

    P+R ≤ U−B+R*,       P≤U−B,       R*≤min(R,B).

Across *all* halves (counting both lines on a double) the three role counts at i are 2z,m,2m: an external height-two line has two possible same-shore tip pairs; a through line has one unique private tip pair with i as the middle, and has two weak same-shore pairs involving i as endpoint. A single contributes according to its role. In a double, each of its four corners is an endpoint in exactly one source, and in the other it is either missing or middle. Subtracting singles yields the exact identity

    X = m−2z+R+P.

## Unused-edge cancellation

An outgoing transfer x→i on an unused edge is precisely a half missing i, with x as one endpoint. The other endpoint is the extra positive remote site of the axis through x, oriented positive there. The pair of labels and the line can be recovered in either description. In a double the only candidate second missing corner is x: the missing corners must be adjacent, and if the other endpoint were missing instead, the second line would contain the unused edge xi. Conversely this second half gives transfer i→x on that same edge. Thus double-half transfers cancel **per physical square and edge**. They need not exist on an edge used by a third line. Each double with i missing in one source can send and receive at most one such transfer at i, since the other hole is unique. A double with i middle in one line supplies none on unused edges at i.

The single outgoing contributions at i are at most X; the single incoming contributions are at least 2R* and at most R+R*, because each such missing corner has zero, one or two unused wings. It follows that

    O−I ≤ X−2R* ≤ m−2z+U−B−R*,
    I−O ≤ R+min(R,B),
    O ≤ X+(2z−R) = m+P ≤ m+U−B,
    I ≤ (2z−R)+R+R* = 2z+R*.

The weighted imbalance over all stars also obeys Σ max(0,O−I)≤2S1≤ΣU. To use the last inequality, note that each singleton contributes at most two outgoing transfers in the whole graph. The signs on the two arrows are opposite in the station balance; we do not count two independent pairs of axes.

Finally count incoming contributions by the z actual lines. If one contains l of the d nonempty unused tips then l≤1+binom(l,2). At most 12 sources can hit a mate pair, by the single-tip bound. For a nonmate pair the number on opposite shores is at most c by the [ordinary opposite triple theorem](../2027-01-01-ordinary-opposite-triples-all-palettes/README.md). Any same-shore pair amongst these d unused tips must be a half missing i, since i is external and the second common neighbor belongs to the line. There is no other half on this square: a second would contain i and one of those unused neighbors. These pairs are in bijection with the R* singles (both endpoints are nonempty automatically). Hence I≤z+c B'+12t+R*. Combine this with A≤O and the preceding upper bound for O−I to obtain the stated bound for z, with R* cancelling. For k=12,j=5 there is one unused nonmate pair, B=1 and A=max(0,23−U). If fewer than two unused tips are nonempty the same bound on z remains valid, since 0≤B'≤1 and t=0.

Run `python3 -IB verify.py` with the standard library. It reconstructs the ordinary weak-pair counts, exhausts every legal half-set on a square and every mask of unused sides consistent with it, and verifies the local single/double contributions and the constants.
