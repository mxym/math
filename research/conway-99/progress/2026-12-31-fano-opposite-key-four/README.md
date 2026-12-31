# At most four mutually eight-intersecting Hoffman sets at one nonadjacent Fano root pair

Zhang, Yongxian

Fix a genuine Fano with positive root x and negative root y **not adjacent**. Consider physical 22-cocliques which contain x and y and have no Fano blind site or other Fano root. If each pair of distinct selected cocliques meets in eight sites, there are at most **four**. No rank or palette assumption is needed. At rank 38 it applies to *all* original-native sets containing x,y: the corrected Fano endpoints are nonnative, so each original-native label takes one root on each shore and no blind station; two different native labels meet in one or eight, hence here in eight. See the [endpoint residue proof](https://github.com/mxym/math/commit/5f99a99e9c360bd5542486d49a6e8775561482b0). In particular, any actual Fano root belongs to at most twelve native labels since its opposite shore has only three nonneighbors. This is a fixed-key cap, not a general bound of four original-native sets per Fano.

**Three vectors on the remaining bright bank.** A Fano has seven independent roots per sign, with the bipartite incidence of degree four (opposite nonneighbors are Fano-plane incidences). Its fifteen blind sites see no roots; the seventy bright sites see one of each sign. Each root sees ten bright points. The 20 remaining sites of any selected 22-set are bright and avoid both x and y. This pool L has 52 sites: the ten bright neighbors per root overlap in the two actual common neighbors z,z' of x,y. Write g on L for the multiplicities of m selected sets. Distinct residual 20-sets meet in six, so
~~~
sum g=20m,      g·g=6m²+14m.
~~~

Let U be the two other positive roots avoiding y and the two other negatives avoiding x. They span a cross K2,2: in the Fano plane the two other points of the line y lie on neither of the two other lines through x. Each of the four roots sees eight points of L. Indeed its ten bright neighbors cannot touch the same-sign marked root, and two touch the nonadjacent opposite marked root (all their common neighbors are bright). Two same-sign roots have no common bright; each cross pair in U is adjacent and has a unique common bright, necessarily in L. These four sites differ. Thus the number h of neighbors in U at a point of L takes 0,1,2 on 24,24,4 points. Each member of U is outside each selected 22-set and sees four of it, none a marked root. Hence h·g=16m.

The two bright stations z,z' are nonadjacent (an edge would have two common neighbors x,y), and their only common neighbors are x,y. Each touches nine bright sites. Its one common neighbor with x and its one with y are both bright: its only roots are x and y, which are nonadjacent. The two common bright neighbors are distinct: a coincidence would be the other member of {z,z'}, nonadjacent. Accordingly each of z,z' meets L in seven neighbors and these two seven-sets are disjoint. Their indicator sum a on L is zero/one with sum 14. Both are outside each 22-set and already see x,y, so a·g=4m.

For h·a, each u in U is nonadjacent to both z,z', since those two bright sites have roots x,y. Each such pair has two common bright neighbors: neither marked root touches u, and no blind touches it. Among the eight two-step paths for a fixed z from z to U exactly two intermediate sites are outside L. Indeed z has exactly two bright neighbors outside L, its mate at x and its mate at y. Its mate at x has positive root x and a different negative root v. This v cannot be adjacent to x: in the induced matching on N(x) the mate is already paired to z. Hence v belongs to U, and is the sole U contact of that mate. The analogous assertion holds at y. This proves h·a=2(8−2)=12.

On the vectors (1,h,a) the Gram is
~~~
     52 32 14
     32 40 12
     14 12 14
~~~
and their products with g are m(20,16,4). The projection of g is m(98+69h−66a)/319, with squared norm 2800m²/319. Comparing g·g excludes m≥6 (or select just six). At m=5 the residual squared norm would be 180/319. Yet on every site g is integral, and for h=0,1,2 and a=0,1 the distance of 5(98+69h−66a)/319 to an integer is at least 96/319. The residual is at least 52(96/319)²>180/319. This excludes five as well.

Run `python3 -IB verify.py` to reproduce the finite Fano-plane counts and both rational tests.
