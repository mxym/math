# The equality-rank exponent for induced cycles in unitary Cayley graphs

Let \(X_N\) be the simple graph on \(\mathbb Z/N\) joining \(x,y\) when \(\gcd(x-y,N)=1\). For \(k\ge5\), let \(D_k(N)\) be the probability that \(k\) independent uniform residues, assigned to the labeled vertices of the cycle \(C_k\), give an induced embedding into \(X_N\). In particular, the number of unlabeled induced copies is \(N^kD_k(N)/(2k)\).

Let \(w_r(k)\) be the minimum cost of \(r\) partitions \(\mathcal P_1,\dots,\mathcal P_r\) of the vertex set of \(C_k\) subject to the following properties: each cycle edge is separated in every partition, and each nonedge is placed in a common block by at least one partition. A partition \(\mathcal P_i\) costs \(k-|\mathcal P_i|=\sum_{B\in\mathcal P_i}(|B|-1)\); the sum of these costs is the objective. Put \(w_r(k)=+\infty\) if no such tuple of partitions exists.

**Theorem.** There is an absolute \(C\) such that
\[
 w_r(k)\ \ge\ \frac{k}{2}\log_2 k-O(k\log_2\log_2 k)
\]
for every \(r\) and \(k\ge5\). If \(r\ge\lceil \log_2 k+\tfrac52\log_2\log_2 k+C\rceil\), then
\[
 w_r(k)\ =\ \frac{k}{2}\log_2 k+O(k\log_2\log_2 k).
\]
In the second assertion the upper bound uses Ning's existing theorem on the number of cliques needed to cover the edges of \(\overline{C_k}\). The lower bound concerns the sum of the collision ranks, not the number of cliques or of partitions.

For the arithmetic interpretation, fix \(k,r\) with \(w_r(k)<\infty\) and write \(N=\prod_{i=1}^r p_i^{e_i}\) for distinct primes \(p_i\). In a family in which \(P\to\infty\) and \(p_i/P\to\lambda_i\in(0,\infty)\),
\[
 D_k(N) \sim P^{-w_r(k)}
 \sum_{\mathcal P:\, \sum_i(k-|\mathcal P_i|)=w_r(k)}
 \prod_{i=1}^r \lambda_i^{\,|\mathcal P_i|-k},
\]
where the sum is over feasible tuples of partitions. If \(w_r(k)=\infty\), then \(D_k(N)=0\). This asymptotic fixes \(k,r\) before taking the large-prime limit; the theorem about \(w_r(k)\) is a separate, uniform combinatorial bound. No density approximation uniform in growing \(k,r\) or computational claim about \(N\) is made.

## 1. The positive expansion

Under the Chinese remainder theorem, the \(k\) residues modulo each \(p_i\) are independent uniform symbols, and these experiments are independent for different primes. Equality among symbols at prime \(p_i\) gives a partition with probability \((p_i)_{|\mathcal P_i|}/p_i^k\), with \((p)_a=0\) if \(a>p\) and \((p)_a=p(p-1)\cdots(p-a+1)\) otherwise. Two vertices are adjacent if and only if their symbols are different at every prime. The feasibility conditions thus impose exactly the cycle adjacencies. They also imply the embedding is injective even after reduction modulo \(\operatorname{rad}(N)\): if two symbols agree at every prime, the corresponding nonadjacent vertices have identical open neighborhoods in the cycle, which is impossible for \(k\ge5\). Therefore the exact probability is
\[
 D_k(N)=\sum_{\mathcal P\ {\rm feasible}}
            \prod_{i=1}^r \frac{(p_i)_{|\mathcal P_i|}}{p_i^k}.
\]
In particular it does not depend on the positive exponents \(e_i\). For fixed \(k,r\) this is a finite nonnegative expansion. The least total exponent of \(P^{-1}\) is the minimum cost; only its minimizing partitions contribute to the stated asymptotic. The distinction between \(C_4\) and \(C_k\), \(k\ge5\), is essential for injectivity.

## 2. A weighted lower bound, without a restriction on \(r\)

Consider any feasible tuple and write \(W=\sum_B(|B|-1)\), where the blocks are indexed by partition and repetitions are allowed. Each nonsingleton block is a clique of \(\overline{C_k}\). If \(W\ge k\log_2 k\) the desired bound holds, so assume \(W< k\log_2 k\). Call a block large if \(|B|>L\), where \(L=\lceil\log_2 k\rceil\). The other blocks contain at most \(LW/2=O(k(\log k)^2)\) pairs in total, counting multiplicity, because \(\binom b2=b(b-1)/2\le L(b-1)/2\) for \(b\le L\).

