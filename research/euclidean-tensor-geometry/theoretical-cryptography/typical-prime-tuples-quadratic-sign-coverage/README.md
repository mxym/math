# Quadratic sign coverage on typical prime tuples, without local observability

This is a local sign-coverage theorem, not a way to observe the local signs from their product modulus or a factorization result.

Fix \(h\ge1\), \(0<c<1\), and \(A>0\). Let \(X\) grow, and let \(\ell_1,\ldots,\ell_k\) be the odd primes at most \(c\log X\), with \(\log\) natural. Thus \(k\sim c\log X/\log\log X\). Let \(r\ge1\) be an integer and choose an ordered tuple of \(r\) distinct primes uniformly from \((X,2X]\). For a squarefree integer \(d\) supported on exactly \(h\) of the \(\ell_j\), its quadratic sign pattern is
\[
\left(\left(\frac d{p_1}\right),\ldots,\left(\frac d{p_r}\right)\right)\in\{\pm1\}^r .
\]

**Theorem.** There is a fixed constant \(C=C(h,c,A)>0\) such that if
\[
2^r\le \frac{\binom{k}{h}}{C\log k},
\tag{1}
\]
then, except for an \(O_{h,c,A}(k^{-A})\) fraction of these prime tuples, **each** of the \(2^r\) sign patterns is represented by at least \(\binom{k}{h}/2^{r+1}\) distinct integers \(d\) as above. The same fraction statement holds for the unordered tuples, and hence for the distinct products of these primes. The indicated multiplicity is half the mean in the uniform-sign comparison model; it is not a claim about the actual expectation for prime tuples.

In particular \(r\) can grow as \(h\log_2 k-\log_2\log k-O_{h,c,A}(1)\). By counting, a bank of exactly \(\binom{k}{h}\) products cannot realize more than that many patterns, so the stated range is within a logarithmic factor in the number of patterns, not an assertion of a sharp threshold.

When only the product \(N=\prod_i p_i\) is written, the list of squarefree products of exactly \(h\) distinct odd primes at most the binary length of \(N\) contains the list used in the theorem. It has polynomial cardinality and all its entries have magnitude polynomial in that length, for fixed \(h\); its definition does not use \(X\), \(r\), or the prime factors. This is a positive supply theorem for the local sign vectors on a stated population. It supplies no way to identify a prescribed local sign pattern from \(N\); a Jacobi symbol with denominator \(N\) gives only their product. In particular it is not a factorization algorithm, and the probability measure is not over all integers of a given length.

## 1. Transfer from prime rows to a uniform binary matrix

Put \(M_0=4\prod_{j=1}^k\ell_j\). As \(X\to\infty\), \(\log M_0=(c+o(1))\log X\) by the prime number theorem. In particular \(M_0<X\) for all sufficiently large \(X\).

For a fixed pattern \(\eta\in\{\pm1\}^k\), exactly \(2^{-k}\varphi(M_0)\) reduced classes modulo \(M_0\) have
\[
((\ell_1/p),\ldots,(\ell_k/p))=\eta .
\]
In fact after fixing \(p\bmod4\), quadratic reciprocity turns each coordinate into the choice of one of the two equal classes of signs for \((p/\ell_j)\). The choices are independent across the pairwise coprime \(\ell_j\) by the Chinese remainder theorem. Counting both reduced classes modulo \(4\) gives the stated proportion. All primes in \((X,2X]\) are coprime to \(M_0\).

The interval form of the Brun–Titchmarsh bound gives at most \(2X/(\varphi(M_0)\log(X/M_0))\) primes of the box in any reduced class. Dividing the resulting bound for a pattern by \(\pi(2X)-\pi(X)\sim X/\log X\), a random prime row in this box has each pattern with probability at most \(C_c\,2^{-k}\) for an absolute-in-\(X\) constant \(C_c\) depending only on \(c\).

Temporarily choose \(r\) primes independently, allowing repetition, and make their \(r\) rows into a binary matrix, writing a minus sign as \(1\). The probability of any matrix is at most \(C_c^r\) times its probability for independent uniform binary rows. Thus for any event involving the matrix, its probability is at most \(C_c^r\) times the probability in the fully uniform matrix model. Finally condition on distinct primes. The repetition probability is at most \(\binom r2/(\pi(2X)-\pi(X))\), which is \(o(1)\) uniformly here because (1) implies \(r=O_h(\log k)\). This conditioning costs a factor of at most two for large \(X\).

## 2. Fixed-size subset sums in the uniform model

