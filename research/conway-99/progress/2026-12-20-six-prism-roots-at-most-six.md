# Number of six-prism roots: h≤6, using free triangle lines at zero-contact sites

Research progress, 2026-12-20. Zhang, Yongxian.

All graphs below are hypothetical SRG(99,14,1,2); no symmetry is assumed. A mark here means a line (triangle) in six full rook grids. By the cubic first-shell decomposition those six grids cover every one of the 36 first-shell sites off the marked line. The [saturated-axis restriction](../grid-bound-64/pairs.md#1-local-inputs) proves that the clean graph of the seven lines through a marked point consists of its six-star at the marked line plus at most one further edge. Thus distinct marked lines cannot intersect, and a marked point belongs to at most one grid not through its own marked line. The [companion high-count argument](2026-12-20-six-prism-roots-ten-bound.md) yields: **if h≥7, every grid containing a marked line contains exactly one**. For reference, if b,c count 2- and 3-mark parallel groups, then 2b(h−2)+3c(h−3)≤9b+9c, whence b=c=0 for h≥7. The [unique saturated axis](2026-12-20-saturated-grid-face-one-axis.md) behind this step also implies that a given unmarked line cannot be parallel to marked lines in two different grids. We show h≥7 is impossible.

## Parallel versus perpendicular lines

Assume h≥7. There are 3h marked points M, and the 6h grids containing a marked axis are distinct. In each of them call the other two parallel lines S and the three perpendicular lines K. The 12h S occurrences are all different by uniqueness of the saturated axis: two parallel marked partners in different grids would violate it. A marked point x adjacent to a vertex on another marked line must lie in a grid through that other marked line (its first shell is fully partitioned into prism components). Since a grid has at most one mark, it is an extra grid at x. The clean star allows only one such grid, hence at most one neighboring marked line. There is at most one contact on that line by the triangle common-neighbor quota. Thus the e edges between different marked lines form a matching on the 3h marked sites, and e≤floor(3h/2).

A K line contains a marked point; every nonmarked line through any marked point is K in exactly one grid through that mark. A K through two marked points is counted twice, once per endpoint of a crossing edge. It cannot have three, by the matching. No S can have two marked points: either of them already sees a marked neighbor on the marked parallel line, and would also see the other point on S, in contradiction to the matching. There are exactly 2e S containing a marked point, by assigning to a crossing-edge endpoint x the parallel S in its unique additional grid. Each S of this kind is also K and has two unmarked points. There are no other S∩K lines. In particular the 231 graph triangles include h marked lines, 12h S and 18h−e distinct K, with only 2e double-counted. Thus 231≥31h−3e, already giving h≤8.

## First two moments

At an unmarked y let t_y be the number of its marked neighbors. These belong to distinct marked lines. Each such neighbor implies a grid through that other marked line and y; it contributes a parallel line S through y and a perpendicular K through y (containing its marked neighbor). Hence the t_y parallel lines at y are distinct, proving 0≤t_y≤7. Write κ_y for the number of duplicate K occurrences at y plus the number of distinct S through y which are also K. Across all unmarked y, the first sum is precisely e (each crossing edge has one unmarked cap) and the second is 4e (two unmarked points on each of the 2e mixed S/K lines). Therefore ∑κ_y=5e. The number not occupied by either S or K at y is
    r_y = 7−2t_y+κ_y ≥0,
so κ_y≥B(t_y)=max(0,2t_y−7).

Count external neighbors of all marked vertices: ∑t=36h−2e. For each pair of different marked lines, their nine site pairs have eighteen common-neighbor slots minus the number of cross edges. A marked common neighbor of sites in different lines necessarily uses one within-line and one crossing edge (the crossing edges are a matching). Each crossing edge gives exactly four such paths. As an unmarked y never sees two sites of one triangle, we get ∑C(t,2)=18 C(h,2)−5e. For t=0,…,7 one has
    4B(t)−t(t−3)=2·E(t), E(t)=1 on {1,2,5,6}, zero otherwise.
It follows that 9h(h−5)≤13e≤39h/2, so h≤7.

## The endpoint h=7

Now e=10 and the 78 unmarked vertices satisfy ∑t=232 and ∑C(t,2)=328. In particular ∑κ=50 and ∑B=48+∑E/2. Put W=∑(κ−B)=2−∑E/2≥0. Thus ∑E≤4. When t=7, the seven S occupy all lines at the vertex. No K there can be double (a double K contains two marked points, while every S contains at most one). Its seven distinct K therefore all belong to S∩K. The total incidences of S∩K at the unmarked sites are 40, proving N_7≤floor(40/7)=5.

Let Z be the unmarked sites with t=0, and N0=|Z|. A site of Z lies on neither S nor K: S lies in a grid and has a neighbor on its marked parallel line, while K contains a marked site. Any marked site and any z in Z are nonadjacent with two (unmarked) common neighbors, so
    42 N0 = ∑_y t_y deg_Z(y) ≤ 2∑_y t_y r_y.
The factor two holds because only the r_y residual lines through y can carry a Z neighbor and each has two other points. Since r_y=max(0,7−2t_y)+(κ_y−B(t_y)), the right side is bounded by 2∑t_y max(0,7−2t_y)+14W. Equivalently 0≤28+∑D(t_y), where D(t)=2t max(0,7−2t)−7E(t)−42[t=0]. The following eight-value inequality has no external solver dependence:
    D(t) ≤ −42+25t−9 C(t,2)+20E(t)+56[t=7].
The left side, in increasing t, is (−42,3,5,6,0,−7,−7,0); the right side is (−42,3,19,6,4,13,−7,0). Substitution gives 0≤28+∑D≤28−42·78+25·232−9·328+20·4+56·5=−40, a contradiction. Hence **at most six triangle lines of the graph are six-prism roots**. It does not rule out h=0 or a general 99-graph.
