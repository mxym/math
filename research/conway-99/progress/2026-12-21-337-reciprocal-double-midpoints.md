# Reciprocal nonadjacent double-site midpoints in the rooted 337 angle graph

Zhang, Yongxian

Work on the last no121 six-type face, with global absences of 018, 024, 026, 121, 228 and 230. The theorem is about physical fields across all seeds, not one maximal extension. Let b_i,b_j be true337s on a common closed-star seed (p,O). Their second positive roots u,v are distinct, nonadjacent, and are mutually negative in the opposite fields. We restrict to q=b_i·b_j in {19,20,22,23}, precisely the surviving high-angle nonadjacent reciprocal-double cases after the [short neutral compensation](2026-12-21-337-high-angle-double-prices.md). In particular no claim is made about pairs without both reciprocal doubles or with adjacent u,v.

Let d_x=3e_x−1_{N(x)} denote a station. Put
```
     g_i=b_i−d_u,    g_j=b_j−d_v,    F=g_i−g_j=1_S−1_R.
```
The two g's have charge two and squared norm34, each with its unique negative double at its own second root and five positive singles (p and the four original zero neighbors of the second root). The no026 assumption ensures every neighbor of either original positive root that also sees the other positive root is negative. The compensated F has squared norm 60−2q=2k, k=30−q. It is unit and has independent shores: this is unconditional for the 014 and 016; for 020 and 022 use respectively the absence of 228 and 230. Explicitly, on a positive same-sign edge xy, (d_x+d_y)−F has charge two and squared norm F²+8: d_x·d_y=−5 for an edge and F·d_x=F·d_y=7. The charge-two norms 28 and 30 are unit, since a positive double shifts to charge-one norm at most17, and a negative double shifts to charge-three norm at most33 while creating a positive in the endpoint norm33 shell (which is necessarily nonpositive). Reverse signs for a negative same-sign edge. Here u∈R and v∈S.

Let s count the positives of g_i on S and t the ordinary negatives on R. The only negative of g_i on S is v, while on R it has the double u and its t ordinary negatives. Since g_i·F=k, this gives s+t=k−1 and shore sums s−1,s−k−1. On R the positives of g_j also number s. Set
```
          h=A1_R−3·1_S−1,      w=g_i−h.
```
Independence gives h=0 on S, h=−1 on R and h=height_F−1 outside. Its charge is 9−k and its squared norm is 2k²−25k+99; using the shore sums and Ag_i=−4g_i−4·1 gives g_i·h=29−7s. So w has charge k−7 and squared norm 2k²−25k+75+14s.

## The two parent cases determine s exactly

Write L_u=N(p)∩N(u), L_v=N(p)∩N(v). Each is a two-set of negative seats in both original fields. They cannot coincide since distinct far labels have distinct parent pairs in the closed-star identification, equivalently since a pair of seats has at most two common neighbors including p. For α∈L_u\L_v the station terms give F(α)=+1 and g_i(α)=0, and α is one of the four F-neighbors of u in S. Every positive of g_i in S is among these four F-neighbors of u. Thus s≤4−|L_u\L_v|. The g's agree outside F and have 5−s shared positive sites there. Except p, all those sites must see both u and v, because they are original zero neighbors of the respective second roots. A shared parent γ∈L_u∩L_v has g_i=g_j=0 and cannot be such a positive. Since u,v have two common neighbors,
```
            4−s ≤ 2−|L_u∩L_v|.
```
The two inequalities force s=2 when the parent pairs are disjoint and s=3 when they intersect in one seat.

All positive entries of w are unit. On the original F shores the distinguished −2 at u is lifted to −1, and the other entries are unit. Outside the support, every g_i-positive point has F-height at least one: for p its height is |L_u\L_v|, and each other such point sees u and v, which have opposite signs in F. Thus subtracting h cannot make a positive double there. The output table gives (charge, squared norm), not necessarily a unit marking:
```
 q      k     disjoint parents     one shared parent
19     11          (4,70)               (4,84)
20     10          (3,53)               (3,67)
22      8          (1,31)               (1,45)
23      7          (0,26)               (0,40)
```
For q=22 with disjoint parents, any negative double shifts to charge two norm30 (true230, absent), and any larger negative magnitude shifts below the charge-two floor. Thus that output is true131. In q=23 the disjoint case is already impossible since p would have Fano height two; the other output is the true unit040 previously obtained.

## Crossing the seed index

Interchanging the input fields changes F to −F and h to h′ with h−h′=F, by AF=−4F. Therefore w is unchanged. On each F shore, w has just one negative vertex: on R it is u, and on S it is v. From (w, unoriented F), recover u,v, then use g_i=w+h and g_j=w+h′, and add back d_u,d_v. Their unique common positive is p, and their seed is then read from either field. This is a graph-wide injection of the specified reciprocal nonadjacent pairs, even if the same output w could occur with different F.

When the parent pairs are disjoint, the anchor (F,p) alone determines u and v before w is known: the two S-neighbors of p have other common neighbor u, and the two R-neighbors have other common neighbor v. For q=22/F=016 the norm16 height spectrum has eight height-two sites, so at most eight disjoint-parent anchors per unoriented F (each such root determines the two distinguished sites). In fact F and u alone determine the candidate p, since on the surviving simple 8-cycle deficiency deck exactly one of the six pairs of F opposite-sign neighbors of u has its second common neighbor outside F ([rooted-triple refinement](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/n16-zero-star-forest.md#a-refinement-of-rooted-triple-packing)). For the one-shared-parent case, given F and p there are at most four choices of u as a signed neighbor of the unique positive F parent α, and four choices of v through the negative F parent β. None of these anchor counts is asserted to bound the number of w-fields per anchor.

## Single-source exclusion for the q=22 disjoint-parent branch

The positive graph of any true131 w is a matching on this face. Indeed, if a positive triple T spans e≥2 edges, D_T−w has charge two and squared norm 58−14e: the squared norm of D_T is 81−14e and w·D_T=27. For e=2 this is the absent true230 (unit by the short-shell argument above); e=3 is below the charge-two floor.

In the q=22 disjoint-parent source, its two second roots u,v **cannot belong to the same cube** in the unique norm16 matched partition. If they did, their opposite signs and nonadjacency make them antipodes. Write a,b for the two intra-cube parent sites of u,v. The explicit eight-pair signed-core check in the [companion collision proof](2026-12-21-131-angle-midpoint-shadow-collisions.md) shows a∼b. In this cube, the four positive w sites are the two remaining neighbors of u and the two remaining neighbors of v. In the bipartite cube (a K(4,4) minus the antipodal matching), deleting the antipodal pair u,v and the adjacent pair a,b leaves only one of the four missing antipodal links among those opposite remaining shores of size two. Thus the four positives induce a three-edge path, contradicting the matching condition on the positive graph of w. This excludes the same-cube branch at one midpoint, with no hypothesis of a third cube or any repeated source. Each constituent cube in the remaining branch therefore contains exactly one of the two negatives of w and exactly two positives, of opposite shadow sign to that negative.
