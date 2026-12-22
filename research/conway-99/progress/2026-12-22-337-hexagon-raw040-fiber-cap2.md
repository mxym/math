# A directed raw040 has at most two marked induced positive hexagons

The [prior full injection](2026-12-21-337-negative-hexagon-exits.md#a-unique-positive-hexagon-on-every-neutral-norm-40-field) is stronger than this bound. The argument below is retained for its separate edge/moment estimates.

Zhang, Yongxian

The cap is unconditional. Keep the orientation of the raw neutral norm-40 field, and count induced hexagons on its positive *single* sites. Each is a physical inverse marked negative cycle in a true337 as in [the earlier cap-three lemma](2026-12-22-337-hexagon-raw040-fiber-cap3.md). That lemma already handles any field with a positive double (at most two marks) and excludes any positive triple in a field with a mark. Suppose all positive sites are singles; denote them by P, their number n, and the number of edges on them by e. Put t_x = |N(x) ∩ P|. The degree and common-neighbor equations of the graph give
```
Σ t_x = 14n,     Σ binom(t_x,2) = n(n−1)−e.
```
Summing the neutral eigenrow Af = −4f on P gives weighted negative incidence
```
Σ_{f(x)<0} (−f(x))t_x = 4n+2e.
```
For integers t,m ≥0 use binom(t,2) ≥ mt−m(m+1)/2 (the difference is (t−m)(t−m−1)/2).

First assume no negative triple. By the preceding lemma at most two negative doubles occur. For k=0,1,2 their number, the counts at +1,0,−1,−2 are 20−k,59+3k,20−3k,k. Use slopes m=1,2,5,8 respectively in the inequality. The slope-weighted sum equals 2·14n−2e+3(4n+2e)=40n+4e. The constant subtracted is n+3(59+3k)+15(20−3k)+36k=497−k, giving
```
5e ≤ 77+k².
```
Thus e≤15,15,16 respectively. Different marked hexagons either are disjoint or (by the preceding lemma) are the only two marked cycles in their common entire positive component. In this case their union has order at least ten and at least eleven edges: the nine-site overlap is already excluded even with negative doubles. Three marks would therefore need at least 6+6+6=18 edges, or at least 11+6=17, both too many.

Otherwise the preceding lemma shows that there is precisely one −3 and no other negative double or worse, since shifting the triple by its single station produces unit121. The counts at +1,0,−1,−3 are 17,67,14,1. The slopes 1,1,4,10 give 272−e≥14·17+3(4·17+2e)−(17+67+140+55)=163+6e, so e≤15. In this case even the smallest nine-site overlap has ten edges: three marks require at least 10+6=16 edges, again impossible.

Consequently each directed raw040 has at most two of these inverses, without rank, no026 or no121 hypotheses. In the no-unit026 branch let B3 be the number of eligible true337s with three negative components and negative girth at least six. The [established at least seventeen negative hexagons](2026-12-22-337-three-components-seventeen-hexagons/README.md) per such field, of which at least fourteen meet both roots, then give at least ceil(17 B3/2) different directed raw040s, and at least ceil(14 B3/2) directed outputs without a positive double. These bounds do not force B3>0 and the restricted count is a subpopulation, not an additive stock.