Match consecutive cycle vertices into \(m=\lfloor k/2\rfloor\) disjoint adjacent pairs. On these \(m\) pairs form an auxiliary graph by joining two if some two of their cross endpoints either are adjacent in \(C_k\) or occur together in no large block. A cross nonedge in no large block must occur together in a small block, by feasibility. An endpoint pair determines at most one auxiliary edge, so the auxiliary graph has \(O(k(\log k)^2)\) edges in total, including at most \(k\) charges from cycle edges. Delete the auxiliary vertices of degree greater than \(\lceil(\log_2 k)^3\rceil\), removing \(O(k/\log k)\) pair vertices. The graph that remains has \(m'=k/2-O(k/\log k)\) vertices and a proper coloring with \(q=O((\log k)^3)\) colors.

For each original vertex \(v\), let \(A_v\) be the set of labels of the large blocks containing it. In one color class, write the surviving adjacent pairs as \((x_i,y_i)\) for \(1\le i\le h\). Then \(A_{x_i}\cap A_{y_i}=\varnothing\), and \(A_{x_i}\cap A_{y_j}\ne\varnothing\) for \(i\ne j\). Bollobás's set-pairs inequality implies
\[
 \sum_{i=1}^h 2^{-\ell_i}\le
 \sum_{i=1}^h \binom{\ell_i}{|A_{x_i}|}^{-1}\le1,
 \qquad \ell_i=|A_{x_i}|+|A_{y_i}|.
\]
For completeness, the events that every element of \(A_{x_i}\) precedes every element of \(A_{y_i}\) in a uniform ordering of the label universe have the displayed binomial probabilities and are pairwise disjoint. To see disjointness, use one witness in each of \(A_{x_i}\cap A_{y_j}\) and \(A_{x_j}\cap A_{y_i}\): the ordering requirements force the witnesses in opposite orders. This also covers empty sets when a color class has only one pair. Convexity of \(2^{-t}\) yields \(\sum_i \ell_i\ge h\log_2 h\). If the color classes have sizes \(h_j\), summing their costs and applying convexity of \(t\log_2 t\) (with \(0\log_2 0=0\)) gives
\[
 \sum_v |A_v|\ \ge\ \sum_j h_j\log_2 h_j
 \ \ge\ m'\log_2(m'/q)
 \ \ge\ \tfrac{k}{2}\log_2 k-O(k\log_2\log_2 k).
\]
Every large block contributes \(|B|-1\ge(1-1/L)|B|\) to the original cost. Consequently \(W\ge(1-1/L)\sum_v|A_v|\), proving the lower bound with an absolute error. The large-block truncation is needed here: the unweighted membership bound alone cannot replace \(|B|-1\) by \(|B|\) with a negligible loss for unrestricted \(r\).

## 3. Upper bound and prior work

Ning's [*Kohayakawa's conjecture and clique coverings of complements of paths and cycles*](https://arxiv.org/abs/2608.11132), Theorem 1.4 and its first proof, gives an edge clique cover of \(\overline{C_k}\) with at most \(\log_2 k+\frac52\log_2\log_2 k+O(1)\) cliques. For each clique use one partition with that clique as its only nonsingleton block; pad with all-singleton partitions. A clique has size at most \(\lfloor k/2\rfloor\), so this gives \(W\le (k/2)\log_2 k+O(k\log\log k)\). This upper estimate is a consequence of Ning's unweighted bound, not a new bound on the number of cliques.

Fuchs and Sinz, [*Longest induced cycles in circulant graphs*](https://arxiv.org/abs/math/0410308), Proposition 2.4 and Theorem 2.10, provide the residue representation and control existence and longest length, including the failure of injectivity for short cycles. Berrizbeitia and Giudici, [*On cycles in the sequence of unitary Cayley graphs*](https://doi.org/10.1016/j.disc.2003.11.013), study cycle counts and cite their earlier decomposition into linear combinations of multiplicative arithmetic functions. The positive expansion here is used to read an exponent without cancellations, not to claim the first counting formula. Davoodi, Javadi and Omoomi, [*Sigma clique covering of graphs*](https://arxiv.org/abs/1503.02380), Theorem 6, prove a closely related Bollobás lower bound for cocktail-party graphs (complements of matchings) with membership cost \(|B|\). The lower bound above is for cycle complements and uses \(|B|-1\); it handles an arbitrary number of partitions by discarding unreliable small-block witnesses and restoring the set-pairs condition in low-color classes.

For finite checks, 27 direct graph counts, including prime-power blowups, agreed with the positive partition expansion. Exhaustion of finite partition patterns gave minima \(5,7,11,13\) at \(k=5,6,7,8\) once \(r\) is sufficiently large; the examples require respectively at least \(3,2,4,3\) partitions. Independent unrestricted clique-cover cost checks gave \(5,7,11,13,16,19\) for \(k=5,\ldots,10\). These checks are not used in the asymptotic results.
