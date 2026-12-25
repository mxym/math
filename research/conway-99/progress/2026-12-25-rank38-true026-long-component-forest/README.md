# Pruning only native radii 14 and 21: the long graph on genuine 026 lines

Zhang, Yongxian

**Scope.** Work in rank 38, in the neutral integral −4 eigenspace, with no raw 024. Use the projective bins and normalization of [the norm-26 pool](../2026-12-24-rank38-projective26-pool.md): in each of the 8,428 norm-5 residue directions choose one vector v of the two signs, and represent all genuine signed-unit 026 lines in that bin by their unique lift x of residue v. Each has square 26. T counts these real lines, not residue bins. The dimension-six residue space is over F7. The neutral lattice is even, its nonzero minimum is at least 14, and its zero-residue sublattice has nonzero minimum at least 28. Thus the even square of an integral sum of residue jv is 5j² modulo 7. The respective lower bounds for j=±1,±2,±3 are 26,20,38 (use absence of raw 024 for the last); for j=0, square zero or at least 28. As in [the prior prices](https://github.com/mxym/math/commit/6f3843840ed58a6af2fee34e4a83426ac969fbdd), a raw neutral 020 has no doubled coordinate by the single station shift to charge one. r(x,y)=||x−y||²/2=26−x·y for distinct members of one bin lies in {14,21,28,35,42}: use the nonzero native difference and the ordinary sum of square 104−2r with residue 2v.

**Before pruning.** An r42 wedge x−y, x−z forces r(y,z)=14: the square of x+y+z, of residue 3v, is 234−2(r(x,y)+r(x,z)+r(y,z))≥38. Similarly a 42/35 wedge forces r≤21 and a 35/35 wedge forces r≤28. In the full r42 graph two common neighbors of the same pair are impossible: both diagonals of a four-cycle would have r14, and its four-point sum would have square 24 and nonzero residue 4v. Hence ∑ₓ binom(d42(x),2)≤E14 in the unpruned unit pool.

**Prune any cover of the r14 and r21 pairs.** Delete k true lines; n=T−k remain. Do **not** prune r28. Define H to be the graph of surviving in-bin r35 and r42 pairs ONLY. Let E28,E35,E42 count all surviving in-bin pairs at the specified radius, h=E35+E42. With e35(S),e42(S) on an m-set, the square of its sum is
```
q(S) = 2m(14−m)−14W(S),   W=e35+2e42.
```
For m=3,4,5,6,8 this forces respectively W≤2,3,5,5,5; at m=7 one has W≤5 or W=7, the latter with zero sum. In particular no bin has more than 14 surviving lines.

**All long components.** An r42 edge is isolated in H, by the wedge bounds. Two disjoint r42 edges in one bin would have all four cross edges r28, W=4 on four points: impossible. Every r35 component is a tree of size at most six (including isolated vertices), an isolated C5, or a C7 equal to the entire bin. Indeed any three- or four-cycle violates the three/four-subset cap, and any six-cycle violates the six-cap. A C5 with an adjacent vertex violates the six-cap. A connected set of seven r35 vertices needs at least six edges, hence exactly seven by the seven-cap; it is unicyclic and the only remaining cycle is C7. Its sum is zero, so no outside member can have inner product ≤−2 with all seven. Any connected eight r35 vertices already violate the eight-cap. No bin contains two six-trees (m=12,W≥10 gives q<0) or two C5 (m=10,W≥10 gives q<0). These assertions concern **connected components of H**, not the complete bin; r28 links between components remain.

**Receipts and inverses.**
1. For any surviving pair the **unoriented ordinary sum axis x+y is globally injective on pairs**. The residue 2v up to sign recovers its input bin; fix its normalization there. Two different decompositions x+y=z+w have four distinct operands and, since their norms agree, (x−z)·(x−w)=0. Thus r(x,z)+r(x,w)=r(x,y), impossible since the two cross radii are ≥28 and the right side ≤42. At r28,35,42 the ordinary sums have respective norms 48,34,20 and entries of absolute value ≤2. Write U34 for the number of actually eligible ordinary unoriented 034 axes (one may take the larger stock of all ordinary 034 axes, but not a native 070 budget). E35≤U34; each C7 actually uses seven distinct 034 sums.
2. The sum of the five vertices of any residual C5 has square 20, is a real signed-unit 020, has residue 5v and has inner product 4 with each cycle vertex and −10 with any other surviving member of its bin. This identifies the C5 from its projective 020 axis and the residual pool. An r42 edge pays a real 020 sum of residue 2v, with inner products 10 at its endpoints and −4 at all other surviving bin members. A projective 020 cannot be used across different bins. The *only overlap* between these two receipts is the paired case: if a C5 and an r42 edge lie in the same bin, the seven have W=7, total sum zero, and form the entire bin. They pay opposite orientations of the same actual 020. Let c5,c7 count the cycles and p count these paired bins. Then
```
E42+c5−p ≤ U20,          7c7 ≤ E35 ≤ U34,
```
where U20 counts actual unoriented 020 axes (or only those paying either kind). In particular never charge two distinct 020 axes in a paired bin.
3. If a six-tree with vertices x_j occurs, let s=−∑x_j. Then q(s)=26 and s has residue −6v=v. For the degree d_j in the tree, r(s,x_j)=42−7d_j. It is not any of its six vertices since d_j≤5. A degree five is impossible (r=7). If all raw neutral 026 axes are unit (in particular if G121=0), then s is a genuine 026. If it survived, any vertex of degree≥3 would give a forbidden radius ≤21. Otherwise the tree is P6 and s joins both ends by r35, against the hypothesis that the six-tree was a whole H component. Thus s is a **deleted line**. At most one six-tree lies in a bin and their inverses in different bins differ. Consequently c6≤k. Without absence of G121, the same argument yields c6≤k+g/2, g=G121: all remaining s are genuine nonunit 026 and belong to the disjoint eight-axis blocks, each block contained in just one bin, with exactly g/2 blocks by the prior reference.

**Resources forced globally.** Summing over the disjoint long components gives the exact useful inequality
```
5h ≤ 4n−3E42+c6+5c5+7c7.
```
For trees of order t≤5 use 5(t−1)≤4t; a six-tree pays just one extra; isolated r42 edges save three. Thus when G121=0,
```
h ≤ min(U34+U20, floor((4n+k+5U20+U34−8E42+5p)/5)).
E28 ≥ beta(n,8428)−h,
```
where beta(n,b)=b·binom(floor(n/b),2)+(n mod b)·floor(n/b) is the minimum pair count in b bins. With G121 present add g/2 to the second numerator. This counts surviving r28 through genuine distinct norm-48 sum axes, not through an unrestricted high native shell.

On the four-absence face G016=G024=G121=G337=0, [the previous exact character certificate](https://github.com/mxym/math/commit/2c975824da638a135d7771a00c023a5ddd717edb) gives T≥11,363, hence at least 2,935 original same-direction pairs. E.g. *if* a cover k≤800, U34≤1,000 and U20≤200 held, then at least 935 surviving r28 pairs would be required. These three example budgets have **not** been proved for a candidate. The separately certified 32,100 slot excess is a different physical count; no identification or addition between the two is claimed. In particular this result is not an exclusion of the face or the rank.

**Replay:** `python3 -I verify.py` (standard library). Checks the exact subset constraints, all unicyclic seven-vertex and tree shapes by topological tree augmentation, six-tree inverse degree costs, the C5/42 double-charge exception, and the numerical receipt example. The graph-theoretic proof above covers arbitrary bin sizes and deleted covers.

