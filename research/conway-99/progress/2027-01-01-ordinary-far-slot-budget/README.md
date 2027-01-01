# The four slots on each far shore of an ordinary edge

Zhang, Yongxian

This note refers to rank-38 ordinary 016 axes, on any palette. Fix an actual edge ab. Orient every ordinary axis through ab positive at a and negative at b. For F among them let q be the number of other axes invoicing ab as their opposed edge, l the number forming a light pair with F whose entire shared square contains ab, c0 the number with signed product zero, and c1(+) and c1(-) the numbers with signed product one separated according to the sign in F of their single opposite overlap.

Then for each physical F and each crossed edge separately,
~~~
2q + l + c0 + max(c1(+),c1(-)) <= 4 .
~~~
It is not necessary to mix the two charges or to assume that far sites used at *different* edges never repeat.

**Proof.** F has four sites of each sign outside the union of the closed neighbourhoods of a,b: from the eight sites of a shore remove the corresponding endpoint and the three additional core neighbours of the opposite endpoint; there is no same-shore edge. An opposed overlap of two through axes must be far from both a,b, since a neighbour of a can only be negative if occupied, and a neighbour of b only positive. Conversely at a far site no two through axes can have the same nonzero sign. If they did, it and a or b would lie in the same common shore. By the [same-shore rule](../2026-12-28-rank38-ordinary-016-cap142/README.md) their two double cells must form a full alternating square. The other through endpoint of ab would thus be adjacent to the far site, a contradiction. Every far slot of F can consequently be spent at most once.

For any other through axis K with signed product t, the two baseline agreements are a,b. If a further agreement occurs, both full same-shore cells have size two and their square contains ab. Write Q=1 in this case and Q=0 otherwise. The number of opposed overlaps is exactly 2-t+2Q. If Q=1 the pair is heavy (t=4, spending zero) or light (t=2, spending one of each sign). If Q=0 an opposite cell of size two forces an opposite square, hence t=-2 and the pair invoices ab (two of each sign). Otherwise the two opposite cells have size at most one: t=0 spends one per sign, t=1 one specified slot, and t=2 none. This proves the first assertion. When t=1 an actual pair of axes can have this through-edge role for **at most one physical edge**: its two agreeing sites determine the edge and its single opposed site is isolated from them. When t=0 there are at most two such edges, one in each possible orientation.

**Account for the third axis of a near pair.** Fix an unordered near pair F,G with opposed edge ab, and still orient F,G alike at ab. They now have product -2. They spend four far slots of each other, leaving *two of each sign on each axis*. By the [fixed-edge matching theorem](../2027-01-01-ordinary-near-edge-matching/README.md), no third axis H through ab invoices this same edge with F or G. Put u=F.H, v=G.H, each in {0,1,2,4}. Let C_s count the triples from the [third-through injection](../2027-01-01-ordinary-near-third-022/README.md), with s=u+v; C_0=0. Let C40 be the part of C_4 with {u,v}={4,0}, and define Lstar by summing l(F,ab)+l(G,ab) once per near pair. All these counts refer to actual joint incidences, not to all fields in any short shell. For each of the two marked sources, the charges for successive H occupy distinct physical far slots. The exact debit for a given H summed over the two sources is
~~~
max(2-u,0) + max(2-v,0)
 + 2 [F,H light with square through ab] + 2 [G,H light with square through ab].
~~~
Consequently
~~~
3C1 + 2C2 + C3 + 2C40 + C5 + 2Lstar <= 8 Be ,
~~~
where Be is the number of near pairs. In particular the s=5 triples cost one even though s>4. The s=3 term is a far-slot tariff; it does not claim that all their 022 images are disjoint from other 022 inventories. The local four-slot bound can be used in lieu of this aggregated row.

For a separate conditional improvement on Lstar, suppose the graph on ordinary axes through each physical edge, joining axes by light squares containing that edge, has maximum degree at most two. We do not require or prove that additional condition here. Writing r,n,l for the number of through axes, invoices and light squares on ab, respectively, the matching leaves r-2n noninvoiced axes. These noninvoiced axes can account for at most 2(r−2n) of the 2l light-square ends. The remaining ends contribute to Lstar, so
~~~
Lstar >= sum_e max(0,2l_e - 2(r_e-2n_e)).
~~~
This optional lower bound is not used for the far-slot theorem itself. All counts at an edge can be applied to a selected subfamily as long as q,l,c0,c1 are restricted consistently.

Verify the finite arithmetic in standard Python with `python3 -IB verify.py`.