For a uniform binary \(r\times k\) matrix, write the independent uniform columns as \(U_1,\ldots,U_k\in G=\mathbb F_2^r\). A prescribed sign pattern corresponds to \(v\in G\). Its number of representations is
\[
Z_v=\sum_{I\subseteq[k],\,|I|=h}{\bf1}\!\left\{\sum_{i\in I} U_i=v\right\}.
\]
Let \(B=\binom{k}{h}\), \(Q=|G|=2^r\), and \(\mu=B/Q\). Each indicator has probability \(Q^{-1}\). For distinct \(h\)-sets \(I,J\), their incidence vectors are distinct and nonzero, hence linearly independent over \(\mathbb F_2\). Therefore the two corresponding sums are jointly uniform on \(G^2\), including when \(I,J\) intersect. This only yields pairwise independence; it does not justify treating all sums as independent.

The adjacency relation \(I\sim J\) if \(I\ne J\) and \(I\cap J\ne\varnothing\) is a dependency graph. Any two sets of indexed indicators with no edge between them depend on disjoint subsets of the independent columns. Its maximum degree \(D_*\) satisfies \(D_*\le h\binom{k-1}{h-1}=h^2 B/k\).

Choose a constant \(b>0\) below and assume \(\mu\ge2b\log k\). Thin the indicators independently with retention probability \(\theta=b\log k/\mu\le1/2\), independently of the columns, and let \(Y_v\) count retained hits. The same dependency graph applies, and every marginal is now \(\theta/Q=b\log k/B\). For any distinct indices the joint probability is \((\theta/Q)^2\), by the pairwise independence above and independent thinning. The mean is \(\lambda=b\log k\), and the Janson–Suen parameters satisfy
\[
\Delta:=\tfrac12\sum_I\sum_{J\sim I}\mathbb E[I_I'I_J']
\le \tfrac12 B D_*(\theta/Q)^2=O_{h,b}((\log k)^2/k),\qquad
\delta:=\max_I\sum_{J\sim I}\mathbb E[I_J']
\le D_*\theta/Q=O_{h,b}(\log k/k).
\]
Here \(I'_I\) denotes the thinned indicator. Janson's form of Suen's inequality for Bernoulli variables with a dependency graph gives
\[
\Pr(Y_v=0)\le\exp(-\lambda+\Delta e^{2\delta})
=\exp(-b\log k+o(1)).
\]
Conditional on the original columns, the probability of no retained hit is \((1-\theta)^{Z_v}\). In particular if \(Z_v\le\mu/2\), this probability is at least \((1-\theta)^{\mu/2}\). Since \(-\log(1-\theta)\le2(\log 2)\theta\) for \(0\le\theta\le1/2\),
\[
\Pr(Z_v\le\mu/2)\le\exp\bigl(-(1-\log2)b\log k+o(1)\bigr).
\tag{2}
\]
The error in (2) depends only on the fixed \(h,b\) and is uniform in \(r\) and \(v\) in the allowed range.

Union bound over \(Q\le k^h\) target vectors, transfer at cost \(C_c^r\le k^{h\log_2 C_c}\), and condition on distinct primes at cost two. Taking
\[
b(1-\log 2)> A+h(1+\log_2 C_c)+1,\qquad C=2b
\]
establishes the theorem. Distinct \(h\)-sets give distinct positive integers \(d\) by unique factorization; multiplicativity of the Legendre symbol in its numerator gives exactly the subset-sum rule above.

## Scope and prior work

- [Montgomery and Vaughan, *The large sieve*, Mathematika 20 (1973)](https://doi.org/10.1112/S0025579300004708), Theorem 2, equation (1.10), gives the interval bound. [Janson, *New versions of Suen's correlation inequality*](https://www2.math.uu.se/~svantejs/papers/sj121.pdf), supplies the dependent-indicator inequality; see also [Janson, *On concentration of probability*, Theorem 6, equation (9)](https://www2.math.uu.se/~svantejs/papers/sj126.pdf#page=4) for this precise form. The indicators here need not be increasing events.
- [Xiaoyu Li, *The VC-dimension of quadratic residues: beyond the constant 1/2*](https://hexagonmath.org/2611.01475v1), Theorem 1.2, studies a dual varying-modulus family with selectable prime witness moduli and conditional VC dimension. The present direction chooses several large prime moduli together, addresses all coordinates without passing to a shattered subset, and restricts witnesses to products of a fixed number of much smaller primes.
- [Basak, Berndt and Zaharescu, *Distributions associated with small quadratic non-residues and their partitions*](https://doi.org/10.4153/S0008414X26102296) treats distributions of small nonresidues and fixed-character twists in different averaging and size regimes. The counting above concerns saturation of every joint sign vector across a growing random tuple.
- [Godbole, Lim, Lyzinski and Triantafillou, *Sharp threshold asymptotics for the emergence of additive bases*](https://arxiv.org/abs/1110.1745), and the literature on random linear codes and covering radii, are related to the uniform comparison in section 2. The arithmetic assertion here is the transfer to small quadratic patterns of uniformly chosen large prime tuples. No assertion of novelty for the independent-matrix method or of a sharp coupon threshold is needed.
