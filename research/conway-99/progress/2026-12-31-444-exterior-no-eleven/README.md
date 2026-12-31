# No exterior 024 pair at product eleven; at most 74 lines outside a 444

Zhang, Yongxian

Fix a genuine 444 with support Z and complement B of size 55 in a hypothetical SRG(99,14,1,2). Two distinct exterior neutral integral 024 lines cannot have absolute product eleven. The **entire** collection of exterior 024 lines, not just a coherent subfamily, has size at most **74**, or **47** in exterior dimension at most seven. If there is no pair of absolute product twelve these bounds become **52** and **36**. No modular rank or palette assumption is made.

## The local contradiction

Orient the two fields f,g so that f·g=11. Their difference h=f−g has cost 26. By the [exterior short-lattice theorem](../2026-12-31-444-exterior-short-lattice/), f,g,h are signed-unit and all their shores are independent: for h use the excess (13−11)(13−12)−9e≥0 for e edges per shore. Thus each support induces a four-regular bipartite graph. There is no opposite-sign overlap. Write U,V for the private sites of f,g respectively, and W for the intersection. The sizes are 13,13,11; the three supports are U∪W, V∪W, U∪V.

At a vertex in any group the degrees into the other two groups agree by its two support equations. All three pairs of groups therefore have the same edge count k. A vertex of U has at most one neighbor in each of V and W, since it is off the support of g and every such B site has at most one neighbor of either g sign. Inside U the degrees are three or four. The sides must be six and seven, since 5·4<8·3. Choose the simultaneous sign for which U has six positives. Then W has six positives and five negatives, and V also has six positives. The number of internal edges of U is 26−k/2, at least 21 by the larger shore. Thus k is even and at most ten.

For a support indicator s_f=|f| define the genuine 127
~~~
 X_f = (A−3I)s_f/2 − 1 − 1_Z − f/2
~~~
as in the same exterior theorem, and similarly X_g; A denotes adjacency. Put d=s_f−s_g. Then d has sum zero, d²=26, d·h=−2 and dᵀAd=104−4k. Since (A−3I)²=21I−7A+2J and Ah=−4h,
~~~
 4 ||X_f−X_g||² = ||(A−3I)d−h||²
                   = 21·26−7(104−4k)+26−28 = 4(7k−46).
~~~
The difference is integral neutral and nonzero (7k≠46). Its cost is at least 14 by the [neutral minimum](https://github.com/mxym/math/commit/1678e956f042a4fe8ccd210bef0ba7e4f192006c). Hence k≥9, forcing k=10.

All seven negative sites of U now have internal degree three. Its three sites with degree four are positive. They are precisely the three sites in U belonging to the seven-site blind set K of g. We claim each positive site in U needs a neighbor in K. For a blind site this follows from the [127 seven-core theorem](../2026-12-31-127-long-seven-core/): K has no isolated vertex. At any of the other sites u of U, one neighbor belongs to each sign of g. Since X_g is +1 on its positive eight-set P in Z, −1 on K and on the positive shore of g, and zero at u, its equation AX_g=−4X_g−2·1 gives
~~~
 d_P(u) − d_K(u) − 1 = −2.
~~~
This proves the claim. But the three sites of K inside U are positive in f and cannot serve any positive site of U. The other four are outside the entire support of f, because K misses W. Each can serve at most one f-positive site. Six required contacts exceed four, a contradiction.

## The remaining product-twelve neighbors

The [product-thirteen exclusion](../2026-12-31-444-exterior-angle13/) gives absolute product at most twelve. Fix a field f. Orient each neighbor v of absolute product twelve by v·f=12. They form pairs v,f−v, since the second is another exterior 024. From each pair choose one representative and put u=v−f/2. These vectors have squared length 18 in dimension at most d−1, where d=8 or 7 by the [dimension theorem](../2026-12-31-444-exterior-eight/).

For different pairs and chosen representatives v,w, both v·w and v·(f−w)=12−v·w are bounded above by twelve, and neither equals eleven. Neither is zero: in that case the zero-product two neighbors together with −f form the forbidden [A3 path](../2026-12-31-444-exterior-no-a3/). Hence 2≤v·w≤10, and the u Gram entries off the diagonal are integral with absolute value at most four.

Suppose there are at least n such pairs, taking (d,n)=(8,10) or (7,8). Select n of them with Gram G. Rank at most d−1 gives
~~~
 Σ_{i<j} (16−G_ij²) ≤ (324n+16n(n−1)−324n²/(d−1))/2.
~~~
The integer budgets are 25 or 16. Join indices on which |G_ij|<4. Each such edge costs at least seven; there are at most three or two respectively. On an independent subset the principal Gram divided by two is the identity modulo two, hence its size is at most d−1. So there must be exactly n−(d−1) exceptional edges, necessarily a matching: if two shared an endpoint we could cover the edges with fewer vertices, contradicting the independence bound. Each has absolute entry three, since even one entry of absolute value at most two would cost at least twelve, exceeding the total budget together with the others. Now divide just the rows of isolated vertices by two. Modulo two we get transposition blocks on the matching and identity on the isolates. This forces full rank n, impossible. At most 18 or 14 actual neighbors of absolute product twelve remain per line, counting both members of each pair.

## Full line count

Normalize representatives to unit vectors in dimension d by dividing by √24. Use the polynomial P(t)=t⁴−(100/576)t². Its constant coefficient in the normalized spherical expansion is
~~~
 c = 3/(d(d+2)) − 100/(576d).
~~~
The remaining coefficients are positive: the monic degree-four harmonic kernel is t⁴−6t²/(d+4)+3/((d+2)(d+4)), and the monic degree-two kernel is t²−1/d. Their sums over all ordered pairs are nonnegative by the spherical addition formula, as in the [earlier quartic argument](../2026-12-31-444-exterior-angle13/). Thus for L lines the polynomial sum is at least cL². Off the diagonal the only positive terms arise from product twelve. With q the above bound per line, multiply the resulting inequality by 576² and divide by L for L>0:
~~~
 576² c L ≤ 576·476 + q·144·44.
~~~
Taking (d,q)=(8,18),(7,14) gives 74 and 47. Taking q=0 gives the further stated bounds under that additional hypothesis.

Run `python3 -IB verify.py` for the numerical inequalities, Gram budgets, parity check and exact rational rounding. This result does not require the exclusion of a single A2.
