# Exchange-seven 337 pairs form a matching without 026

Zhang, Yongxian

Assume graph-wide absence of unit 026. Fix a 337 field b and its positive pair P. Then b cannot have two different exchange-seven neighbors at that same pair: **the exchange-seven graph in every fixed-positive-pair fiber is a matching**, at any rank. This requires only the absence of unit 026. It does not assert absence of individual exchange-seven pairs or bound other exchanges, and applies even if every negative shore in the fiber is triangle-free. We assume two neighbors for contradiction.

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

With D=3I−A, use the [negative-density transform](2026-12-20-conway-337-negative-density/DENSITY.md): the integral field f=3(b+1)+D1_L has charge zero and squared norm 360−14e(L). At e=25 it would have squared norm ten, below the nonzero neutral minimum fourteen, and at larger e it would have negative squared norm. Hence e=24, the squared norm is 24, and the [short-shell unit theorem](../unpublished-neighbor-sieve/short-shell-moments.md#when-the-nonzero-labels-must-all-be-signed-units) makes f a genuine unit 024. 
## Eliminate both remaining distances between the cocliques

For either $h=11,12$, let $S=I_1\setminus I_2$, $R=I_2\setminus I_1$, and let $H(x)$ count the neighbors in $S$ of any $x\notin S\cup R$. This also counts its neighbors in $R$, since both coclique indicators have the same eigenfield equation. In particular $H=0$ on $I_1\cap I_2$. Each marked shore is independent and each of its sites sees four in the other shore. Consequently the sum of $H$ on neighbors of an exterior site $x$ which are also exterior to $S\cup R$ is $2h-5H(x)$: the exact two-step sum into $S$ is $2h-H(x)$ and the neighbors in $R$ contribute $4H(x)$.

The disjointness of $E_1,E_2$ proved above implies $I_1\cap I_2=Y_1\cap Y_2$, with $h=3+|L|/2$ for the switched-component union $L$. Use the same variable $u$ for the common total root incidence on each of its two color classes, which have equal size. The negative edges of $v$ include the $7-u$ contacts from the roots to $Y_1\cap Y_2$ and the two separate contacts to $E_1,E_2$. Since there are $t-22$ negative edges in all, $u\ge31-t$. Also
[
H(p)+H(q)=u+1,
]
because $S$ consists of the swapped 19-side part and the three sites of $E_1$, which have exactly one root contact.

By the [distance-gap identity](2026-12-21-337-fano-switch-fibres.md#global-coclique-consequences), on the exterior of $I_1\cup I_2$ (not including their intersection) the sum of $(H-1)(H-2)/2$ is $(h-7)(h-11)$. At $h=11$ it is zero, so the two exterior roots have heights at most two each; however $t=27$ gives $u\ge4$ and root height sum at least five. This is impossible.

For $h=12$, the preceding density calculation gives $e(L)=24=18+u$, so $u=6$. The two roots have heights summing to seven, and the exterior anomaly budget is five. The only possible root heights are three and four: heights two and five already cost six. Their anomalies use four units. The height-four root has six neighbors outside $S\cup R$, with total height $24-5\cdot4=4$. At least two of them must be at height zero. The roots have just $7-u=1$ total contact to $I_1\cap I_2$, so at least one height-zero neighbor lies outside $I_1\cup I_2$. This site $z$ uses the one remaining anomaly unit: every other nonroot site outside the union has height one or two.

Since $z$ is outside both 22-cocliques and misses $S$ and $R$, its four neighbors in either coclique all belong to $I_1\cap I_2$ and have height zero. Hence among its fourteen neighbors at most ten contribute to the height sum, each with height at most two except for the two roots (heights four and three). This sum is at most $4+3+8\cdot2=23$. But the exact exterior height sum at a height-zero site is $24$, a contradiction. This eliminates $h=12$ and proves the matching theorem.
