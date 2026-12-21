# Two exchange-seven neighbors force a short independent-positive marking

Zhang, Yongxian

Assume graph-wide absence of unit 026. Fix a 337 field b and its positive pair P. If b has two different exchange-seven neighbors at that same pair, then the graph has **either a unit 127 with independent positive shore, or both a unit 125 with independent positive shore and a unit 024**. In particular if units 024 and 127 are both absent, the entire exchange-seven graph on each positive-pair fiber is a matching. This is a restriction on its distance-seven edges, not on all the other exchanges. It remains valid when every negative shore in the given fiber is triangle-free.

Use the notation and conclusions of the [degree-two proof](2026-12-21-337-fano-degree-two.md): the two exchange neighbors give cocliques I₁,I₂ with |I_i|=22, at distance h=|I₁∖I₂|≥11. Let N be the 35 negatives of b. Write I_i=Y_i∪E_i, with Y_i⊂N of size 19 and E_i consisting of three b-zero sites. Each T_i=N∖Y_i is an independent 16-side. The 121 field c_i=b+1_{I_i} has positives P∪E_i and exactly one positive edge. Since P and E_i themselves are independent, this is one edge from P to E_i.

Consider v=−b−1_{I₁}−1_{I₂}. A 22-coclique has four neighbors at every exterior site, so its indicator has charge −2; v has charge one. Since b·1_{I_i}=−19, its squared norm is
```
               t=37+44−76+2(22−h)=49−2h≤27.
```
Its positive shore is exactly T₁∩T₂, independent. Outside that shore its only possible nonunit entries are −2 at E₁∩E₂. In fact none occur. Write s for the number of positive sites and k for the number of −2 entries, and w_i=−v_i on the negatives. Their total mass is M=s+11, and their squared mass is M+2k since their weights are one or two. Thus t=2s+11+2k. Each positive has weighted negative degree six; sum the equations at negative sites after multiplication by w_i to obtain
```
       6s=4(M+2k)−2M+2 Σ_{negative edges ij} w_i w_j.
```
The edge sum equals 2s−11−4k=t−22−6k≤5−6k, impossible if k≥1. In particular E₁,E₂ are disjoint.

The resulting unit v has exactly t−22 negative edges. Two distinct ones are already furnished by the edge from P to E_i for i=1,2, so t≥24. As t is odd and at most 27, it is either 25 or 27 (i.e. h=12 or 11).

To handle t=25 let L be the union of negative components on which T₁,T₂ give opposite colorings. Their equal sizes mean each color in this switched union consists of |L|/2 sites. As the three-site E_i are disjoint, h=3+|L|/2, so |L|=18. For x∈N put η(x)=|N(x)∩P|. Each component is bipartite and its internal degrees are 2+η. Both classes of L have equal size and equal total internal degree, so each has the same total η, call it u. The internal degree sum on Y₁ is 45, the number of edges of N, so η(Y₁)=45−38=7. Consequently η(Y₁∩Y₂)=7−u. All these 7−u root edges are negative edges of v, distinct from the two P-to-E_i edges already found. Since v has just three negative edges, u≥6. The union L has e(L)=18+u≥24.

With D=3I−A, use the [negative-density transform](2026-12-20-conway-337-negative-density/DENSITY.md): the integral field f=3(b+1)+D1_L has charge zero and squared norm 360−14e(L). At e=25 it would have squared norm ten, below the nonzero neutral minimum fourteen, and at larger e it would have negative squared norm. Hence e=24, the squared norm is 24, and the [short-shell unit theorem](../unpublished-neighbor-sieve/short-shell-moments.md#when-the-nonzero-labels-must-all-be-signed-units) makes f a genuine unit 024. No claim is made that any graph realizes either alternative.