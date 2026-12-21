# A true 337 has at most nineteen independent negative sites; its fixed-endpoint independent-shore midpoints are all simple

Zhang, Yongxian

In an SRG(99,14,1,2) let b = 1_P − 1_N be a true 337: |P| = 2, |N| = 35, and A b = −4b − 6·1. The two positive sites p, q are nonadjacent by the [established true-337 positive-pair lemma](2026-12-20-conway-135-double-profile/README.md). No rank, automorphism, negative-triangle or missing-type assumption is made here.

**Negative-site inequality.** For every subset I of N, 2|I| − e(I) ≤ 39. In particular the independence number of G[N] is at most 19.

**Proof.** Write S = N ∖ I, k = |I|, and d_P(U) = e(P,U). The site equation gives ten negative neighbors at each positive, and 2 + d_P(z) negative neighbors at each negative z, where d_P(z) is the number of positive neighbors. Thus d_P(N) = 20 and e(N) = 45. Summing the negative degrees on I and correcting the internal double count gives

    e(S) = 45 − 2k − d_P(I) + e(I),      d_P(S) = 20 − d_P(I).

Each positive's fourteen neighbors induce seven disjoint edges, since every adjacent pair has exactly one common neighbor. Among these edges at p, at least d_S(p) − 7 have both ends in S. The analogous edges at q are different: an edge cannot have two distinct common neighbors. Hence e(S) ≥ d_P(S) − 14. Substitution gives 2k − e(I) ≤ 39.

There is also an exact slack formula. Let u count the edges of G[S] whose unique triangle cap is neither positive, and v count the matching edges, over the two positive neighborhoods, that miss S altogether. In each neighborhood the number of two-ended matching edges in S equals d_S(p) − 7 plus the number missing S. Therefore

    39 − 2k + e(I) = u + v.

An independent nineteen-set forces exactly one defect across these two counts, not a proof that a nineteen-set exists.

Let \(\theta\) count the all-negative triangles and let \(n_{00}\) count the zero-zero matched edges in the two positive neighborhoods. Each such matched edge is disjoint from \(S\), so \(v\ge n_{00}\). If \(I\) is independent, each all-negative triangle has an edge in \(S\) whose cap is negative; the edges chosen for different triangles are distinct. Thus for \(\alpha=\alpha(G[N])\) we have \(2\alpha+\theta+n_{00}\le39\). For arbitrary \(I\), each all-negative triangle either has an edge in \(I\) or gives one of the counted edges of \(S\), so \(\theta\le e(I)+u\). Combining both estimates yields the necessary bound
\[
 e(I)\ge\max\left(2|I|-39+n_{00},\ 
 \left\lceil \frac{2|I|-39+\theta+n_{00}}{2}\right\rceil\right).
\]
In particular either shore of a co-positive exchange of radius \(r\) is negative in one endpoint, and its internal edge count is at least \(2r-39\). A radius-21 exchange consequently needs at least three edges on each shore, whether or not there are negative triangles.

**Physical midpoint consequence.** For an independent-shore exchange b → b + f between true 337s with the same positive pair let f = 1_A − 1_B (negative to zero on A). Its symmetric midpoint is b − L(f), with L(f) = A_G 1_A − 3·1_B − 1. The [signed-shore transform theorem](2026-12-21-independent-neutral-shore-transform-injective.md) proved that a repetition of L is possible only at r = 14. There the two inputs have the form f_ij = v_i − v_j and f_kj = v_k − v_j for three distinct indices, v_i = 1_{X_i} − 1_{Y_i}, in the three-half exceptional packet. The X_i have six and the Y_i eight sites. There are no X–X edges, each Y_i is independent, and X_i meets only its own Y_i among the Y halves. If the two exchanges are both based at this same actual b, its negative sites include X_i ∪ X_k ∪ Y_j, the union of both positive shores of the exchanges. This is an independent twenty-set, just ruled out.

Consequently, for a fixed actual 337 endpoint, **the full symmetric midpoint determines the other co-positive 337 whenever the exchanged shores are independent**, at every radius. This does not assert simplicity of the unrestricted abstract map L, uniqueness when the endpoint is not given, or uniqueness for general exchanges with internal shore edges.

## General unit charges

The same matching proof applies to an integral signed-unit field of charge \(a\), with \(m=|P|\) and \(|N|=m+11a\). Write \(I\subseteq N\), \(S=N\setminus I\). The exact analogue of the slack identity is
\[
 3m+11a(a-2)-e(P)-(2a-4)|I|+e(I)=u+v,
\]
where \(u\) counts edges of \(S\) with no positive cap, and \(v\) counts, over all positive roots, matching edges in the root's neighborhood disjoint from \(S\). Adjacent positive roots do not cause double-counting: no edge has two distinct triangle caps. In detail,
\[
 d_P(N)=(4+2a)m+2e(P),\qquad
 e(N)=2am+11a(a-2)+e(P),
\]
and the signed row at a negative gives \(e(S)=e(N)-(2a-4)|I|-d_P(I)+e(I)\). Counting the neighborhood matches yields \(e(S)-d_P(S)+7m=u+v\), which gives the stated identity. In particular a unit \(335\) has no independent negative set larger than 18, and a unit \(339\) has at most \(\lfloor(42-e(P))/2\rfloor\) independent negative sites. These last bounds refer only to signed-unit fields, not arbitrary raw fields of the same norm and charge.

