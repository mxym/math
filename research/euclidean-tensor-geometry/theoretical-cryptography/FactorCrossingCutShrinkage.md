# What happens when Schmidt cuts cross

The compatible cuts in the [tree-cut simulation theorem](FactorTreeSchmidtTailProjection.md) do not increase each other's ranks under singular-value shrinkage. This can fail maximally on crossing cuts, even at a fixed threshold with a large spectral margin. However the **approximate** opposite-cut rank still has a dimension-free bound. The two results concern the same spectral operation and separate exact rank from the rank needed at nonzero error.

Use four parties \(A,B,C,D\), with a tensor viewed as a matrix \(M:CD\to AB\). The other flattening, with rows \(AC\) and columns \(BD\), has rank \(r\) if and only if \(M\) is a sum of \(r\) products \(A_j\otimes B_j\), in which \(A_j:C\to A\) and \(B_j:D\to B\). We call this the crossing rank. All errors below are Frobenius, equivalently the norm of the tensor as a vector. Assume \(\|M\|_F\le1\).

Let \(\Phi(M)=S_\tau(P_C(M))\), nuclear-ball metric projection of radius \(C>0\) followed by singular-value soft threshold at \(0<\tau\le1\). Plain soft threshold is the case where the projection is inactive. For each input the combined operation is a single soft threshold at \(\theta=\lambda_C+\tau\ge\tau\), where \(\lambda_C\ge0\) is the scalar simplex threshold from its nuclear projection; invoke unitary invariance of the two maps as in the tree-cut note. Singular vectors are unchanged.

## Exact crossing rank: two to maximum at threshold one half

For every integer \(m\ge2\), all four parties may have dimension \(m\). There is a rational Frobenius-unit \(M\) of crossing rank exactly two such that for every \(C\ge1\) and \(\tau=1/2\), the primary output rank is one and the crossing rank of \(\Phi(M)\) is exactly \(m^2\), the maximum possible. The same is true for plain soft threshold. In contrast input crossing rank one gives output crossing rank at most \(1/\tau^2\), so two is the smallest input rank permitting unbounded exact amplification at any fixed positive threshold.

For the construction let \(X\) be the symmetric adjacency of the path \(0,\ldots,m-1\), and \(P=|0\rangle\!\langle0|\). Define
\[
 M=c\,P\otimes P+\beta X\otimes X,\qquad
 c=\frac{99}{101},\quad s=\frac{20}{101},\quad
 \beta=\frac{s}{2(m-1)} .
\]
It has crossing rank exactly two by linear independence of \(P\) and \(X\) on each factor. The two summands are orthogonal in Frobenius inner product, \(\|X\|_F^2=2(m-1)\), and \(c^2+s^2=1\), giving the claimed normalization. Also \(\|\beta X\otimes X\|_{\rm op}\le4\beta\le40/101\), since the path has operator norm at most two. The largest eigenvalue \(\lambda\) is at least \(c\), using the Rayleigh quotient of \(|00\rangle\); every other eigenvalue lies in \([-40/101,40/101]\) by the min-max principle for the rank-one positive perturbation. Thus this eigenvalue is simple and is also the largest singular value. At a simplex threshold of \(\sigma_2(M)\), the sum of surviving singular values is already at most \(\sigma_1(M)\le1\), so for \(C\ge1\), \(\lambda_C\le\sigma_2(M)\). The top singular value remains at least \(59/101>1/2\) after nuclear projection and all others remain under \(1/2\). The final output is a positive scalar multiple of \(|v\rangle\!\langle v|\) for the real unit top eigenvector \(v\).

The sign of \(v\) can be chosen so \(a=c\langle00|v\rangle>0\); zero overlap would make \(v\) an eigenvector of the perturbation alone, contradicting the norm bound. Since \(\lambda>\|\beta X\otimes X\|_{\rm op}\), the exact resolvent expansion gives
\[
 v=\frac a\lambda\sum_{k\ge0}(\beta/\lambda)^k (X^k|0\rangle)\otimes (X^k|0\rangle).
\]
As a coefficient matrix on \(A|B\), this is a positive sum of rank-one matrices. The first \(m\) vectors \(X^k|0\rangle\) are independent: its coordinate \(k\) is one (the unique increasing path), and every coordinate larger than \(k\) is zero. Thus the coefficient matrix \(V\) of \(v\) is positive definite and has rank \(m\). The \(AC|BD\) flattening of \(|v\rangle\!\langle v|\) is \(V\otimes V\) in the corresponding ordered bases, of rank \(m^2\). Taking \(m\) a power of two realizes an exponential exact rank jump in the number of qubits.

For input crossing rank one, write \(M=A_1\otimes B_1\) and use the product of ordinary singular decompositions of the factors. Each singular component itself has crossing rank one. Any nonzero output component used an input singular value \(>\tau\); there are at most \(1/\tau^2\) such values by \(\|M\|_F\le1\). This proves the minimal-rank distinction. Degeneracies do not affect the argument since the spectral map has the same value on equal singular values.

## Approximate crossing rank: logarithmic degree at fixed threshold, no spectral margin

