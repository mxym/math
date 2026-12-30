# Per-word blind-double and physical-square budgets with two or three positives

Zhang, Yongxian

Work at **any rank, all palettes**, in the putative (99,14,1,2) graph. Let W be an integral charge-four field, with no coordinate above 1, exactly t=2 or 3 positive sites P, and $AW=-4W-8\mathbf1$. Denote by M, I, B the sites of values −1, −2, and zero. These exhaust the remaining sites: a lower value would need signed neighbor sum at least four. Set $O=P\sqcup M$, $n=|O|$, $a=e(P)$, and let $b$ count the members of I whose neighbors all belong to B. The bounds are

| t | a | b at most | physical full squares per W at most |
|---|---:|---:|---:|
|2|0|10|22|
|2|1|8|14|
|3|0|10|22|
|3|1|8|14|
|3|2|5|5|
|3|3|2|0|

These caps count **distinct physical squares per actual field W**, not choices of four mothers or per parity word or short auxiliary receipt. Each square requires four distinct blind doubles as its four triangle leaves. The [full-square path count](https://github.com/mxym/math/commit/382829458ab00acf33e02694a9bf6592eabf46d2) bounds their squares by $\lfloor b(b-1)/4\rfloor$: each physical square has four two-edge subpaths, each closing in at most one square by codegree two; candidate subpaths are bounded by pairs of distinct blind leaves and their common-neighbor count. This applies also when the parity support is not an octad.

## Scalar accounts

Write $d_X(v)=|N(v)\cap X|$, $i=22+t-n/2$, and $\alpha=e(P,M)$. Since $A1_O=0$ modulo two, all $d_O$ are even. At a double, $d_M+2d_I=d_P$. Hence a double is blind exactly when it meets no P, and for t=2 all doubles are independent. For t=3 they form a matching: at the ends of an edge the two sets of neighbors in P both have size at least two, and must be two distinct pairs with precisely one common positive (else adjacent codegree one fails). In particular each end has exactly two positive and no negative-single neighbors. At each positive $p$, putting $k_p=d_O(p)$, the negative-double and W-zero neighbor counts are
$$
 r_p=6+d_P(p)-k_p/2,\qquad s_p=8-d_P(p)-k_p/2.
$$
These follow from the signed equation and valency. If $c_X=\sum_{v\in X}\binom{d_P(v)}2$ and $x_j$ is the count in X meeting exactly j positives, counting P-to-I incidences minus repeated hits gives the exact identity
$$
 b=22-11t/2+t(t-1)-2a-(m_0+c_M+m_3)/2-c_B-c_P-i_3.
$$
Indeed $i-b=6t+a-\alpha/2-c_I+i_3$, $\alpha=|M|-m_0+c_M-m_3$, and $\sum_X c_X=t(t-1)-a$ from codegrees. If P is a triangle then $c_P=3$, so $b\le2$ immediately.

Every blind double has two common neighbors with each p and both belong to B. A B site with j positive neighbors has at most $4+\lfloor j/2\rfloor$ I-neighbors. Thus $2b\le4s_p+\sum_{v\in B\cap N(p)}\lfloor d_P(v)/2\rfloor$. In fact subtract at least $\max(0,r_p-k_p-2h_p)$ from the right, where $h_p$ bounds the number of I-edges inside $N(p)$. Each of its $r_p$ unblind I points has its own mate in $N(p)=7K_2$; at most $k_p$ can have an O mate and at most $2h_p$ an I mate. Every remaining mate uses a B-to-unblind-I incidence, not payable to the blind sites. At t=3, an internal I-edge of $N(p)$ must use one double of each of the two distinct two-positive masks containing p, so their smaller population bounds $h_p$. A quick unrefined consequence on summing over p is $(t+2)b\le44+4t+2t^2-n-10a-2c_M-c_B-2c_P-2i_3$.

For parity define $\delta(d)=d(d-2)/2$ and $\gamma(d)=(d-2)(d-4)/2$ (both nonnegative on nonnegative even degrees). Twice counting common neighbors, and using $\sum_{v\in O}d_O(v)=2e(O)$, gives
$$
 \sum_v\delta(d_O(v))=n(n-8)-e(O),\qquad
 \sum_{v\in O}\gamma(d_O(v))+\sum_{v\notin O}\delta(d_O(v))=n(n-4)-5e(O).
$$
For $R=1_P-1_M=W+2\,1_I$, the signed quadratic form $R^t A R=2e(O)-4\alpha$. On I the signed neighbor sum of W is zero, and $W^t A W=352-4W^2$ with $W^2=88-n+4t$. Therefore
$$e(O)=2\alpha+2n-8t+4e(I).$$
A two-positive double contributes four external defect units, reduced to zero only if it is a matched endpoint; a three-positive double contributes twelve. Any B site seeing three positives adds at least four. These apply to both parity identities. Substituting the expression for $e(O)$ in the second identity leaves an extra $12e(I)$ on the lower-bound side, safe to drop. Finally the $b$ independent blind doubles supply $14b$ edges to B and their B-degrees have squared sum $14b+2b(b-1)$ by codegrees, so $(14b)^2\le|B|(14b+2b(b-1))$.

## Short exhaustive integer check

Label the positive graph by its edge count; on two or three vertices this is complete up to relabeling. Each pair has $2-[\text{edge}]$ common neighbors, some already in P. Distribute every remaining two-/three-positive contact among M,I,B using subsets of the named positives. Only counts of the M single-positive masks are free; their range is 0..14. They determine all $k_p$, hence the I/B single-positive counts via $r_p,s_p$. For each even $8\le n\le44+2t$ the sizes of M and I and the already assigned masks fix $b$. Reject negative class populations by the corresponding range checks. Keeping extra configurations with insufficient B size only weakens these necessities. At n=8 the first parity identity gives O independent and every site of degree zero or two into O. Double sites then have at most one positive neighbor unless they are two-positive matched ends; the bright I counts are $4t-8$ with two positives and $16-2t$ with one, leaving $b=10-t$ by mass and incidence (equivalently, count I-to-P and I-to-M over the independent octad, whose positive/negative sites see 6/2 I each).

For a candidate exceeding the asserted bound, apply both parity defects, the blind-pair and mate bounds, and the following two exact Gram tests. Enumerate all matchings between the two-positive I mask classes (only at t=3; distinct classes meet in one positive). For each possible set of edge multiplicities, group vertices as individual positives, the nonempty I mask classes (including the blind class), and all M. Let z be the group sizes and E the matrix of directed incidence totals: each diagonal counts internal edges twice. Positive incidences are fixed by the masks and $k_p$. The entries on I are the proposed matching multiplicities. A group of $s$ doubles with mask weight j has exactly $js-2\sum_Y E(X,Y)$ edges to M, summing Y over all I groups; this follows by summing the double-site field equation. The M diagonal is $2(e(O)-\alpha-a)$. Reject if these exceed group valency or are negative. Both
$$27\operatorname{diag}(z)+zz^t-9E,\qquad44\operatorname{diag}(z)-2zz^t+11E$$
must be positive semidefinite: they are the restrictions on group indicators of positive multiples of the graph's two nonconstant spectral projections. The checker uses integer Schur complements, dividing only by positive integer common factors. A zero-diagonal residual block is permissible only if identically zero. Nothing relies on a floating-point sign or an optimizer.

Run `python3 -B check.py` (standard library). All six excess domains are empty. These are upper bounds, not existence assertions for any equality case.
