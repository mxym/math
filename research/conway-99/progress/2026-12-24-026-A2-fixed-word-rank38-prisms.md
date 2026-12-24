# Fano translations of a marked three-cube word have degree at most four at rank 38

Zhang, Yongxian

Fix the physical three signed cubes and a specific majority mask in each in the [independent 026 triangle theorem](https://github.com/mxym/math/commit/e83c8e2fdb846f76200f41083ab9f6fddee1ed96). Fix the simultaneous orientation of the frame, so a realization is unambiguously the ordered triple \(u_i=t+w_i\) on the three specified indices. Its common exterior support \(X\) has size \(18-q\), \(1\le q\le4\). Call two realizations adjacent if their actual translation \(g=t-t'\) has square 14. This is a graph on frames with the **same complete word and named frame**, not the whole projective graph on 026 lines. It only counts this directed-lift distance, not the distances to simultaneously reversed triples. Let \(d\) be a vertex degree in this graph.

**At rank 38, \(d\le4\).** In a four-star, two Fanos are in each of two sign classes. For \(q=3\) a new physical signed-unit field of cost 18, 20 or 22 is forced. For \(q=4\) it is a physical 020, and the four lines have just one contact spectrum specified below. Consequently absence of true 020 gives \(d\le3\) for \(q=4\). These are limits on translations and no exclusion of all \(q=3\) or \(q=4\) triangles is claimed.

Use the nonsingular six-dimensional square-discriminant residual quadratic space over \(\mathbf F_7\) of [the rank-38 physical norm-sphere](https://github.com/mxym/math/commit/6e86cbb901839bf12fc67c7ccff0d379bec836b3). Distinct true Fano fields are never orthogonal, their absolute products are \(1,2,4\), and for lines oriented alike at a common site their actual products are \(1,2,4\), so they agree at *every* common site in that orientation. Their support intersection size equals the absolute product ([Fano layer theorem](../2026-12-20-norm14-all-intersect-orthogonal-ten.md), [no orthogonal Fanos](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394)). The neutral minimum squared norm is 14.

The two axes \(w_1-w_2,w_1-w_3\) have Gram \(\left(\begin{smallmatrix}16&8\\8&16\end{smallmatrix}\right)\); its determinant \(192\equiv3\bmod7\) is nonsquare. The orthogonal complement has dimension four and nonsquare determinant. The centroid \(\mu=(u_1+u_2+u_3)/3\), with division legitimate modulo seven, belongs to this complement by the three mutual products 18. Its norm is \(62/3\equiv2\bmod7\), a nonzero square. Thus after removing this vector too, the complement \(V\) has dimension three and nonsquare determinant. Every outward step \(g\) is a true Fano supported off all 24 cube stations; one has \(u_i\cdot g=7\) for all \(i\), by equality of norms before and after the move. Hence \(g\in V\) after residual projection. The outward steps give distinct Fano lines: if their absolute line is the same, \(u_i\cdot g=7\) fixes its sign and the destinations coincide.

For three such lines with outward products \(a,b,c\), the Gram determinant is \(2abc\bmod7\ne0\). Their images therefore span \(V\), of nonsquare determinant. The scalars \(1,2,4\) and the factor \(2\) are squares; their negatives are nonsquares. Consequently the three product signs have product \(-1\). In particular no three steps pass through the same physical station: otherwise orient all alike there and all three products are positive, which has the *same* sign product before or after switching any of the three orientations. Every single step removes exactly seven sites of \(X\): it is unit, zero on all frame stations, and \(u_i\cdot g=7\) counts precisely the matching occupied sites (opposite signs on \(u_i,g\) would produce a double in \(u_i-g\)). Thus \(7d\le2(18-q)\) and \(d\le4\).

The triangle sign law also gives a bipartition in which outward products are negative within each group and positive across: fix a reference sign, put a first line in group one and partition the rest by its signs. Within a group the removed seven-sets are disjoint, since a common removed site forces agreement there. Hence each group has at most two lines. A four-star therefore has two in each. Reorient the second group by a simultaneous sign reversal and call the resulting four Fanos \(h_1,h_2,h_3,h_4\). All six pair products are negative. Put \(x,y\) for the absolute products within the two groups, \(a,b,c,d'\) for the four cross products ordered as a two-by-two matrix. No station lies on three, and at every doubly used station the two \(h\)'s cancel. Hence **every subset sum of the \(h_i\) is signed-unit**, unless zero. The sum \(Z\) of all four has cost \(56-2(x+y+a+b+c+d')\). It is nonzero because the six absolute products are at most four each; the neutral minimum now gives cost at least 14. The four-by-four Gram determinant is zero modulo seven:
\[
 (xy)^2+(ad')^2+(bc)^2-2xyad'-2xybc-2ad'bc\equiv0\bmod7 .
\]
The four actual intersections of removed sets across groups have sizes bounded entrywise by the cross-angle matrix, row and column sums at most seven, and total at least \(28-|X|=10+q\). These are necessary constraints only.

Here is an exact finite replay of the remaining \(3^6\) entries.
```python
from itertools import product
from collections import Counter
A=(1,2,4)
tables=[Counter() for _ in range(4)]
spectra=[set() for _ in range(4)]
for x,y,a,b,c,d in product(A,repeat=6):
    v,w,j=x*y,a*d,b*c
    if (v*v+w*w+j*j-2*v*w-2*v*j-2*w*j)%7: continue
    n=56-2*(x+y+a+b+c+d)
    if n<14: continue
    m=max(sum(z) for z in product(*(range(h+1) for h in (a,b,c,d)))
          if max(z[0]+z[1],z[2]+z[3],z[0]+z[2],z[1]+z[3])<=7)
    for q in range(1,5):
        if m>=10+q:
            tables[q-1][n]+=1; spectra[q-1].add((x,y,a,b,c,d))
assert [set(v) for v in tables]==[{18,20,22,24,26,28,30},{18,20,22,24,26,28},{18,20,22},{20}]
assert spectra[3]=={(1,1,4,4,4,4)}
print(tables)
```

At \(q=4\) the normalized-sign four-star thus pays four cross sums \(h_i+h_j\) of cost 20, two within-group sums of cost 26, and four triple sums of cost 24, besides \(Z\) of cost 20. These are *simultaneous* fields, not four or ten independent inventories per star. Within each of the two-pair, four-pair and four-triple categories the projective fields are distinct: every \(h_i\) has \(14-1-4-4=5\) private stations, read off the subset at any such station. This also separates \(Z\) from the pair sums. The two within-group sums have mutual product \(-16\) and their residues agree in the normalized-sign convention: before flipping the second group the mod-seven Gram has kernel spanned by \((1,1,1,1)\) and rank three, a nondegenerate ambient ternary space; after flipping, the kernel generator is \((1,1,-1,-1)\). Both sums are genuine 026s, supported outside the entire core. If oriented to agree with the old \(X\), their vectors have product \(+16\) and **opposite** residual vectors, hence the same projective residual class. This gives projective half-distance ten.

For completeness, whole-frame blind sites are intrinsically scarce even before imposing the translation. In an exterior row the signed neighbor sum of each \(w_i\) is the same (all pair differences are neutral eigenvectors vanishing there). In each cube at most one site of each sign is seen: same-shore pairs already have two common neighbors within that cube. Thus either the row hits a single site of a uniform intrinsic sign in each cube, or it sees one pair of opposite signs in every cube of some subset \(I\) and misses the others. A cube has \(8(14-3-2)=72\) edges to the 75 exterior sites. Exactly \(12+2\cdot4=20\) exterior rows hit both signs of that cube, from its twelve adjacent and four antipodal opposite-shore pairs (no common neighbor inside any of the three cubes). This leaves 32 single-hit rows. For two distinct cubes the exterior paths of length two between them number \(2\cdot64-8-(24+24+8)=64\). Subtracting the 32 single rows, and dividing by four, gives eight double-pair rows meeting both specified cubes. On the other 43 rows, the counts by \(|I|=0,1,2,3\) are therefore \((7-s,12+3s,24-3s,s)\), \(0\le s\le7\). Every negative-product pair of outward steps overlaps only on *new* stations where the two targets make opposite signs. Such a station sees no cube vertex: these three fields jointly occupy every cube site with fixed permanent sign, and each target gives it the opposite or the same sign with the same old word. The overlaps for different negative pairs are disjoint by the ternary three-line argument. Thus at a four-star \(x+y\le7-s\); in particular at \(q=4\), \(s\le5\).