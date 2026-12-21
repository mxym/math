# Negative-double native 339s force leaf-triangle flags on true 042

Zhang, Yongxian

Use \(d_x=3e_x-Ae_x\), \(D_T=\sum_{x\in T}d_x\) and the physical charge convention \(Ag=-4g-2a\mathbf 1\). Let \(Q_0\) and \(Q_{\rm adj}\) count actual charge-\(+3\) native raw339s having one \(-2\), distinguished by whether the two positive sites are nonadjacent or adjacent. These classes occur with no assumption about the negative triangles of any 337. On a real signed-unit neutral042 \(y\), call a monochromatic triangle a **leaf flag** when its same-shore component is a triangle with one leaf. This is a per-triangle flag; opposite signs and different actual vectors are kept distinct.

## At least twelve or eighteen flags from each raw 339

Write \(x\) for the double and \(p,q\) for the positive sites of \(g\). The raw339 budget at a negative double gives two positive singles and no other anomaly, and \(Ag(x)=2\) implies \(x\) sees both \(p,q\) and no negative single. Its twelve other neighbors are zeros. The link at \(x\) is a perfect matching. Say a zero \(z\in N(x)\) is free when it misses \(p,q\). If \(pq\) is not an edge, each positive in the link has its own zero mate, leaving ten free zeros; if \(pq\) is an edge they are mated to each other, leaving twelve.

At a free \(z\), the row \(Ag(z)=-6\) and the contribution \(-2\) from \(x\) mean that four negative singles and nine zeros complete \(N(z)\). In the matching on \(N(z)\), the mate of \(x\) is a zero: it is another member of \(N(x)\) and cannot be \(p\) or \(q\) by freeness. The six remaining pairs have eight zeros and four negative singles, so at least two pairs are zero-zero. They give two triangles \(T\) of zeros through \(z\) without \(x\). No such triangle contains two neighbors of \(x\): their edge would already have its unique cap \(x\). Thus these triangles counted at different free \(z\)'s are distinct.

The number of these triangles that meet a positive-site neighborhood is bounded as follows. A spoiling vertex \(w\) in one of those triangles sees \(p\) or \(q\), respectively, but lies outside \(N(x)\): in the latter matching it could not see both \(z\) and one of the positives. Suppose it sees \(p\). Then \(w,x\) are nonadjacent with \(p\) a common neighbor, so \(w\) sees at most one of the free \(z\)'s. For that \(z\), the edge \(wz\) has only one triangle, so the spoiling zero costs at most one triangle. At each of \(p,q\), the row is \(-10\): if they are nonadjacent, this gives five zero neighbors, exactly one in \(N(x)\); if adjacent, it gives three zero neighbors, all outside \(N(x)\). Thus at most eight candidate triangles are lost in the nonadjacent case, or six in the adjacent case; a zero adjacent to both positives can only lower the losses. The surviving all-zero triangles meeting \(N(x)\) and anticomplete to \(p,q\) number at least \(2\cdot10-8=12\) or \(2\cdot12-6=18\).

For each survivor \(T\), \(y=g-D_T\) is neutral native of norm \(39+39-2\cdot18=42\). It is signed unit: its three sites in \(T\) become \(-1\); away from \(T\), each exterior wing is raised by one, including \(x\), and neither positive is touched. The only negative \(y\)-vertex outside \(T\) seeing \(T\) is \(x\), because a negative-single \(g\)-wing becomes zero. The usual monochromatic triangle lemma then makes this a triangle with one leaf as a whole component (or use the raw446 budget in the cited proof). The flagged inverse is \(g=y+D_T\) with \(T\) the negative triangle; for the opposite orientation invert after negating \(y\). We have obtained at least \(24Q_0+36Q_{\rm adj}\) distinct oriented leaf flags. No individual source is presumed to exist.

## A rank-free cap of eight leaf flags per direction

Use the [high-triangle geometry above](2026-12-21-native042-angles-and-337-no-triangle.md): each shore's monochromatic triangles are disjoint and anticomplete, their components consisting of a triangle with at most one leaf; every root triangle accounts for at least 18 opposite neighbors, all distinct, and a rooted leaf adds one to this minimum. Put \(e_T=D_T+\mathbf1/3\). For \(k\) positive and \(l\) negative anchored triangles, let \(D\) be their cross edge count and \(Z\) the sum of their unsigned \(e_T\)'s. By the same projection calculation,
\[
\|Z\|^2/7=k(k+3)+l(l+3)+2(kl-D).
\]
On one shore there are at most five leaf triangles; if the shore has at least six triangles, at most three can have leaves because only 21 sites exist. Therefore nine leaf flags are possible only for \((k,l)=(5,5)\) with some shore having five leaf triangles, or \((5,4)\) with all nine leaf triangles (swapping signs allowed).

* For \(5+5\), each of five leaf triangles on the full-leaf shore has at least 19 opposite contacts, of which at most six can miss the opposite anchors. Thus \(D\ge65\), yielding \(\|Z\|^2\le0\). But \(Z=\sum_T D_T+(10/3)\mathbf1\) cannot be zero because the first summand is integral.
* For \(5+4\), the four triangles on the smaller anchor shore have at least 76 neighbors counted with multiplicity in the other shore. Outside its five anchors there are six sites; each can account for at most one contact per triangle. Thus \(D\ge52\) and \(\|Z\|^2=28-14(D-52)\). At most \(D-52\) of the 24 potential contacts from those six sites to the four anchor triangles can be missing. In particular at least \(5-(D-52)\) of the five outside leaf sites see all four opposite anchors; each has exactly one contact to its own anchor and no other same-shore anchor contact. Its value in \(Z=\sum_T D_T+3\mathbf1\) is \(-2\). If \(D=52\), the five values already force norm at least \(5\cdot 4+10=30\), since this \(Z\) is integral of sum zero. If \(D=53,54\), the remaining at least four or three such sites exceed the norm \(14\) or \(0\), respectively. Larger \(D\) gives negative norm.

Hence every physical unit042 has at most eight monochromatic leaf flags, rank-free.

## Relation to the all-triangle-free 337 supply

In the rank-38 last-six face, true native unit042s have at most ten monochromatic flags by the preceding note. The literal anticomplete-triangle differences supply at least \(2\cdot 5690=11380\) flags: each of its at least 5690 ordered pairs produces both a positive and a negative marked triangle, and the partner triangle is recovered from either marked triangle and the vector. These specific flags are isolated (not leaf flags), since outside each rooted triangle its signed shore misses that triangle. They are disjoint as flags from the above leaf additions, although their **direction vectors need not be disjoint**. Additional counted isolated flags from unit native339s can be fitted the same way without double counting the flagged source.

Thus the number of actual oriented true native unit042s with at least one monochromatic triangle is at least
\[
\max\!\left(1898,\ 
\left\lceil\frac{24Q_0+36Q_{\rm adj}}8\right\rceil_{\rm even},\
\left\lceil\frac{11380+24Q_0+36Q_{\rm adj}}{10}\right\rceil_{\rm even}\right).
\]
Here the ceiling is upward to an even integer by sign symmetry. In the branch where all genuine 337s have triangle-free negative shore and 026 is absent, none of these directions can be a difference of two actual charge-\(+3\) 337s (on every triangle their centered sums lie in \([-1,1]\)). This is a true supply subtraction, not a lower bound on the number of such differences. It can be added disjointly to any of the nonunit norm-42 stock counts.
