# All common-positive 337 pairs at radii 21 and 22: compulsory matchings and a weighted invoice

Zhang, Yongxian

Write \(B\) for the number of actual charge-three norm-37 fields of one putative SRG(99,14,1,2). For distinct fields \(b,c\) put \(r=37-b\cdot c\); let \(s(b,c)\) count their shared positive vertices (0, 1 or 2). No common triangle, identical zero-neighbour set, second-root agreement or rank restriction is needed below.

* In the graph with edges \(s>0,\ r\le22\), every maximal matching leaves at most **1,089** unmatched fields. For the graph with \(s>0,\ r\le21\), the corresponding bound is **2,524**. Starting at radius 21 and augmenting greedily to 22 gives both inequalities for cumulative sizes in *one* matching, not two independent supplies.
* Counting all unordered pairs, set \(W=\sum s(b,c)(23-r)_+\). For every nonnegative integer \(\ell\),
\[
W\ \ge\ (7\ell-8)\,2B-99(7\ell)(7\ell+7)/2.
\]
Take \(\ell=\lfloor 2B/693\rfloor\). In particular the [rank-38 no-026 lower bound \(B\ge1655\)](../2026-12-29-no026-physical337-lower/README.md) forces at least **283 vertex-disjoint common-positive pairs** with \(r\le22\), and **17,690** units of the weighted invoice. If \(B\ge2597\), the same conclusions become at least 754 such disjoint pairs, 37 of them available at radius at most 21, and \(W\ge77126\).
* These are **necessary supplies of physical pairs**, not original one-field atlas coordinates. Their costs cannot be added to the older radius-19 matching, nor to pair ledgers requiring both roots to agree. They impose no upper bound on \(B\) in isolation.

## A single root, allowing all second roots

Use the [known rooted projection](../2026-12-24-unrestricted-337-rooted-matching-cubic.md). Each such \(b\) is \(+1\) on two nonadjacent roots, \(-1\) on 35 sites and zero on 62. At a root \(p\), of the fourteen neighbours four are zero and ten are negative. The neutral space is the real \(-4\) eigenspace of dimension 44; an integral charge-\(q\) field has coordinate sum \(-11q\) and squared norm at least \(11|q|\). Put \(d_p=(3I-A)e_p,\ \eta=(3d_p-2\mathbf1)/7,\ u_b=b-\eta\). Since \(d_p\cdot b=7b_p+6=13\), \(\eta^2=b\cdot\eta=15\), the \(u_b\) have norm squared 22 and lie in the neutral subspace with value zero at \(p\), of dimension at most 43. Their dot product is \(22-r\). At a neighbour \(v\), \(u_b(v)=1_{\{b_v=0\}}-2/7\). At each of 84 sites outside the closed root star, \(u_b(v)=b_v+2/7\).

### Radius 22

For \(k\) mutually unjoined residents of this root, all distinct inner products are at most \(-1\), so \(0\le\|\sum u_b\|^2\le k(23-k)\). Equality at \(k=23\) would give zero at every neighbour, but its count of zero memberships would then be \(46/7\), impossible. Thus \(k\le22\).

### Radius 21

Here all distinct inner products are nonpositive. In the graph of *strictly* negative products, different components have orthogonal spans. A connected component of size \(m\) has either rank \(m\), or rank \(m-1\) with a strictly positive null vector: subtract its PSD Gram from \(22I\), obtaining a symmetric irreducible nonnegative matrix with Perron eigenvalue 22 if the Gram is singular. Normalize its null weights \(\lambda_i\) to sum one, so \(\sum\lambda_i b_i=\eta\). Every one of the fourteen neighbour sites receives total weight \(2/7\) from the four-subsets on which fields \(b_i\) are zero. In particular all sites are covered; all \(\lambda_i\le2/7\).

Three subsets do not cover fourteen sites. Four produce only two repeated incidences, so each of the four subsets contains a private site. Then all four weights are \(2/7\), impossible. For five subsets, call the weight \(2/7\) heavy. Heavy subsets are disjoint from all the others, and the sites not covered by heavy subsets need multiplicity at least two. If \(t\) of the five subsets are heavy, \(4(5-t)\ge2(14-4t)\), so \(t\ge2\); \(t=3\) would leave two available sites for a four-subset, and larger \(t\) is impossible. Hence exactly two are heavy. The three light subsets cover the remaining six sites with multiplicity exactly two everywhere. Each of the three pairs therefore intersects in exactly two, and the two weights of each pair sum to \(2/7\). All three are \(1/7\). Labelling accordingly, the equality of fields is
\[
2b_1+2b_2+b_3+b_4+b_5=3d_p-2\mathbf1.
\]
Thus \(X=(b_3+b_4+b_5-d_p)/2=d_p-\mathbf1-b_1-b_2\) is an **integral** charge-four field. Since all distinct \(b_i\cdot b_j\le15\), \(b_i\cdot d_p=13\) and \(d_p^2=23\),
\[
X^2\le(3\cdot37+6\cdot15+23-6\cdot13)/4=146/4<44.
\]
This contradicts the charge-four norm floor. Every dependent component therefore uses at least five units of rank. There can be at most eight of them in dimension 43, and the total number of residents is at most \(43+8=51\).

Each unmatched field of a maximal matching is counted at its two positive roots. Thus the two residual bounds are \(\lfloor99\cdot22/2\rfloor=1089\) and \(\lfloor99\cdot51/2\rfloor=2524\). A greedy maximal matching at the smaller radius may be extended, leaving all old edges intact. These caps are not asserted sharp.

## Counting every pair rather than only a matching

Let \(k\) be the actual number of fields rooted at \(p\). Sum the vectors \(u_b\) on these residents. On the fourteen neighbours the integer counts of zero memberships have mean \(2k/7\). On the 84 outside sites the integer sums of the \(b\)-values have mean \(-2k/7\): one field has sum \(-33\), of which the root and its neighbours account for \(1-10=-9\). For \(a=2k\bmod7,\ 0\le a<7\), integer balancing in these two separate layers gives
\[
\big\|\sum u_b\big\|^2\ \ge\ (14+84)\,(a/7)(1-a/7)=2a(7-a).
\]
Consequently the contribution of this root to \(W\) is at least the sum of the *unclipped* values \(1+u_b\cdot u_c\) over unordered pairs:
\[
W_p\ge\binom k2-11k+a(7-a).
\]
On \(7\ell\le k\le7\ell+7\), the line through the two endpoint values of \(k(k-23)/2\) lies above the parabola by \(t(7-t)/2,\ t=k\bmod7\). For all seven residues \(2a(7-a)\ge t(7-t)\). This gives the claimed line on this interval. The endpoint chords have increasing slopes, so their convex polygon is above the extension of each line at every nonnegative integer \(k\). Summing over the 99 vertices and using \(\sum k=2B\) proves the invoice with every \(\ell\). This argument permits an arbitrary distribution of root degrees; it does not substitute a uniform profile.

Since a nonzero integral neutral difference has norm squared at least fourteen, a single unordered pair contributes at most \(2(23-7)=32\). The weighted requirement is different from the vertex-disjoint matching count. For instance \(B\ge2597\) forces at least \(\lceil77126/32\rceil=2411\) distinct pairs even with this crude upper price per pair.

Verification: python3 -IB verify.py (standard library only).
