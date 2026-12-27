# A unit 448 bank for the repeated positive cap in exceptional 125 sources

Zhang, Yongxian

**Physical scope.** All ranks. T₁,T₂ denote the one- and two-cap exceptions with two clean keys, and T₃ the three-cap exception with three clean keys, in the [net 125 cap accounting](https://github.com/mxym/math/commit/34690b6a1da0416b0245a3548df86cc8574b5406). These fields have an independent positive shore and three isolated negative edges. This result concerns precisely the subfamily where one positive vertex p caps *two* different such edges. It is not an upper bound on every exceptional field or on every 448. Use dᵥ=(3I−A)eᵥ and AX=−4X−2c1 for charge c.

At the level of the preceding necessary labeled 25-site boards the repeated-cap types are exactly T₁:11,14; T₂:16; T₃:9 (zero-based labels of the respective published enumerations). Let R be the four endpoints of those edges, and put

    W = Y + D_R + d_p + 1,            V = W − d_x,             T = −V.

Here x is the sole positive of Y outside p with no neighbor in R. **T is a genuine 448**: charge +4, two nonadjacent positive sites x,v, 46 negative sites. The two positive sites have no common zero neighbor. The two zero neighbors of x are nonadjacent. For both T₁ boards the two zero neighbors of v are nonadjacent as well. A fixed resulting T comes from at most **eight** sources. If v has adjacent zero neighbors, at most four, and the triangle at v recovers a second genuine 125 at squared distance exactly 36 from Y. None of this asserts each necessary board is realizable.

## Direct reconstruction

The crossed pairs of endpoints of the two negative edges (one endpoint from each) have p and one other common neighbor each. The other four vertices are distinct, not adjacent to p, and each sees exactly two vertices of R: no vertex apart from p can see three R since μ=2 and the link of p is a matching. Three of these four vertices are Y-positive, and the fourth, y, is Y-zero (negative outside R cannot see R). The seven positive heights against R are 4,2,2,2,1,1,0. The two negative neighbors of p outside R are a clean negative u adjacent to x and a negative v not adjacent to x; the board table verifies these statements. The only positive neighbors of u in Y are p and x.

Expand station products using dᵥ·Y=7Y(v)+2. The field W has charge −3, norm 41, takes value 1 at p and R, and equals Y on the other ten neighbors of p. Away from p, R, and N(p) it equals 1+Y(z)−|N(z)∩R|. Thus it has one +2 at x and three −1 at u,v,y. Write V=W−d_x; it has charge −4, norm 48 and sum 44. Its entries at x,v are both −1; these two sites already spend the full excess of 4 in ΣV(V−1), hence all others are 0 or 1. This also proves y~x and that x's two zero neighbors in V are u,y. Both u,v belong to N(p); y's common neighbors with p are already its two R sites, so y is adjacent to neither u nor v. Also u is a clean negative in Y and is not adjacent to the negative v. This gives the promised disjoint zero neighborhoods and the nonadjacent zeros at x.

In the two T₁ types v is a dirty negative. Its matched negative v′ is blind to x and p, so V(v′)=0. The unique common neighbor of v and v′ is an original positive with R-height one, hence V=1 there. The link of v is a matching: its zero v′ has positive mate, so its two zeros cannot be adjacent. In the other two types v is a clean Y-negative, and both of its original positive neighbors have V=1 (p and one positive of R-height one).

Given T, choose x from the two positive sites, with v the other. W=−T+d_x is then fixed. The true p is a common neighbor of v and one of the two zero neighbors of x: at most four choices. Its positive neighbors in W are exactly R, reconstructing Y=W−D_R−d_p−1. If exactly one positive has paired zero neighbors it must be v, making the orientation unique. These bounds for individual inverses are not total bounds on the stock of eligible 448s. W is nonunit, so it is never one of the signed-unit 341s used in the earlier exceptional triangle charge; this alone does not allow addition to old 448 banks.

## The paired alternative

If the two zeros m,n at v are adjacent, they and v form a triangle. As just shown this can arise only in T₂:16 or T₃:9, and all original positive neighbors of the clean negative v have nonzero V values: hence Y(m)=Y(n)=0. Set

    Z = −V − d_v − d_m − d_n.

This charge-one field has squared norm 25. Its values at v,m,n are 0,−1,−1, respectively. Every external vertex sees at most one vertex of a triangle; the only external negative of V is x, which misses v,m,n. Therefore Z is signed-unit, with an isolated negative edge mn capped by zero at v. Moreover Y·V=−6 and Y·(d_v+d_m+d_n)=−1, yielding Y·Z=7 and ||Y−Z||²=36. If this other field belongs to the exceptional families as well, its board must be T₁:5 or T₂:18: these alone admit a negative matching edge with a nonpositive cap. The preceding net-charge work (and usual isolated-zero-cap 448 inverse) distinguishes this actual auxiliary source from a new disjoint stock: do not count it twice.

Run `python3 verify.py` for the board facts and norm calculations. The scalar argument is exact and needs no linear solver.