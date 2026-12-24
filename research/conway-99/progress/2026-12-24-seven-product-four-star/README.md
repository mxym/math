# A genuine angle-ten star has no eight mutually product-four neighbors

Zhang, Yongxian

Let x be a true signed neutral cost-18 field of any SRG(99,14,1,2). Orient every incident angle-ten line y so x.y=10. **At most seven of these actual neighbors can have mutual product four throughout.** This uses no modular rank, missing shell, or primitive-class condition. In particular the following rank-38 bound uses the same real graph rather than an abstract Gram relaxation.

**Eight would complete nine.** If y_1,...,y_8 existed, set y_9=5x-sum_{i<=8}y_i. Its cost is 450+(8*18+56*4)-10*8*10=18, it has product 10 with x and product 4 with each y_i. It is a genuine integral neutral field, so it is signed-unit by the [short shell theorem](../../short-support-packing/README.md). The three possible self or antipodal products rule out identification with any earlier line. Thus it suffices to exclude nine with sum 5x.

**A genuine reflected station.** Set q_i=x-y_i. These true cost-16 fields have Gram matrix 14I+2J and sum 4x. In the physical real space reverse the span of the q_i and fix its orthogonal complement: the orthogonal reflection is
```
O(g)=g+((x.g)x-sum_i(q_i.g)q_i)/7 .
```
This follows by inverting the displayed Gram. For the literal station d_p=3e_p-Ae_p one has q_i.d_p=7q_i(p), x.d_p=7x(p), giving
```
O(d_p)=d_p+x(p)x-sum_i q_i(p)q_i .
```
Thus even without any modular information every reflected station is a physical integer field of charge one (the correction is neutral) and cost 23. It cannot have an entry <=-2 at p': adding d_p' would give a charge-two field of cost 50+14 O(d_p)(p')<=22 and a positive entry when equality holds. A charge-two field sums to -22, so cost 22 requires exclusively 0,-1 values; lower costs are impossible. Here the cost formula uses d_p'.b=7b(p')+2 for charge one (Ab=-4b-2*1). For a sign convention with positive rather than negative total charge, negate the charged fields, not the neutral labels.

**Two small designs.** For each of the 18 supported vertices p of x, let S_p={i:q_i(p)=x(p)}. At such a point every q_i is either 0 or x(p), since y_i=x-q_i is signed-unit. Their sum identity forces |S_p|=4. The nine vertices in each sign shore give nine labels (four-subsets of nine indices). Every index belongs to exactly four labels of each sign: this is the genuine 4+4 half of every unrooted angle-ten decomposition established by [the complete support census, Section 1](../2026-12-24-018-angle10-low-crossing-excluded/README.md). Each such chosen half has 11 or 12 internal edges. For different vertices p,r in one shore, the negative-coordinate rule for the actual O(d_p) gives
```
-1 <= O(d_p)(r)=1-|S_p intersect S_r| ,
```
because no two same-sign support points are adjacent. Thus within each family the nine four-sets are distinct and all pairwise intersections have size at most two.

Write c_j for the number of unlike-shore label pairs intersecting in exactly j indices. Each of the 36 true edges of the four-regular support graph of x is counted by as many selected halves as its label intersection size. Each edge contributes at most 2, plus one more if the intersection has size 3 or two more if it has size 4. Summing first over the nine halves and then over the edges gives
```
99=9*11 <= sum_i e(I_i) <= 72+c_3+2c_4 .
```
This argument does **not** forbid intersections of four, or require that a charge-one cost-23 field be native.

**Complete design certificate.** For *any* two families of nine four-subsets of a nine-set, each index occurring four times per family and within-family intersections at most two, the exact maximum of c_3 is 25 and the exact maximum of c_3+2c_4 is 26. In particular the required 27 cannot occur. Run the adjacent plain `node verify.cjs`; it does not require a math library, repository checkout, solver, or network. A family on the first (blue) shore is built one block at a time. Reject overfilled labels or labels that would be impossible to fill even by appearing in every remaining block. Quotient at each level by the incidence bipartite graph, with point and block colors fixed. Its canonical form refines cells by all neighbor counts, then individualizes all possible members of the first smallest unresolved cell; vertices with identical full neighborhoods may be interchanged. At a leaf order the nine named labels by these cells and serialize all four-set masks in increasing order; take the least over the individualizations. This loses no blue isomorphism class. The nine nonempty levels contain 1,3,10,41,188,777,1746,981,68 representatives.

For each complete blue family enumerate *every* candidate red family on its nine named indices, in nonincreasing order of its individual contribution to the chosen score (mask order resolves ties). Enforce the same within-red degree and intersection rules. Since the search asks for score at least 24, prune only when even the sum of the best remaining scores would be too small. For scores 24/25/26 the exact counts with these blue representatives and named red families are 1,229/115/0 for c_3 and 1,346/115/4 for c_3+2c_4; neither score reaches 27, and a maximizing witness is printed separately for each score. These numbers count design pairs in the stated convention; none is asserted to arise in a Conway graph.

**Rank-38 corollary.** Use [the physical two-step theorem](https://github.com/mxym/math/commit/67c8c1a98fc222639ef01d9afb6f4de0818de38a). At a fixed oriented x, let n_x count native angle-ten edges, meaning that in the above lifts rho(y)=-rho(x). For such a y and *any other* angle-ten neighbor z, y.z=-x.z mod 7, namely 4 mod 7. The physical nonnegative two-step endpoint range is at most 10; hence y.z=4 exactly. The graph of product-four pairs on the k_x neighbors is K8-free, and all n_x native vertices in it are universal. In particular n_x<=7; equality forces k_x=7. If n_x=6, no two additional neighbors can form a product-four pair. Write N for the total number of true unoriented 018 lines, E for angle-ten edges, c for native angle-ten edges, and P for the number of physical unordered two-step paths with endpoint product other than four. Turan on the other k_x-n_x vertices gives at least (k_x-n_x)^2/(2(7-n_x))-(k_x-n_x)/2 such pairs at x (zero if n_x=7). Summing and applying weighted Cauchy yields the global necessary inequality
```
(P+E-c)(7N-2c) >= 2(E-c)^2 .
```
Also 2c<=7N. The same P is bounded above by min(a_0,E)+a_3+a_5+a_6+a_7+a_8+min(E,2D_3,D_3+W) using the [two-shadow bound](https://github.com/mxym/math/commit/6c4efdd5ad9f3a9db7cd50e3cb6dcb9f20b893fb). These are necessary counts, not a global contradiction.

