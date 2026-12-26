# In the 35-site E212 one-extra case, two of four entire radial families cannot have 119 edges

Zhang, Yongxian. Assume exactly the determinant-49, no-Fano N412 face E=C=212, u=34, m=1, and suppose its 35 exceptional sites S have 119 edges. This statement concerns **any** internal triangle count. Use the [equitable completion](https://github.com/mxym/math/commit/bff3de2eea194dc33fdf383077048028cd54409e): there is a unique ordinary y outside S such that B=S∪{y} is a 36-set of internal degree seven and exterior degree four. Let Y=N(y)∩S, A=N(y)∖S and W=V∖(B∪A). Then |Y|=|A|=7, |W|=56. Each a∈A sees exactly three S points, each w∈W exactly four. The true plane station labels φ solve Σ_{x~a}φ_x=3φ_a modulo seven; φ vanishes outside S. Thus every such triple or quadruple sums to zero. Let H denote norm-six residue sites, and U=S∖H (including the sole zero-residue site p), h=|U|.

There is no zero-sum triple consisting of three norm-six plane labels in F₇² (eight labels; exact complete enumeration with repetition below). Thus every one of the seven triples at A meets U. Define J=Σ_{a∈A}(|N(a)∩U|−1)≥0, l=|U∩Y| and z=Σ_{i∈U}|N(i)∩Y| (ordered incidences; no division for edges within U∩Y). For a special i the two distinct sites i,y have exactly 2−1_{i∈Y} common neighbors, partitioned between A and Y. Summing this genuine-vertex identity gives
```
l + z + J = 2h−7.
```
In particular **at least four special sites are needed**. The radial costs (8,16,10,18,12,6 for norms 1..6) give precisely four nonzero populations with size 34 and cost 212. Two are now entirely excluded at e=119: two norm-three/32 norm-six; one norm-one, one norm-five/32 norm-six. Each would have only three specials counting p. In the remaining two norm-one/one norm-three/31 norm-six family (h=4) one has l+z+J=1. In the four norm-one/30 norm-six family (h=5) it equals three. This is not exclusion of either radial population at smaller edge counts.

**A second physical incidence cost.** Each special i∈B has exactly seven neighbors in V∖B=A∪W, so the 56 sets N(w)∩S of size four have exactly 7h−7−J special incidences in all. Therefore at least 63−7h+J of these genuine Q4 neighborhoods consist entirely of norm-six labels: ≥35+J or ≥28+J according to the surviving palette. Any four norm-six labels summing to zero are a union of two antipodal pairs; every such footprint hence costs at least two opposite-label pair incidences among actual S-stations. Equivalently, if P is the set of unordered pairs i,j of H with φ_i=−φ_j, then
```
Σ_{i,j∈P} |N(i)∩N(j)∩W| ≥ 2(63−7h+J).
```
When all four labels live on one antipodal axis their contribution is four, so the lower price does not force exactly two. A direct proof of the circle fact: two pairs on a fixed anisotropic circle with the same **nonzero** sum have a common midpoint, and their half-differences lie on its one-dimensional perpendicular line with equal squared lengths; they differ by sign. For sum zero the pair itself is antipodal. Apply to the first pair and the negatives of the other pair. The verifier also checks all multisets directly.

Run `python -I -B verify.py` (standard library). The graph incidences and the B completion are exact; none of these counts assume an extension of the ordinary involution to the entire graph.
Independent cold replay covered all 120 triples, 330 quadruples and four radial families. The two excluded families are excluded at every e=119 triangle count, not at smaller e.
