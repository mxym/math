# Relative total variation for independently factored laws with crossing partitions

Two completely specified laws each factor into independent coordinate blocks. Their partitions may be unrelated. Exact comparison of their probabilities is easy pointwise, but the domain of outputs can be exponentially large. We give a relative approximation scheme for their total variation distance, using no joint tree decomposition. It continues to work when the true nonzero distance is exponentially small and when individual tables contain exact zeros.

## 1. Model and result

Let \(V=[d]\), with arbitrary finite coordinate alphabets \(\Omega_i\). Two supplied probability laws on \(\prod_{i\in V}\Omega_i\) are
\[
    P=\bigotimes_{B\in\mathcal P}P_B,\qquad
    Q=\bigotimes_{C\in\mathcal Q}Q_C ,
\]
where \(\mathcal P,\mathcal Q\) are individually partitions of \(V\). Each factor is an explicit finite rational probability table. A sparse table may list only its positive entries, with all unlisted values understood as zero. The two partitions need not have a common bounded-width graph decomposition, and the result is polynomial in their explicit table input size, not in the size of the full output domain.

**Theorem.** There is an FPRAS for \(d_{\rm TV}(P,Q)=\tfrac12\sum_x|P(x)-Q(x)|\). Given \(0<\varepsilon,\delta<1\), it gives a relative \(1\pm\varepsilon\) approximation except with probability \(\delta\), in bit time polynomial in the explicit input, \(1/\varepsilon\), and \(\log(1/\delta)\). It returns exact zero deterministically if \(P=Q\). The algorithm uses \(O(d\varepsilon^{-2}\log(1/\delta))\) draws from an explicitly described signed-hybrid envelope, with no inverse dependence on \(d_{\rm TV}(P,Q)\).

The result concerns distance between two supplied laws. It does not infer unknown parameters or analyze attacks or deployed schemes.

## 2. A reference law on the common refinement

Write \(\mathcal I=\{B\cap C: B\in\mathcal P,\ C\in\mathcal Q,\ B\cap C\ne\varnothing\}\), the intersections partition. For any set \(S\), let \(P_S,Q_S\) denote the corresponding marginals, even if \(S\) is not an input block. Define the readily evaluated reference law
\[
                              R=\bigotimes_{I\in\mathcal I}P_I. \tag{1}
\]
It factors both on \(\mathcal P\) and on \(\mathcal Q\). Set
\[
   b_S=d_{\rm TV}(P_S,Q_S),\quad
   T=d_{\rm TV}(P,Q),\quad
   A=\sum_{B\in\mathcal P} d_{\rm TV}(P_B,R_B)
             +\sum_{C\in\mathcal Q} d_{\rm TV}(R_C,Q_C).
\]
We show
\[
           T\ \le A\ \le
           \sum_{B\in\mathcal P}b_B+\sum_{C\in\mathcal Q}b_C
                +\sum_{I\in\mathcal I}b_I\ \le\ 3d\,T. \tag{2}
\]

Indeed, for a \(C\in\mathcal Q\), the independence over \(\mathcal P\) gives
\[
               P_C=\bigotimes_{I\in\mathcal I:I\subset C}P_I=R_C.
\]
For a \(B\in\mathcal P\), the independence over \(\mathcal Q\) gives \(Q_B=\bigotimes_{I\subset B}Q_I\). The product TV telescoping inequality therefore yields
\[
                  d_{\rm TV}(P_B,R_B)\le b_B+\sum_{I\subset B}b_I.
\]
This proves the middle inequality of (2). Each marginal distance is at most \(T\), and each partition has at most \(d\) nonempty blocks. Finally, changing the factors one at a time in the \(P\)-to-\(R\) transition over \(\mathcal P\) and in the \(R\)-to-\(Q\) transition over \(\mathcal Q\) proves the first inequality. In particular, \(A=0\) is an exact polynomial-time equality test, and disagreement is witnessed in a supplied block marginal from at least one partition.

