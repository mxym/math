# A 335 negative component cannot be an unanchored pentagon or hexagon

Zhang, Yongxian

Let h be a charge-three, norm-35 integral graph field of an srg(99,14,1,2), with unique positive point p and 34 negative points N. These are always signed-unit: the only nonunit option has one negative double, shifting there gives charge four of cost 42<44. Write A for adjacency, f·1=−11a and Af=−4f−2a·1 at charge a. Put D_i=3e_i−Ae_i. Its charge is one, its cost 23; D_i·h=7h_i+6 and D_i·D_j=2−7A_ij off the diagonal. A constant 1 has charge −9. Every negative site has negative degree 2+[i~p]. There are 10 negative neighbors of p. Write Z for the four zero neighbors of p, and e for the number of edges induced on Z; the link of p is a matching, so e≤2.

A negative component not meeting the neighborhood of p is a cycle L. Each site i∈L has exactly two common neighbors with p. Neither can be negative since the two negative neighbors of i already lie on L; hence both belong to Z. Its pair of neighbors in Z is nonadjacent (if adjacent, its two common neighbors p and i contradict λ=1). No two ring sites, even in different unanchored components, can have the same pair, since the members of the pair already share p and any two sites have at most two common neighbors. Thus their total number is at most 6−e. We exclude cycle lengths 5 and 6 below without using any rank, phase, presence/absence of other markings, or computer search.

For any integer x of charge a and any set B of observed sites,
  ||x||² ≥ Σ_B x_i² + |−11a−Σ_B x_i|.
Indeed outside B every integer square dominates absolute value. In each of the following three exhaustive cases take B={p}∪Z∪L.

1. Length 5 and e=0. Five of the six available pairs occur on L, so degrees into L at the four Z sites are 3,3,2,2. Let x=h+D_Z+D_L+1. It has charge 3 and squared norm 49. Its known coordinates are −2 at p; 1,1,2,2 on Z; five copies of −1 on L. The lower bound is 19+32=51, impossible.
2. Length 5 and e=1. All five available pairs occur. Choose v∈L labeled by the two sites of Z outside the unique Z edge. Let x=h+D_Z+D_L+D_v+1. It has charge 4 and squared norm 56. Values: −2 at p; 1,1,0,0 on Z; 2 at v, −2 on its two ring-neighbors, −1 on the two other ring sites. The lower bound is 20+40=60.
3. Length 6. Necessarily e=0 and all six pairs occur. Choose any v∈L and x=h+D_Z+D_L+D_v+2·1. Its charge is −4, its cost 56. Coordinates: −1 at p; 1,1,2,2 on Z; 3 at v, −1 on the two ring neighbors, zero on the other three ring sites. The lower bound is 22+38=60.

For the norm algebra in each case write l=|L| and F=h+D_Z+D_L. Then
  ||D_Z||²=116−14e, ||D_L||²=2l²+7l,
  D_Z·D_L=8l−14l=−6l, h·D_Z=24, h·D_L=−l.
Thus ||F||²=199−14e+2l²−7l, of charge 7+l. For v∈L, F·D_v=−1+(8−14)+(23+2(l−1)−14)=2l, so adding D_v increases the cost by 23+4l. Finally ||w+r·1||²=||w||²−22r a+99r². The three cases give the claimed exact values. The attached Python check uses only integer arithmetic and enumerates all labeled internal orders (without any local SRG filtering) after the pair-injection theorem.

**What remains generally.** An unanchored triangle is impossible: D_L has cost39, −1−h−D_L has charge3 and cost35, but is −2 at p. Therefore the only possible unanchored component is a unique square; this note does not exclude that square at arbitrary rank. In that square case all four zero neighbors are precisely the edge hats. Indeed the 8 contacts from the square to Z have multiplicity at most two at every Z site (opposite corners already have two common ring neighbors); hence each z∈Z hits two adjacent corners. The hats are distinct by λ=1. In particular the two sites of Z in each adjacent Z edge are hats of opposite square edges. The nine vertices p∪Z∪L then span 16+e edges; their station sum plus 1 is neutral of cost 28−14e. Thus e=1 forces a native 014, and e=2 gives an induced 3×3 rook grid; neither statement rules out an arbitrary square. In the M51 Y4 branch the opposite-phase angle excludes the square by [the 232/335 switch](../2026-12-22-230-232-335-polygon-switches.md), so *every negative component of each of the four 335s must meet the neighborhood of its positive point*. This is necessary, not a Y4/global graph exclusion.

Replay the optional coordinate arithmetic with `python3 check.py` (standard library); all three moment calculations also follow directly from the displayed identities.
