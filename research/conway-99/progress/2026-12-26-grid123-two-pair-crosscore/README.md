# At 123 grids the two-pair, one-single full inventory forces a third physical grid

**Scope reconciliation (2026-12-26):** The pre-existing rank-independent [63-grid theorem](https://github.com/mxym/math/blob/main/research/theory-2026-12-13/conway-99/grid-bound-63/README.md) is stronger numerically. This note is retained for its alternative argument and any distinct structural statements, not as a new numerical grid bound. See [reconciliation](../2026-12-26-reconciliation-grid-bounds.md).

Zhang, Yongxian

In any SRG(99,14,1,2) with G=123 true nine-point rook grids, suppose the full triangles consist of two matching pairs plus one isolated full triangle T. Let P_i be the six-site prism formed by pair i, Q_i its full grid and C_i its ordinary third parallel triangle. Then C_1,C_2 intersect **at the same point p of T**, they are perpendicular lines of an actual grid Q_0, and the whole graph has the pointwise count
```
q(x)=11+2(1_Q1(x)+1_Q2(x)-1_Q0(x)).
```
In particular, the two component grids cannot be disjoint. If they are distinct and share only one point, the formula still holds with Q_0 an additional physical grid. This is a reduction of the entire (one isolated, two pairs, zero triples) endpoint, not an exclusion of it.

Write L=A-3I and f for the full-line multiplicity. By the [integral excess theorem](https://github.com/mxym/math/commit/79510ea3bed8a2ed47446c205d0e804de5d5cce4), s=11+2f-q is nonnegative integral, sums to 12 at G=123 and n=5, and Ls=-2*1+2Lf. Grid equitability gives L1_Q=1 for any true grid. Define k_i=L1_Pi. It equals 0 on the 3-regular prism, 2 on its third row C_i, and off Q_i equals 0 or 1 according as its unique Q_i-anchor is in C_i or P_i. In particular k_i>=0. Its zero set is exactly E_i, the set of external neighbours of C_i: E_i comprises the six prism sites and the exterior sites anchored to C_i. We use L1_T=-1 on T, +1 on the external neighbours of T, and 0 elsewhere.

## A cost with no slack

Any full line B outside the i-th matching component satisfies <1_B,k_i>=2. In detail, for each of its two full lines F, the pairing <1_B,L1_F> is 1: for a disjoint nonmatched full pair there is exactly one cross edge; for an intersection there are four incidences and one shared point. These are the [physical full-line matching rules](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c). Each full line in P_i gives 0 since k_i vanishes throughout P_i. Thus <f,k_i>=6 and <s,k_i>=<Ls,1_Pi>=-12+12=0. The support of s must avoid both positive k_i sets.

Independently, <s,L1_T>=-6+2<f,L1_T>=-6+2(-3+4)=-4. Hence s(T) is at least 4 and exceeds the external-neighbour weight of T by exactly four. At a site t of T with k_1(t)+k_2(t)>0, s(t)=0 and it sees positive weight elsewhere in T. At this site Ls(t)=-4+2(k_1(t)+k_2(t)) is therefore strictly positive. Thus every positive k-sum on the triangle is at least 3. But the three sites of T have total k_1+k_2 equal to 4, with sum 2 in each coordinate. Exactly one p has (k_1,k_2)=(2,2), and the other two have (0,0). So p is on both C_i. Those two rows are different, since a triangle can be matched to full lines from only one full matching component (the same matching rules). Consequently C_1 and C_2 meet just at p.

Now Ls(p)=4 and s(p)=0. Since s(T)>=4 this forces s(T)=4 and leaves zero s-weight on every external neighbour of T, by the preceding identity. At the two points of T other than p we have Ls=-4, hence the two values satisfy s(other)-3s(this)=-4 in both orders. Both are 2.

## The eight leftover units force four genuine corners

Put r=s-2*1_(T minus p). This nonnegative integral field sums to 8, is far from T, and its support lies in E_1 intersect E_2. Its equation is Lr=-2*1+2(k_1+k_2+L1_{p}). At any support site Lr=-2, since it is far from T. At a site of maximum M we then have 3M=(Ar)+2<=8-M+2. Thus M<=2.

There are exactly fourteen sites in E_1 intersect E_2: 1_Ei=(A-2I)1_Ci and (A-2I)^2=16I-5A+2J, giving 16-5*4+18=14 for intersecting triangles. Ten of them are the neighbours of p outside its four other axis sites. These ten cannot support r. There remain at most four sites, so all four do occur, all with r=2. Each has exactly two neighbours among those four by its equation, giving a four-cycle W.

There is precisely one W-site at each ordered choice of a in C_1 minus p and b in C_2 minus p. These nonadjacent sites have p and one other common neighbour; the latter cannot see p by the local disjoint edge matching at p. They are distinct for different pairs, since no exterior site can see two points of one triangle. The nine-site set H=C_1 union C_2 union W is now 4-regular: p has four axis neighbours, each other axis site has two on its own line and two W-sites, and each W-site has two axis neighbours and two in W. Every exterior site sees H exactly once. Indeed the 90 exterior H-neighbour counts have sum 9*(14-4)=90 and sum of squares 12*9-9*4+2*9^2-9*4^2=90 by A^2+A=12I+2J. Thus H is internally strongly regular (9,4,1,2) and is the rook grid (equivalently use the [elementary six-triangle characterization](https://github.com/mxym/math/commit/d53416baadcb2f57d54fc5f72dc2087e7cf4c8a6)). Set H=Q_0.

Finally s=2*1_(T minus p)+2*1_W and f=1_P1+1_P2+1_T with multiplicities. Substitution in q=11+2f-s gives the formula, since 1_Q0=1_C1+1_C2-1_{p}+1_W. No external point or full-line intersections were assumed disjoint in this derivation.

Run python3 -I -B verify.py to reconstruct the small internal certificates. No numerical solver or global rank assumption is used.