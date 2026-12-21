# The complementary common-hat fork transports to unit 234

Zhang, Yongxian

Assume no true unit \(026\), either graph-wide or in a fixed maximal extension. Write \(D=3I-A\), \(D_S=D1_S\), and take a true \(337\) \(b\) with positives \(p,q\), common negatives \(H\), and exclusive zero links \(L,R\). Let \(K=H\sqcup L\sqcup R\) be the companion positive set. A **fork** here is a whole \(K\)-component \(z-h-u\), with \(z\in L,h\in H,u\in R\). The leaves have exactly two common neighbors; denote the one other than \(h\) by \(s\). This \(s\) misses \(p,q\): if it met \(p\), for instance, it and \(h\) would both cap the physical edge \(p z\), impossible. The case of a zero \(s\) is the [productive fork](2026-12-21-337-productive-fork-and-leaf-joint.md); in this note take the complementary case \(b(s)=-1\).

## Exact correspondence

Let \(V=\{p,q,h,z,u\}\). Its six edges are the two triangles \(p h z\), \(q h u\); there are no other edges by the root-link matching at \(h\). Its old label sum is 1. Then
\[
 w=D_V-b,\qquad
 \|D_V\|^2=21\cdot5+2\cdot5^2-14\cdot6=71,\qquad
 b\cdot D_V=7+2\cdot3\cdot5=37.
\]
Thus \(w\) has charge two and norm \(71+37-74=34\). At \(z,u\) it is \(+1\); at \(p,q,h\) it is zero; at \(s\) it is \(-1\), since \(s\) meets precisely the two leaves in \(V\). It is unit everywhere:

* An old near zero exterior to \(V\) sees exactly one root, and misses \(h,z,u\) since their old \(K\)-component is whole. An old far zero cannot see both \(h\) and a leaf (that edge already has its root cap), or both leaves (their only exterior common neighbor is the old negative \(s\)). Thus an exterior old zero meets at most one point of \(V\).
* The other common negative sees the two roots and misses all three of the old fork sites. A private near negative sees one root and cannot see two fork sites: the leaf-pair's only exterior common neighbor is far, and a consecutive pair in the fork already has its root cap. A far negative sees at most two of the three fork sites, for the same cap reason. Thus an exterior old negative meets at most two sites of \(V\).

Since \(w(x)=-b(x)-d_V(x)\) outside \(V\), these statements leave only signed units.

In reverse take a unit \(234\) \(w\), a nonadjacent unordered positive pair \(z,u\) with a common zero \(h\) and a common negative \(s\), and suppose that the physical caps \(p,q\) of \(h z,h u\) respectively are zero. In the matching induced by \(N(h)\), the two edges of that link are \(z p\) and \(u q\). In particular \(p,q\) are distinct and different from \(z,u\), and there are no edges between these two link edges. Thus \(V\) has exactly the same six edges as above. Its \(w\)-label sum is 2, so \(w\cdot D_V=14+2\cdot2\cdot5=34\), and \(b=D_V-w\) has charge three and norm \(71+34-68=37\). It is automatically true \(337\), with \(p,q\) positive, \(h\) common negative, and \(z,u\) exclusive zeros. The common negative \(s\) of \(z,u\) cannot see \(h,p,q\), since any such edge would supply a second common neighbor on one of the triangle edges \(hz,hu,pz,qu\). Consequently \(s\) is far negative in \(b\).

The fork is a whole companion component: \(h\)'s two root-link mates are already the leaves. If an exterior old near zero of \(b\) also met a leaf, then it would have at least two \(V\)-contacts (its root and that leaf), and hence value at most \(-2\) in \(w\). The other common negative already meets both roots, and a further leaf contact would likewise give value at most \(-2\). These exhaust the other companion sites. The assignments are inverse with the indicated unordered positive pair as the target mark.

## Price and interaction with productive flags

Let \(I_{234}\) be the count of the just-defined marked unit \(234\) positive pairs, \(F_{\rm prod}\) the productive-fork count, \(B\) the true \(337\) count, and \(L_{\rm prod}\) the productive-leaf count, in the same field convention. The correspondence gives exactly
\[
 \sum_b \#\{\text{whole }H\text{-centered }L\!-\!H\!-\!R
                    \text{ components}\}=F_{\rm prod}+I_{234}.
\]
Thus this total plus \(L_{\rm prod}\) is at most \(B+I_{234}\). In particular any field with two such components has an unproductive one.

If unit \(121\) is also absent, every true \(234\) has an independent positive shore (see the [unit \(234\) profile grouping](2026-12-21-135-raw-positive-edge-budget.md)). There is a stronger pointwise price than the ten available zero common-neighbor slots. If \(r(w)\) is its marked-pair count and \(\theta(w)\) its number of negative triangles, then
\[
                         r(w)+\theta(w)\le6 .
\]
Indeed, in any one target flag each positive outside \(V\) misses \(V\), or \(D_V-w\) would give a negative double there. Thus its common zero \(h\) sees exactly two positives, and its two zero mates \(p,q\) each see exactly one positive. The center therefore identifies its flag. A zero mate also cannot be used as a mate of a different flag: its unique positive, and its partner in that positive's link, determine the center. In particular each flag consumes two distinct triangles of type one-positive/two-zero, with no reuse.

