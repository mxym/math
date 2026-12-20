# A norm-18 equality profile, and its adjacent exceptional pair, in the general Fano residual lattice

Research progress, 2026-12-20. Zhang, Yongxian.

Condition throughout: a hypothetical SRG(99,14,1,2) with a norm-14 Fano field as in [the general residual-lattice setup](https://github.com/mxym/math/commit/ccfe81aca14874a135899378575e2d4942639006). Denote its old positive and negative shores P,N of size seven, its independent set Z of size 15, and the remaining set Y of size 70. Every point of Y sees one P, one N, three Z and nine Y; every old signed point sees four on its opposite old signed shore and ten in Y. Every z has all its 14 neighbors in Y. No automorphism or modular rank assumption. Hypothesis: a second integral −4 eigenfield g of squared norm 18 supported entirely in Y. This result is necessary, not an existence claim.

## Unique profile

The positive and negative masses of g have a common integer value m≤9, since g is orthogonal to the constants and squared integer entries dominate their absolute values. If an entry has absolute value ≥2 its required opposite mass is at least 8. With m=9 all entries are units, while with m=8 there is exactly one double and all remaining nonzero entries are units (the square-minus-absolute slack is 2). Changing signs and putting the double in the positive shore, that vertex must see all eight negative units and no positive. Each other positive unit requires at least four negative neighbors and therefore shares at least four neighbors with the double, impossible. If there is no double then m=9. Write P',N' for the nine positive and nine negative vertices.

Let e count edges inside P'; it is also the number inside N' by taking the cross-edge count two ways using the eigen-equation. A pair of distinct P' vertices has two common neighbors if nonadjacent, one if adjacent; hence the total capacity is 72−e. Each negative vertex of internal degree t has 4+t positive neighbors, and sum(t)=2e, so the negative support consumes at least 9·6+4·2e=54+8e of this capacity. The 27 incidences with Z consume ≥27−15=12; the nine contacts with each of P,N consume ≥9−7=2. Thus e=0 and P',N' are independent with a 4-regular bipartite graph across.

Let d vanish on P'∪N', and be the number of P' neighbors elsewhere; the number of N' neighbors is equal there. From A1_P'=4·1_N'+d, A1_N'=4·1_P'+d and A²=12I−A+2J,
     Ad = 18·1−4·1_(P'∪N')−5d.
Put E=Y minus P'∪N' (52 vertices), and on a part use subscript j for the d=j points. The sum of C(d,2) over the exterior is 72−9·6=18. Contacts from P' to P,N,Z,E total 9,9,27,45 (the last is 9·(9−4)). Subtracting the lower bounds d−1 on each of P,N,Z gives
     sum_(x in P∪N∪Z) ((d_x−1)(d_x−2)/2) + sum_(x in E) C(d_x,2) = 2.
Thus old d≤3, exterior E has no d≥3, h=|E₂|≤2 and |E₀|=7+h. For each z, subtracting its 14−2d_z exterior-neighbor count from (Ad)_z yields
     |N(z)∩E₂|−|N(z)∩E₀|=4−3d_z.
Since h≤2 no z has d=0. Writing c=|Z₃|, we get |Z₁|=3+c, |Z₂|=12−2c. Each Z₁ sees an E₂. Each E₂ has three Z neighbors. Thus 3h≥3+c and c+h≤2. It follows c=0 and h=1 or 2. If h=1, exactly one old signed vertex must have d=0 or 3. Its opposite old shore has five d=1 and two d=2 vertices. In the d=3 case its four old neighbors already contribute ≥4 to Ad=3; in the d=0 case its four opposite neighbors give ≤6 and its ten Y neighbors ≤11 (at most one E₂), yet Ad=18. Both impossible. Therefore precisely:
  P,N (each): five d=1, two d=2;
  Z: three d=1, twelve d=2;
  E: nine d=0, forty-one d=1, two d=2.
In particular the only two spare pairs beyond the three old-part lower bounds are consumed exactly once at each of these two exceptional E₂ sites.

## If the two E₂ sites are adjacent

Let u,v denote these two; put b=[u~v]. For x equal to u or v, put s_x=|N(x)∩Z₁| and p_x=|N(x)∩(P₂∪N₂)|. Its neighbors comprise four signed support sites, five old sites (two signed labels and three Z) and five E sites. Their old d sum is 8−s_x+p_x. By (Ad)_x=8, the numbers of its E₀ and E₁ neighbors are respectively
       5−s_x+p_x+b,    s_x−p_x−2b.
For b=1 both exceptional sites see at least two of the three low (d=1) Z sites. Adjacent vertices share exactly one neighbor. Consequently their low triples have size exactly two each, intersect in exactly one Z site z*, and their third Z sites h_u,h_v are distinct and both high (d=2). Both have p_x=0; each sees four E₀, no E₁, and the other E₂. Their E₀ neighborhoods are disjoint. The displayed z-equation shows z* sees exactly one E₀ and the two other low Z see no E₀. The unique E₀ neighbor w* of z* cannot touch u (or v), as z* and u already have v as common neighbor. Hence w* is the unique E₀ missed by both exceptional sites. It sees precisely one low Z. For any w in E₀, with s_w,p_w defined likewise, the 18 row equation gives
    |N(w)∩E₀| = p_w + |N(w)∩E₂| −1−s_w.
Thus w* sees both high signed labels and no E₀.

For a triangle {u,v,z*}, the three sets L_i=N(i) minus the triangle have size twelve, are disjoint, and each x∈L_i has one neighbor in each L_j (including L_i). For j=i this is λ=1 for edge ix; for j≠i apply μ=2 to nonedge jx, whose one common neighbor is i and whose required second lies in L_j. The other triangle site cannot see x because this would give i and that site a second common neighbor.

Now w*∈L_z* must see one point each in L_u,L_v. In L_u the possibilities are four E₀, two P', two N', the two low signed labels of u, the low z_u distinct from z*, and h_u. The first group cannot see w* by the previous row equation, the two signed support groups cannot see any E₀, low signed labels cannot see w* since both its labels are high, and z_u cannot see a second low incidence on w*. Thus its unique L_u neighbor is h_u; similarly h_v for L_v. The triple of w* is exactly {z*,h_u,h_v}. Each of z_u and z_v can link into either of L_u,L_v only at a signed-support site (Z sees only Y; both low sites have no E₀, and the exceptional sites are not in these sets). It sees precisely one P' and one N', one in each of L_u,L_v. For h_u (respectively h_v), the z-equation gives three E₀ neighbors in total since exactly one E₂ sees it. One is w*. The other two are among the eight E₀ of L_u,L_v; because a point in any triangle class has at most one neighbor in each other class and its own class, these two are one in each L_u,L_v.

This does not exclude adjacency or nonadjacency. It is a short, rank-independent constraint on a residual norm-18 field, not on arbitrary global norm-18 vectors.
