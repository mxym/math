# Separability from spectra under a local symmetry

**Yongxian Zhang** · AI-assisted research draft. No independent review or priority claim. This note uses the [block trace bounds](en/triangular.md#1-local-marginals) and the [centered cubic comparison](cubic-center.md). Its conclusions concern a given orientation.

Consider a positive operator $Y$ on $\mathbb C^m\otimes\mathbb C^n$, $2\le m\le n$. Suppose $G$ is a compact group of pairs of local unitaries $(U,V)$ and $(U\otimes V)Y(U\otimes V)^*=Y$ for all pairs in $G$. Write $\lambda_1\ge\cdots\ge\lambda_N$ for the eigenvalues of $Y$, $N=mn$, $K=m(m-1)/2$, $J=m(m+1)/2$.

**Theorem 1.** Suppose each nonzero invariant subspace for the second representation $V$ has dimension at least $m^2$. Then $Y$ is separable provided
$$
                \sum_{i=1}^K\lambda_i
                   \le\sum_{j=N-J+1}^N\lambda_j . \tag{1}
$$
In particular this holds for every APPT operator with such a symmetry. The first representation is unrestricted. The condition includes an irreducible second representation for $n\ge m^2$.

**Theorem 2.** Suppose either local representation is irreducible, in any dimensions $2\le m\le n$. Let $Y=I+X$, $X\succeq0$. If $1\le q\le3/2$, $1/p+1/q=1$, then
$$
       \min_c\|X-cI\|_q\le\frac2{(1+3^{1-p})^{1/p}}
       \quad\Longrightarrow\quad Y\text{ is separable}, \tag{2}
$$
where the norm is Schatten and the endpoint $q=1$ has bound two.

### Averaging and the two spectral extremes of a witness

If $Y$ is entangled, average a detecting trace-one block-positive operator $W$ over $G$ with Haar probability. The result is still trace-one block-positive and gives the same negative pairing. Write $W$ for the averaged operator. Its marginal $H=\mathrm{Tr}_A W$ is positive of trace one and commutes with every $V$, and the analogous statement holds on the first side. If a local representation is irreducible its marginal is scalar. This proves Theorem 2 by [Theorem 2 of the cubic comparison](cubic-center.md#5-what-could-still-obstruct-absolute-separability).

For Theorem 1, each nonzero eigenspace of $H$ has dimension at least $m^2$, whence $\|H\|\le1/m^2$. In fact for any trace-one block-positive $W$ with second marginal $H$ having eigenvalues $h_1\ge\cdots\ge h_n$,
$$
                 -h_1 I\preceq W\preceq
                         \left(\sum_{j=1}^m h_j\right) I . \tag{3}
$$
For the lower bound take a unit vector $\psi=\sum_i s_i e_i\otimes f_i$ in Schmidt form. Average product outer products of $(\sum_i \zeta_i e_i)\otimes(\sum_j\bar\zeta_j s_j f_j)$ over independent uniform phases. This gives $\psi\psi^*$ plus diagonal terms with coefficients $s_j^2$ on $e_i\otimes f_j$ for $i\ne j$. Pairing those terms with $W$ gives at most $\sum_j s_j^2 f_j^*H f_j\le h_1$.

For the upper bound let $P$ project onto the span of the $f_j$ with $s_j>0$. Compress $W$ to $\mathbb C^m\otimes\mathrm{ran}(P)$. Its operator norm is at most its Frobenius norm, at most its trace by block positivity. This trace equals $\mathrm{Tr}(HP)\le\sum_{j=1}^m h_j$. Taking the expectation on $\psi$ proves (3).

### Majorization by one partial transpose

It suffices that $\sum_{j=1}^m h_j\le1/m$, a condition implied by the symmetry hypothesis. Then (3) gives $|\lambda_i(W)|\le1/m$. Also $\|W\|_1\le m$ by summing the individual trace norms of the $m^2$ row blocks, so the total positive mass is at most $(m+1)/2=J/m$. The sum of the $k$ largest eigenvalues of $W$ is therefore at most
$$
           \min\{k/m,\ J/m,\ 1+(N-k)/m\}.
$$
This is exactly the prefix sum for the decreasing spectrum consisting of $J$ copies of $1/m$, $N-m^2$ zeros and $K$ copies of $-1/m$. The latter is the partial transpose spectrum of a maximally entangled rank-$m$ projector, so (1) is necessary for APPT. By reverse spectral pairing and summation of the prefix inequalities,
$$
        \mathrm{Tr}(WY)\ge
        \frac1m\left(\sum_{j=N-J+1}^N\lambda_j-\sum_{i=1}^K\lambda_i\right)\ge0 .
$$
This contradicts detection and proves Theorem 1. $\square$

The same proof gives a restriction without any symmetry assumption. Any trace-one block-positive witness detecting an orientation of a spectrum satisfying (1) must have $\sum_{j=1}^m h_j>1/m$ on the larger side. An arbitrary unitary conjugate of a symmetric $Y$ need not retain its local symmetry. Thus neither theorem proves absolute separability of the spectra in its statement.