Each of the six positives has eight negative and six zero neighbors; comparing matched-pair counts in its link shows that the number of negative edges capped by a positive equals six plus the total number of one-positive/two-zero triangles. This is at least \(6+2r(w)\). At each distinct center \(h\), the two positives are paired in the link with its two zero mates. The remaining link vertices are six negatives and four zeros, so there is at least one negative-negative pair capped at \(h\). These give another \(r(w)\) negative edges. The \(3\theta(w)\) edges of negative triangles have negative caps, distinct from all the preceding edges. Since the negative shore has only 24 edges,
\[
                 6+2r(w)+r(w)+3\theta(w)\le24 .
\]
Consequently \(I_{234}\le6U234-T_0\), with \(T_0=\sum_w\theta(w)\) over all true \(234\) in this two-absence branch.

For clarity, let \(j(b)\) count the hats of \(b\) having degree two in its ten-site companion \(K\). Each such hat is either the center of a fork or internal to a four-site component; these cover all possibilities because there is no same-wing pair around a hat and the components have order at most four. A four-path has at most one interior hat: the two interior sites are adjacent whereas the hats are nonadjacent. In fact, if an interior site is a hat, the other hat cannot occur on its path, since the hats cannot share a neighbor in \(K\) (their two common neighbors are already \(p,q\)). The established productive-leaf linkage counts the latter exactly by \(L_{\rm prod}\) over the population. Hence
\[
 \sum_b j(b)=F_{\rm prod}+I_{234}+L_{\rm prod}
           \le B+I_{234}\le B+6U234-T_0 .
\]
Here the first inequality is the productive leaf/fork exclusion. No positive lower bound on this sum follows from the bookkeeping alone.

### Consequence for the raw-135 three-station price

In the same two-absence branch, use the notation of the [weighted raw-135 edge budget](2026-12-21-135-grouped-337-positive-edge-budget.md). Let \(a(b)\) count the edges from the common negative hats to private near negatives, and let \(\gamma(b)=e(L,R)\). Each hat has two root-link mates, so \(a(b)+j(b)\ge2\): a hat with no private near-negative mate has \(K\)-degree two and pays one in \(j\); every other hat pays at least one in \(a\). Therefore \(I_{234}+\sum_b a(b)\ge B\).

The true-\(234\) T3 term in that budget is its one-positive/two-zero triangle count. The same 24-edge ledger bounds it, over the unit \(234\)s, by \(18U234-3T_0-I_{234}\). Substituting this into the previously proved T3 bound and eliminating \(I_{234}+\sum a\) yields the raw chart row
\[
 E_{D,3}\le18W234-16B-3T_0-\sum_b\gamma(b).
\]
The T2 row stays unchanged, so their sum is \(E_D\le38W234-28B-3T_0-\sum_b\gamma(b)\) in this two-absence branch. The exact normalization and the negative-triangle atom \(231\,\mathrm{atom3873}\) are as in the cited budget. This is a necessary population inequality, not an exclusion of a support.

## A restriction on disjoint marked pairs of one unit 234

Two flags whose respective five-site sets \(V_1,V_2\) are vertex-disjoint cannot have adjacent common zeros \(h_1,h_2\). To check, let \(b_i=D_{V_i}-w\). Each \(b_i\) is true \(337\), and \(w\cdot b_i=0\) by the costs \(71,34,37\). No cross edge \(V_1\)–\(V_2\) can meet one of the four marked \(w\)-positives: such an exterior positive would become at most \(-2\) in the other \(b_i\). Put \(k=e(V_1,V_2)\), let \(X=\{p_1,q_1,p_2,q_2\}\), let \(e_X=e(X)\), and let \(m_X\) count incidences with \(X\) of the \(k\) cross edges, with multiplicity two for edges in \(X\). If \(\varepsilon=[h_1\sim h_2]\), then \(k+e_X-m_X=\varepsilon\).

The difference \(b_1-b_2\) has squared norm \(42+14k\), from \(D^2=7D+2J\). Thus the field \(v=w+b_1+b_2+\mathbf1\) has charge \(-1\) and norm \(63-14k\), and \(\sum_X v=8-m_X\). Define \(y=v-D_X-\mathbf1\), of charge four. Its norm is
\[
 (63-14k)+(116-14e_X)-2(48-7m_X)-11
   =72-14\varepsilon.
\]
The final \(-11\) is the constant fold from coordinate sum \(55\) to \(-44\). On each \(x\in X\) the final value is
\(-2-d_{\{h_1,h_2\}}^{\rm cross}(x)\), where the last term only counts the opposite flag's center; hence it is at most \(-2\). On each of the four marked \(w\)-positives the value is \(+1\): its value in \(v\) is 1, it meets its corresponding mate in \(X\), and it misses the other three \(X\)-sites. These eight entries consume at least 16 in \(\sum y(y+1)\), while \(\varepsilon=1\) would leave \(58-44=14\). Therefore \(\varepsilon=0\). This is a local compatibility statement on disjoint flags, not on arbitrary overlapping ones.