The bridge in (1) need not be close in absolute terms to either law. What matters is that its total factor-replacement length is bounded relative to \(T\), even as \(T\) tends to zero. The same construction with the roles of the laws reversed gives a second bridge, and either can be used.

## 3. A signed envelope that avoids rare-event rejection

List the hybrids of Section 2 in order as \(M_0=P,M_1,\ldots,M_s=Q\). A step \(M_{j-1}-M_j\) replaces one local factor \(\alpha_j\) by \(\beta_j\) while holding every other factor fixed on the current partition. Denote this signed density by \(a_j(x)\); it is
\[
             a_j(x)=(\alpha_j(x_{B_j})-\beta_j(x_{B_j}))
                           \prod_{B\ne B_j}\nu_{j,B}(x_B).
\]
Thus \(\sum_j a_j=P-Q\), and define
\[
                       H(x)=\sum_j |a_j(x)|,\qquad
                       \sum_x H(x)=2A. \tag{3}
\]
The density \(H(x)/(2A)\) is particularly simple to sample. Select a step with probability \(d_{\rm TV}(\alpha_j,\beta_j)/A\), draw its designated block from the normalized absolute local difference, and draw all other blocks independently from the common factor used in that step. Neither the size of the output domain nor the smallness of \(A\) causes rejections.

Here is an explicit treatment of sparse input tables. In each hybrid step the two differing factors are \(P_B,R_B\) or \(Q_C,R_C\). In either case one factor \(u\) is a supplied table, and \(v\) is the product of known one-intersection tables. To compute \(d_{\rm TV}(u,v)\) or sample \((u-v)_+\), enumerate the support of \(u\) and query \(v\) there. To sample \((v-u)_+\) efficiently, split it into its inside-support entries, enumerable there, and \(v\) conditioned to be outside the listed support. The mass of the latter event is exactly \(1-\sum_{y\in\operatorname{supp} u}v(y)\). For an ordered prefix of the coordinates of this block, conditionally excluded mass is the sum of the \(v\)-weights of the listed completions with that prefix. The unconditioned \(v\)-prefix mass is a product of the requisite marginals of its intersection factors. Their difference gives the exact mass available for each next symbol outside the excluded support. This permits direct sequential sampling, even if the excluded set leaves only an exponentially rare remainder. The list of possible next symbols is either from the explicit alphabets or from the supports of the intersection marginals. Every marginal queried here is computed by summing a supplied factor table. Thus the sampling description does not silently enumerate the support of a potentially much larger product.

For \(X\) drawn from (3), set \(Z=|P(X)-Q(X)|/H(X)\). We have \(0\le Z\le1\), and exactly
\[
                    \mathbb E Z=T/A\ \ge\ 1/(3d)
\]
when \(T>0\). All the factors of (3) can be evaluated at a sampled point with polynomial rational bit operations. A standard multiplicative concentration bound for independent \([0,1]\) variables implies that \(O(d\varepsilon^{-2}\log(1/\delta))\) draws suffice to estimate this expectation with relative error \(\varepsilon\). Return \(A\) times their sample average.

All table products, differences, prefix masses, and categorical weights above are rational, with numerators and denominators of polynomial bit length: denominator bit lengths add over a polynomial number of factors, and all marginalizations enumerate explicit local entries. Exact weighted categorical draws can be generated by integer-rejection from a power of two no more than twice the integer total. If a worst-case bit-time formulation is desired, cap each such draw after \(O(\log(S/\delta))\) trials, where \(S\) is a deterministic polynomial bound for the number of categorical draws. The probability of any cap is at most \(\delta/2\), and the remaining error budget is assigned to concentration. This proves the stated FPRAS with no precision or support lower bound.

## 4. A family that does not admit small exact representations on a common v-tree

