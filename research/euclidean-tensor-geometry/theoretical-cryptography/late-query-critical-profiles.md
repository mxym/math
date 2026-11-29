# Critical success profiles for previously queried random symbol tables

A random subset of requested table addresses is disclosed only after the queries are exhausted. The [exact late-request query theorem](https://github.com/mxym/math/blob/0c4ac3ad613f7d41b8d81f4769044c6a764f57e6/research/euclidean-tensor-geometry/theoretical-cryptography/late-quotient-quantum-query.md) reduces optimal success to one finite matrix. This note determines the actual success probability in its transition windows, not just its exponential order. There are different profiles for a fixed fraction of requests and for a growing but sublinear number of requests.

The oracle is an ideal mathematical table of independent uniform symbols. There are no deployed systems, actual schemes, or sequentially dependent requests in the model.

## 1. Results

Let \(P_{N,K}(q,s)\) be the optimum in that theorem for a fixed alphabet size \(K\ge2\), \(q\) oracle queries on a random table of \(N\) symbols, and all \(s\) addresses of a uniformly random subset requested after those queries. Put
\[
        p=\frac{K-1}{K},\qquad v=p(1-p),\qquad
     b(x)=\big(\sqrt{px}+\sqrt{(1-p)(1-x)}\big)^2 .
\]
The following statements use the exact success probability, with arbitrary adaptivity before the request.

**Finite bound.** For every \(0\le q,s\le N\),
\[
                         P_{N,K}(q,s)\le b(\min(q/N,p))^s .
\tag{1}
\]
When \(s=0\) the value is one.

**Proportional requests.** Suppose \(s/N\to\sigma\in(0,1]\) and
\[
                  \frac{q-Np}{\sqrt{Nv}}\longrightarrow c.
\]
Write \(\rho=1-\sigma\) and let \(\gamma\) be the standard normal measure. For finite \(c\),
\[
 P_{N,K}(q,s)\ \longrightarrow\
 F_\rho(c):=\big\|{\bf1}_{(-\infty,c]}\,\mathcal T_\rho\,
                   {\bf1}_{(-\infty,c]}\big\|_{L^2(\gamma)\to L^2(\gamma)},
 \qquad
 (\mathcal T_\rho f)(x)=\mathbb E f(\rho x+\sqrt{1-\rho^2}\,Z).
\tag{2}
\]
At \(c=\pm\infty\) the limits are respectively 1 and 0, with the sign interpreted as usual. At \(\rho=0\) the profile is \(\Phi(c)\), the full-table result. For \(0<\rho<1\) and finite \(c\),
\[
                         \Phi(c)<F_\rho(c)<1 .
\]
It is independent of the alphabet after standardization. If \(h_j\) are the real orthonormal probabilists' Hermite polynomials with positive leading coefficients, then the largest eigenvalue of
\[
                 \left[\rho^{(i+j)/2}
                      \int_{-\infty}^c h_i(x)h_j(x)\,d\gamma(x)\right]_{0\le i,j\le J}
\tag{3}
\]
is a lower bound on \(F_\rho(c)\) with error at most \(\rho^{J+1}\). Here \(0^0=1\).

The low-success end of this Gaussian profile has a sharp equivalent. For fixed \(0\le\rho<1\),
\[
 F_\rho(-u)
   \ \sim\
 \frac{1+\rho}{(1-\rho)\sqrt{2\pi(1-\rho^2)}\,u}\,
              \exp\left(-\frac{1-\rho}{2(1+\rho)}u^2\right)
                  \qquad(u\longrightarrow\infty).
\tag{4}
\]
This is an asymptotic of the limiting profile; it does not assert a uniform interchange with \(N\to\infty\).

**Growing sublinear requests.** Suppose \(s\to\infty\) and \(s/N\to0\). If
\(\sqrt s\,(p-q/N)_+\to\zeta\in[0,\infty]\), then
\[
                      P_{N,K}(q,s)\ \longrightarrow\
                              e^{-\zeta^2/(4v)} .
\tag{5}
\]
The convention at \(\zeta=\infty\) is zero. Thus this window is a deficit of order \(N/\sqrt s\), rather than \(\sqrt N\). Formula (5) concerns the probability itself; a per-request \(s\)-th root limit would not distinguish the finite positive values in (5).

## 2. The matrix is a killed finite heat bath

By the preceding exact query theorem, the success matrix, before restricting to the query ball in frequency space, chooses a uniform subset of \(s\) coordinates and replaces their values by independent uniform letters in the frequency alphabet. In fact its entry at a pair of frequency words whose differences occupy \(h\) positions is \(K^{-s}\binom{N-h}{s-h}/\binom Ns\), exactly the transition probability of that operation. This Markov operator is symmetric under uniform measure; it is positive semidefinite as an average of conditional expectation operators.

As shown in that theorem, one may restrict the largest-eigenvalue problem to functions of the frequency weight. The lumped chain, on \(k\in\{0,\ldots,N\}\), has stationary weights \(\pi_N=\operatorname{Bin}(N,p)\) and the transition
\[
 k'=k-U+V,\qquad
 U\mid k\sim\operatorname{Hypergeom}(N,k,s),\quad
 V\sim\operatorname{Bin}(s,p)
\tag{6}
\]
with \(V\) independent of \(U\). Thus in \(\ell^2(\pi_N)\) the exact optimum is the norm of the positive compression of (6) to \(k\le q\). The chain is not rerun or conditioned to stay; the projection simply cuts the matrix on both sides.

The spectrum of the uncompressed chain is classical. Here is a direct product proof which also identifies the normalization for the limit. On independent Bernoulli indicators \(I_i\) of nonzero frequency, the functions \(\prod_{i\in D}(I_i-p)\) are mutually orthogonal as \(D\) varies. Resampling \(s\) coordinates sends each such product to itself only when none of its \(j=|D|\) coordinates are resampled, and otherwise its conditional expectation is zero. The normalized sum over all \(j\)-sets therefore gives an orthonormal, positive-leading degree-\(j\) polynomial \(e_{j,N}\) of \(k=\sum I_i\), with eigenvalue
\[
       \ell_{j,N}=\frac{\binom{N-j}{s}}{\binom Ns}
                  =\frac{(N-s)_j}{(N)_j}
                  \le (1-s/N)^j .
\tag{7}
\]
In particular \(\ell_{0,N}=1\); the values are zero past \(N-s\). That the symmetric sum is a polynomial of degree exactly \(j\) also follows from the coefficient of \(z^j\) in \((1+(1-p)z)^k(1-pz)^{N-k}\); its leading term has coefficient \(1/j!\) before normalization. These \(N+1\) functions diagonalize the weight chain.

The transition (6), eigenvalues (7), and the Krawtchouk eigenbasis appear in [Diaconis–Khare–Saloff-Coste, §5.1, Equation (5.1)](https://arxiv.org/abs/0808.3852) for the untruncated binomial Gibbs chain. Their cutoff question there is about mixing of that chain from a starting state; the object here is the largest eigenvalue **after compression**, arising from the quantum query optimization.

## 3. Convergence of the compressed spectrum at a proportional scale

For fixed degree \(j\), under the standardization \(z=(k-Np)/\sqrt{Nv}\) the polynomials \(e_{j,N}\) converge coefficientwise to \(h_j(z)\). One proof is to use Gram–Schmidt with positive leading coefficients. Moments of the standardized binomial variable of each fixed order converge to those of a standard normal, by the independent sum moment expansion. The limiting moment Gram matrices are positive definite, so the coefficients of each fixed degree in Gram–Schmidt converge. This argument also gives uniformly bounded moments of each required order.

Let \(P_q\) multiply by \({\bf1}_{k\le q}\). Replace the heat-bath operator with its first \(J+1\) eigenspaces in (7). The compressed norm changes by at most \((1-s/N)^{J+1}\), since projection is contractive and the remaining eigenvalues have that bound. The norm of the finite-rank positive compression is the largest eigenvalue of its Gram matrix
\[
 \left[\sqrt{\ell_{i,N}\ell_{j,N}}\,
         \mathbb E_{\pi_N}(e_{i,N}(k)e_{j,N}(k){\bf1}_{k\le q})
                  \right]_{0\le i,j\le J}.
\]
At fixed \(i,j\), the expectation converges to the corresponding truncated Gaussian integral: the standardized binomial has a normal limit, the boundary has no Gaussian atom, and the polynomial tails are uniformly integrable by the higher moment bounds. Also \(\ell_{j,N}\to\rho^j\). Thus this finite matrix converges entrywise to (3).

On \(L^2(\gamma)\), the Hermite basis diagonalizes \(\mathcal T_\rho\) with eigenvalues \(\rho^j\). This follows directly by applying the Gaussian transform to the generating function \(\exp(tx-t^2/2)\), which returns \(\exp(\rho tx-(\rho t)^2/2)\); the Hermite polynomials are complete, for instance by the usual entire-transform argument for the normal measure. The Gaussian tail past degree \(J\) therefore has norm \(\rho^{J+1}\) even before compression. Letting \(J\to\infty\) proves (2) and the certified error in (3). Each matrix entry of (3) can be computed from \(\Phi(c)\), the normal density \(\phi(c)\), and polynomial operations by using
\(\int_{-\infty}^c x^m\,d\gamma=-c^{m-1}\phi(c)+(m-1)\int_{-\infty}^c x^{m-2}\,d\gamma\) for \(m\ge2\), with first moment \(-\phi(c)\).

For finite \(c,\rho>0\), the Rayleigh quotient on the normalized indicator \(1_{x\le c}\) already exceeds \(\Phi(c)\): its constant Hermite component contributes \(\Phi(c)\), and its first component contributes \(\rho\phi(c)^2/\Phi(c)>0\). At \(\rho=0\) just the constant term remains. The full operator is compact for \(\rho<1\), and its eigenspace with eigenvalue one consists of constants. A norm of one after compression would be attained by an eigenvector, whose uncompressed Rayleigh quotient one then forces it to be constant, impossible on a proper half-line. Thus the upper bound is strict. As \(c\to\infty\), the indicator Rayleigh quotient tends to one; as \(c\to-\infty\), the norm tends to zero by (4) below. Monotonicity under changes of the compressed subspace and comparison to a fixed finite \(c\) now also prove the endpoints \(c=\pm\infty\) of the convergence in (2).

## 4. Exact small-tail scale of the Gaussian profile

Conjugating the compressed Gaussian operator by multiplication by \(\sqrt{\phi(x)}\) gives this symmetric kernel on Lebesgue measure, restricted to \(x,y\le-u\):
\[
 \frac1{\sqrt{2\pi(1-\rho^2)}}
   \exp\left[-\frac{(1+\rho^2)(x^2+y^2)-4\rho xy}{4(1-\rho^2)}\right].
\tag{8}
\]
This follows from the normal conditional density with mean \(\rho x\) and variance \(1-\rho^2\). Put \(x=-u-a/u,\ y=-u-b/u\) with \(a,b\ge0\). In the unitary rescaled kernel the Jacobian supplies a factor \(1/u\). If \(\gamma_\rho=(1-\rho)/(2(1+\rho))\), the exponent in (8) becomes
\[
         -\gamma_\rho u^2-\gamma_\rho(a+b)
                    -\frac{(1+\rho^2)(a^2+b^2)-4\rho ab}
                               {4(1-\rho^2)u^2}.
\]
The final quadratic form is nonnegative. After dividing out the constant \(u^{-1}\exp(-\gamma_\rho u^2)/\sqrt{2\pi(1-\rho^2)}\), the remaining kernels converge in Hilbert–Schmidt norm, by dominated convergence, to \(e^{-\gamma_\rho a}e^{-\gamma_\rho b}\). Its operator norm is \(1/(2\gamma_\rho)=(1+\rho)/(1-\rho)\). This is precisely (4).

## 5. A finite exponential test and the sublinear window

The killed matrix has nonnegative entries, so if a strictly positive function \(f\) on \(k\le q\) satisfies \(Kf\le cf\) coordinatewise, its spectral radius is at most \(c\). This follows by using the weighted supremum norm, without any hypothesis on spectral gaps. For \(q/N=x\le p\) choose \(f(k)=t^k\) with \(0<t\le1\). Ignoring the killing can only increase \(Kf/f\). From (6),
\[
 \frac{Kf(k)}{f(k)}
    \le (1-p+pt)^s\ \mathbb E[t^{-U}\mid k]
    \le \big((1-p+pt)(1-x+x/t)\big)^s .
\tag{9}
\]
For the second inequality, expand \(t^{-U}=(1+(t^{-1}-1))^U\). Its factorial moments are \(\mathbb E\binom Uj=\binom sj(k)_j/(N)_j\le\binom sj(k/N)^j\); all coefficients in this expansion are nonnegative. The bound then increases with \(k\) up to \(q\). Minimizing the expression in (9) gives \(t=\sqrt{x(1-p)/(p(1-x))}\) and value \(b(x)^s\) for \(0<x\le p\), with the limiting choice \(t\downarrow0\) valid at \(x=0\). For \(x>p\) the bound one is enough. This proves (1).

For (5), the upper bound follows because \(b(p-\delta)=1-\delta^2/(4v)+O(\delta^3)\) as \(\delta\downarrow0\). If \(\sqrt s\,\delta\to\infty\), use the uniform bound \(1-b(p-\delta)\ge c_p\delta^2\) on \(0\le\delta\le p\), which follows from that expansion and continuity away from zero.

For the lower bound when \(\zeta<\infty\), put
\[
       \epsilon_N=(sN)^{-1/4},\qquad
           x_N=\min(q/N,p)-\epsilon_N.
\]
For large \(N\) this is positive, \(\epsilon_N\sqrt N\to\infty\), and \(\epsilon_N\sqrt s\to0\). Use the product frequency state with probability \(1-x_N\) of the zero frequency and equal amplitudes of square \(x_N/(K-1)\) on the others. Its Fourier readout correct probability at each position is \(b(x_N)\), so its exact chance to answer all \(s\) requested positions is \(b(x_N)^s\). Before readout project onto query weights \(\le q\) and renormalize. Its binomial frequency weight has mean at most \(q-N\epsilon_N\), so the removed squared norm tends to zero by Chebyshev, and the change in the score is \(o(1)\) by the state norm bound for bounded measurements. The projected state is allowable by the exact query theorem. Since \(\sqrt s\,(p-x_N)\to\zeta\), its lower bound tends to the expression in (5). No relative comparison of two vanishing probabilities is used when \(\zeta=\infty\).

These profiles refine the proportional exponential and sublinear per-request bounds of the original [late-quotient theorem](https://github.com/mxym/math/blob/0c4ac3ad613f7d41b8d81f4769044c6a764f57e6/research/euclidean-tensor-geometry/theoretical-cryptography/late-quotient-quantum-query.md). They do not apply when the requested addresses depend on the table or are disclosed before the queries.

The finite checker verifies the heat-bath identification, detailed balance and the normalized polynomial eigenvalues using exact arithmetic. It also checks the kernel rescaling identity and the finite exponential trial bound. No numerical integration is needed for the proofs.
