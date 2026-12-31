# Physical four-contact graphs contain no K₃,₃,₃

Zhang, Yongxian

At station 7-rank 38 take any selection of n genuine unoriented Fano axes and join pairs with absolute inner product four. **There are no three disjoint triples with every cross-pair joined**, even allowing arbitrary edges within the triples. This is a finite-rank obstruction, not a claim that the entire contact graph is tripartite.

Write m=m₁+m₂ for its missing edges (absolute products one and two), and τ(n,b) for the missing edges in the balanced complete b-partite graph. We prove
~~~
m ≥ τ(n,3)−10       for all n,
m ≥ τ(n,3)          for n≥39, strictly for n≥40.
~~~
Some lower bounds from this contact-graph argument alone are:
~~~
n          12  19   30   39   40   42   47   50   54
m          12  42  128  234  248  276  355  408  483
τ(n,3)     18  51  135  234  247  273  345  392  459
~~~
These are hereditary contact-graph inequalities, **not** best overall bounds at every size or assertions that such sizes occur. For example the [seven-per-station theorem](../2026-12-31-fano-station-seven-cap/) already gives n≤47. At higher sizes a different estimate is stronger: count common root sites on all pairs. We get m₁+2m₂+4m₄≤42n, since a site on t≤7 supports contributes binom(t,2)≤3t. Thus also m≥ceil((4 binom(n,2)−42n)/3), stronger than the displayed recurrence at n=47. The size 54 row is a formal check only. In contrast, at n=19 the contact recurrence raises the previous bound of 41 to 42 and at n=24 it raises 72 to 75. No palette assumptions are imposed.

## Why three triples are impossible

The [negative-triangle exclusion](../2026-12-31-fano-no-negative-four-triangle/) makes every triangle sign-positive. On a complete tripartite subgraph with all three parts nonempty, orient one triangle to have products +4. Orient each other vertex to agree with the two reference vertices outside its part; their triangle makes this possible. For any two vertices from different parts use the reference vertex in the third part to see that their product is +4.

Work in the [six-dimensional reduction](../2026-12-20-rank38-337-seven-common-pair.md) of the integral neutral fields at this rank. Each triple has Gram with diagonal zero and off-diagonal entries a,b,c, all nonzero modulo seven by the [physical angle list](../2026-12-24-no-orthogonal-fano/). Its determinant is 2abc, so the three vectors are independent and span a nondegenerate space Hᵢ. Their two independent differences from one of the three span a plane Dᵢ. Because cross products are constant, Dᵢ is perpendicular to Hⱼ for j≠i.

The three difference planes form a direct sum: in a dependence d₁+d₂+d₃=0 with dᵢ in Dᵢ, pairing with Hᵢ makes dᵢ orthogonal to Hᵢ, so it vanishes. Thus the planes fill the six-dimensional ambient space. But H₁, of dimension three, is orthogonal to D₂+D₃, of dimension four. The perpendicular space has dimension two, a contradiction.

## Six-clique satellites are directed arcs

We use the [earlier clique deletion proof](../2026-12-31-fano-contact-turan-four-and-three/), including its [four-clique satellite bound](../2026-12-31-fano-contact-turan-four-and-three/stronger.md). On an aligned six-clique every outside vertex has at most four neighbors. In case of four, orient to give positive contacts. The six products consist of four 4s, one 2 at position i and one −1 at j. Draw i→j. This vertex is determined among all selected lines by the arc: identical finite projections in the full basis have product zero, impossible on distinct lines.

The product between two arcs with columns p,q is 5pᵀq−(Σp)(Σq) modulo seven. For different arcs it is 4 on reversal, 1 on a common tail or common head, 2 on disjoint arcs, and 3 on a directed path of length two with distinct ends. The last is forbidden: a common positive anchor makes the product −4 impossible. The verifier checks every ordered pair. Thus any directed two-cycle is isolated. After b such cycles the remaining directed graph has only sources and sinks and isolated vertices. There are at most
~~~
2b + floor((6−2b)²/4) = 9,6,5,6   for b=0,1,2,3
~~~
arcs in all. Only reversals are edges of the contact graph among these vertices. Consequently the t four-hit vertices have at least L₆(t)=binom(t,2)−max b missing edges internally, using just the b with 2b≤t≤2b+floor((6−2b)²/4).

## Starting the recurrence with K₄-free graphs

Suppose the contact graph is K₄-free with minimum degree at least n−b>n/2. Take a triangle; one exists since any edge has a common neighbor by the degree bound. The common neighborhoods of its three pairs give disjoint independent sets X,Y,Z each containing its opposite triangle vertex. Each size lies between n−2b and b. There are at most 3b−n vertices outside them: summing the input triangle's degrees gives at least 3(n−b), and each vertex contributes at most two inside the union or one outside.

A member of a set of size u misses at most b−u vertices outside that set, counting that its own set including itself is entirely unavailable. Suppose the sizes can be ordered u,v,w with
~~~
u≥3,    v≥3+2(b−u),    w≥3+2(b−u)+2(b−v).
~~~
Take each designated triangle vertex and two others in each class, in the indicated order. The triangle vertices already have every required cross edge. The two extras in each earlier set can forbid at most the stated number of choices in the next one. This would give the forbidden three triples.

Test b from ceil(n/3) upwards, succeeding if n−b>n/2 and **every** size triple in the indicated range admits such an order. At the first failure b₀ we know the minimum degree is at most n−b₀. This follows from the preceding successful test, or from Turán if the first test itself fails. The K₄-free bound f(n) is the maximum of τ(n,3) and f(n−1)+b₀−1, deleting a vertex of minimum degree. Put f(0)=0.

## The other three levels

For k=4,5,6 consider a Kₖ₊₁-free set; k=6 covers every graph by the six-clique bound. Either it has no k-clique (use the preceding level), or fix a k-clique. Set r=n−k and let t count outside vertices having exactly k−a+1 hits, where
~~~
k   a   maximum t     L(t), missing edges within these t
4   2       20         binom(max(0,t−3),2)
5   2        5         τ(t,2)
6   3        9         L₆(t).
~~~
All other outside vertices have at most k−a hits. With q the lower bound at this same level, removal of the clique costs at least ar−t+max(q(r),L(t)), including the residual graph. Also the minimum degree is bounded by the mean on the clique and, for t>0, by the mean on the t vertices. Upper bounds on these means are
~~~
[k(k−1)+(k−a)r+t]/k,    r−t+k−a+1 + 2[binom(t,2)−L(t)]/t.
~~~
Let D be the smaller available floor. Thus one can also use q(n−1)+n−1−D by deleting one vertex. Take the larger of the two cost bounds for each t, then the minimum across t and the no-clique alternative. All levels are hereditary. No internal and cut charges are silently duplicated.

The standard-library checker evaluates all levels through n=54. For completeness, when n≥55 every graph considered has minimum degree at most floor(2n/3)−1. In the K₄-free case use b=ceil(n/3): each of the three sets has at least n−2b≥17 points and b−u≤3b−n≤2, enough for the three-triple contradiction. Otherwise take a maximum clique, and the three corresponding clique means above are at most n/2+6, 3n/5+2, n/2+7/2 respectively, each strictly below floor(2n/3). Removing a minimum-degree vertex then adds at least ceil(n/3) missing edges, one more than the increase of τ(n,3). This proves the full claims.

**Replay.** Run `python3 -IB verify.py`. The code checks the arc table and integer induction. To reproduce the input bound for k=4, also run the independent finite satellite enumeration in the linked four-clique proof.