The common-v-tree distinction is substantive even with strictly positive tables on blocks of size at most four. Take the \(m\times m\) grid and use its edges as binary coordinates. The black vertex stars form one block partition and the white vertex stars form the other. At every star \(B\), use a mixture with weight \(1/2\) on uniform independent bits and weight \(1/2\) on a uniform choice of the two all-equal bit strings. The two law descriptions have size linear in the number \(d=2m(m-1)\) of coordinates.

For a bipartition of the edges into two parts each of size at least \(d/3\), call a grid vertex split when it is incident to both parts. Suppose fewer than \(m/10\) vertices are split. Edges of either color can touch only split vertices or vertices pure in that color. Since maximum degree is four, each pure-color set contains at least \(d/12-m/10\ge m^2/12\) vertices for \(m\ge4\). However, after removing the split vertices, there are at least \(m-|S|\) untouched rows and the same number of untouched columns, where \(S\) is the split set. Their union is connected and contains at least \(m^2-|S|^2\) vertices. Along a connected set of pure vertices every color must agree, a contradiction to there being \(m^2/12\) vertices of the other pure color. Hence there are at least \(m/10\) split vertices.

When a block splits between the two sides, its probability table viewed as a matrix has rank at least two: the rows and columns indexed by their respective all-zero and all-one patterns give a \(2\times2\) minor with entries \(b+c\) on the diagonal and \(b\) off diagonal, where \(b,c>0\). Blocks contained on one side have matrix rank one. The full law's matrix across the cut is a Kronecker product of these block matrices up to row and column permutation. Thus at least one of the two laws has ordinary matrix rank at least \(2^{m/20}\) across every balanced cut.

Any binary v-tree has a node with between \(d/3\) and \(2d/3\) descendant leaves, found by descending along a larger child until the size is at most \(2d/3\). If a smooth circuit represents one of the laws under the common structure from the cited domain-reduction model, then, after fixing the variables outside this node, the root value is a linear function of the gate values at the node. This follows along the ancestors: product gates use the node-side features only linearly, with every sibling fixed, and same-scope sums are linear. Consequently the law's matrix rank across the cut is at most the number of gate features at that region. Any exact pair of such representations on a common v-tree has size at least \(2^{m/20}=2^{\Omega(\sqrt d)}\), even though each original block presentation is small. This is an exact representation statement, not a lower bound for approximating either law or its TV distance.

## 5. Source comparison and scope

- [Feng–Guo–Jerrum–Wang](https://arxiv.org/abs/2208.00740) give a relative randomized estimator for ordinary product laws over a **common** coordinate product, using the conditioned disagreement of a product coupling. [Feng–Liu–Liu](https://arxiv.org/abs/2309.14696) give a deterministic FPTAS there and for their Markov-chain setting. Those results in particular apply when the two block partitions coincide (treat each block as one alphabet). The additional part here is an explicit bridge across two different partitions with no structural compatibility promise.
- [Total Variation Distance Meets Probabilistic Inference](https://proceedings.mlr.press/v235/bhattacharyya24a.html), Theorems 1.1–1.2, uses two Bayesian networks on the same DAG and inference on that DAG. [Total Variation Distance Estimation through Domain Reduction](https://arxiv.org/html/2609.18707v2), version 2, Section 4, supports mixtures and probabilistic circuits under a common v-tree with a tractable representation. The result here does not require inputs to share either representation or give an implementation of domain reduction; the sampled envelope is elementary and applies to arbitrary crossing independent-block partitions with supplied tables.
- [Exact total variation between ordinary product laws is already #P-complete](https://arxiv.org/abs/2405.08255). The result is relative approximation of \(d_{\rm TV}\), not a relative approximation of \(1-d_{\rm TV}\), which can independently be tiny. It says nothing about exact collision probability or about implicit factor tables without the stated marginal/evaluation access.

The verifier replays exact finite bridge, envelope, zero-detection, and sparse-prefix mass identities on artificial law pairs.