For arbitrary crossing rank \(r\ge1\), \(0<\epsilon<1/2\) and \(0<\tau\le1\), the output of \(\Phi\) has a tensor approximation with Frobenius error at most \(\epsilon\) and crossing rank at most
\[
 (L+1)r^{2L+1},\quad L=O\!\left(\tau^{-10}\log\frac{2}{\tau\epsilon}\right).
 \tag{1}
\]
In particular for fixed \(r,\tau\) its required approximate rank is polynomial in \(1/\epsilon\), independent of party dimensions. This statement does **not** assume a gap at the effective threshold, and does not give a dimension-independent bit algorithm for locating the input's singular values.

Write \(x_j=\sigma_j(M)^2\). If \(\theta\ge1\), the output is zero. Otherwise
\[
 \Phi(M)= M f(M^\dagger M),\qquad
 f(x)=\begin{cases}(1-\theta/\sqrt x)_+,&x>0,\\0,&x=0.\end{cases}
\]
The function is bounded by one and Lipschitz on \([0,1]\) with constant \(L_f\le1/(2\tau^2)\). We seek a degree-\(L\) polynomial approximating it only on the **actual** spectrum, to uniform accuracy \(\epsilon\).

Put \(K=\lfloor4/\tau^2\rfloor\). There are at most \(K\) eigenvalues with \(x_j\ge\tau^2/4\), counting multiplicity, because their sum is at most one. Inside \([\tau^2/4,\tau^2/2]\) there is therefore an open interval of length at least \(\tau^2/[4(K+1)]\) with no eigenvalues. Its midpoint \(b\) divides the spectrum into a low and a high part at distance at least \(\Delta=\tau^2/[8(K+1)]\) from \(b\). The low part has \(f=0\); the high part has at most \(K\) distinct points. This separation is artificially chosen **well below** the kink at \(\theta^2\), and no numerical separation within the high set is assumed.

A bounded Lipschitz \(f\) has Bernstein polynomial
\[
 g_N(x)=\sum_{j=0}^{N} f(j/N){N\choose j}x^j(1-x)^{N-j}.
\]
It approximates \(f\) to \(L_f/(2\sqrt N)\) by the binomial variance, and its \(i\)-th derivative is bounded by \((2N)^i\): differentiation gives the \(i\)-th finite differences of the sampled values, of magnitude at most \(2^i\), multiplied by the falling factorial and binomial weights. Choose \(N=O(\tau^{-4}\epsilon^{-2})\) large enough for error \(\epsilon/4\), and interpolate **this smoothed polynomial** at the distinct high eigenvalues by a polynomial \(q\) of degree at most \(K-1\). If there are no high eigenvalues, choose zero. In Newton form each divided difference is bounded by the appropriate derivative divided by its factorial (the usual iterated mean-value formula), so
\[
 \sup_{[0,1]}|q|\le A_0=K(2N+1)^K .
\]
There is no inverse minimum spacing in this bound. The high eigenvalues can be arbitrarily close or lie on opposite sides of the kink. The large degree \(N\) is used only to control the interpolant, not used as the degree applied to \(M^\dagger M\).

To suppress the interpolant on the low spectrum, multiply \(q\) by the majority polynomial on \(p=(1+x-b)/2\), namely \(\Pr(\mathrm{Bin}(\ell,p)>\ell/2)\) for odd integer \(\ell\). Here \(p\in[0,1]\). Hoeffding's inequality gives error at most \(\exp(-\ell\Delta^2/2)\) from zero on the low set and from one on the high set. Choose \(\ell=O(\Delta^{-2}\log(4A_0/\epsilon))\); then the product polynomial \(g\) approximates \(f\) to \(\epsilon\) at every eigenvalue. The total degree satisfies (1) because \(K=O(\tau^{-2})\), \(\Delta^{-2}=O(\tau^{-8})\), and \(\log A_0=O(K\log(2/(\tau\epsilon)))\).

Set \(\widetilde M=M g(M^\dagger M)\). The error is at most \(\epsilon\|M\|_F\le\epsilon\) by taking the uniform spectral error before the final multiplication by \(M\). An *unweighted* uniform approximation to the shrunk singular values would not yield this dimension-free Frobenius conclusion. Finally crossing ranks multiply under composition of product operators and add under summation. In particular the \(j\)-th power term \(M(M^\dagger M)^j\) has rank at most \(r^{2j+1}\) across \(AC|BD\). Summing at most \(L+1\) terms proves (1).

## Scope

[Bachmayr–Schneider, Lemma 3.3](https://arxiv.org/abs/1501.07714) proves singular values are nonincreasing across other matricizations **of the same dimension tree** under soft thresholding. The rank-two construction quantifies the failure for crossing cuts; the approximate bound explains why that failure says much less at finite error. The scalar polynomial uses standard Bernstein approximation, divided differences and binomial concentration; the spectrum-dependent interpolation exploits the Frobenius bound to regularize the crossing-rank cost. The estimates deteriorate as \(\tau\) shrinks and do not prove efficient repeated reconfiguration of arbitrary cut trees. They are neither a classical runtime lower bound nor a result deciding P versus BQP.
