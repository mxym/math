# A one-jump law for approximating independent finite-group noise

How well can an independent product law be replaced by the output of a homogeneous convolution process, if that process is allowed to have correlated jumps of arbitrary size? For exchangeable jump rates the answer has a sharp dichotomy. The entire law, not just its low-dimensional marginals, determines the obstruction. An essentially optimal approximation to a non-embeddable law uses exactly one nonlocal Poisson jump on the part of its output that is close to the product.

## 1. Statement

Let \(G\) be a fixed finite abelian group, written additively, and let \(\mu\) be any probability law on \(G\), fixed as \(n\) grows. For a finite nonnegative jump measure \(L\) on \(G^n\), write
\[
 \operatorname{CP}(L)=e^{-L(G^n)}\sum_{k\ge0}\frac{L^{*k}}{k!},
 \qquad L^{*0}=\delta_0 .
\]
Allow mass at zero; it has no effect. Call \(L\) exchangeable if it is invariant under permutations of the \(n\) coordinates. Let \(\mathcal C_n\) consist of \(\tau_{(b,\ldots,b)}\operatorname{CP}(L)\) for any such \(L\) and any deterministic \(b\in G\). Here \(\tau_b\) is translation by \(b\); the shift may be set to zero in the second part of the theorem. No bound or consistency is required for the rates as \(n\) varies. Write
\[
    \Delta_n=\inf_{\nu\in\mathcal C_n}\|\mu^{\otimes n}-\nu\|_{\rm TV},
    \qquad \mathcal E(G)=\overline{\mathcal C_1}.
\]

**Theorem.** If \(\mu\in\mathcal E(G)\), then \(\Delta_n=0\) for every \(n\) (an infimum, possibly not attained). Otherwise, for every \(n\ge2\),
\[
  1-e^{-1}-C_{\mu,G}\frac{\log^2(2+n)}{n}\ \le\ \Delta_n\ \le\ 1-e^{-1}. \tag{1}
\]
Thus a product of a fixed scalar law with a genuine obstruction remains a constant distance from the *best* exchangeable convolution model with arbitrarily correlated jumps. The fitted jump measure can change with dimension and can have unbounded total rate. It need not be symmetric under inversion, invariant under independent coordinate translations, or constructed by mixing independent coordinate jumps. A claim for nonexchangeable jump rates or arbitrary non-translation-invariant Markov chains is not made.

The scalar set in the criterion has the explicit description
\[
             \mathcal E(G)=\{\tau_b(\operatorname{Unif}(H)*\operatorname{CP}(L)):
                                  b\in G,\ H\le G,\ L\ge0\}.       \tag{2}
\]
Equivalently, take the common annihilator \(H\) of the nonzero Fourier coefficients of \(\mu\); its quotient image on \(G/H\) must be a translate of a finite-rate compound Poisson law on that quotient. In the particularly simple case \(\widehat\mu(\chi)>0\) for all characters, the condition is that every off-origin Fourier inverse coefficient of \(\log\widehat\mu\) be nonnegative.

A consequence is that the centered discrete Gaussian of any fixed positive width, wrapped modulo a fixed integer \(q\), has the zero-distance branch for \(q\le3\) and the \(1-e^{-1}\) limit for \(q\ge4\). For example this applies to the independently sampled coefficient noise on the additive group of \((\mathbb Z/q\mathbb Z)[x]/(x^n+1)\); the same statements apply on the dyadic dimension subsequence. Only fully specified forward noise laws are compared. This does not concern hidden input recovery, computational hardness, or a concrete scheme.

## 2. Scalar closure and the elementary direction

Use \(\widehat p(\chi)=\sum_{g\in G}p(g)\chi(g)\) for Fourier transforms. A compound Poisson Fourier transform is
\[
       \widehat{\operatorname{CP}(L)}(\chi)
             =\exp\!\left(\sum_g L(g)(\chi(g)-1)\right).            \tag{3}
\]
Along any convergent sequence of translated scalar laws, take a subsequence on which the translation is fixed and every nonzero point rate either converges to a finite value or goes to infinity. The elements whose rates diverge generate a subgroup \(H\). If \(\chi\) is not trivial on \(H\), some diverging rate multiplies a \(\operatorname{Re}\chi(g)-1<0\); all real contributions have the same sign, so that Fourier coefficient vanishes in the limit. For the remaining characters the diverging rates have no effect and the finite limits give (3). Conversely, put growing rates on generators of \(H\) to approximate its uniform law. This proves (2), including the quotient formulation, because a measure with Fourier support in \(H^\perp\) is its pushforward lifted uniformly over the cosets of \(H\). To lift an ordinary quotient compound Poisson law, choose one representative in \(G\) for each quotient jump, then convolve with the uniform law on \(H\).

If \(\widehat\mu>0\), membership in (2) first forces \(H=0\). Taking absolute values in (3) is the Fourier transform of a compound Poisson law with the rates averaged under inversion, and removes the deterministic shift. Consequently the real \(\log\widehat\mu\) is the Fourier transform of this generator with its mass subtracted at zero. Conversely the mass-zero signed Fourier inverse of \(\log\widehat\mu\) is such a generator as soon as its off-origin part is nonnegative.

For \(\mu\in\mathcal E(G)\) lift scalar approximations to independent coordinates: the \(n\) coordinate jump measures are simply added, giving exchangeable rates. For arbitrary \(\mu\), the law obtained by taking \(\operatorname{Poisson}(1)\) independent jumps each with law \(\mu^{\otimes n}\) contains \(e^{-1}\mu^{\otimes n}\) as a component. This gives the upper bound in (1) without any shifts.

For the lower bound project to \(G/H\), with \(H\) the common annihilator of all nonzero Fourier coefficients of \(\mu\). This projection preserves the admissible class and cannot increase TV. By the lifting observation, if the original \(\mu\notin\mathcal E(G)\), its quotient image is still outside the scalar closure. We can therefore now assume
\[
   S=\{\chi\ne 1:\widehat\mu(\chi)\ne0\}\quad\text{separates points of }G,
   \qquad \alpha=\min_{\chi\in S}|\widehat\mu(\chi)|>0.              \tag{4}
\]
The nontrivial case has \(S\ne\varnothing\). Fourier coefficients outside \(S\) may still vanish. Put \(\mathcal O(\mu)=\{\tau_b\mu:b\in G\}\) and \(d_*=\operatorname{dist}_{\rm TV}(\mu,\mathcal E(G))>0\).

## 3. Conditioning on jump histograms

Represent the fitted law as a Poisson sequence of jump vectors with intensity \(L\), followed by its deterministic shift. Conditional on each jump's empirical histogram, its coordinates are assigned by a uniform permutation, and those assignments are independent between different marked jumps. For each histogram, translate its most common symbol to zero, resolving ties by a fixed ordering of \(G\). Let \(P\) be the resulting histogram and \(a(P)=1-P(0)=1-\max_g P(g)\). Removing all those translations changes the final histogram by a diagonal shift only, so has no effect on its distance to \(\mathcal O(\mu)\) or on its Fourier magnitudes. The rate measure of the normalized histograms is a finite nonnegative measure \(D\) with total mass \(L(G^n)\), possibly concentrated partly on \(\delta_0\). Set
\[
             M=\int a(P)D(dP).
\]
For fixed normalized histograms \(P_1,\ldots,P_N\), let \(Y\) be the sum of the independently uniformly permuted vectors and let \(P_* = P_1*\cdots*P_N\) (empty product \(\delta_0\)). Denote the empirical distribution of \(Y\) by \(T\). For a character \(\chi\), the one-coordinate conditional Fourier mean is \(\widehat P_*(\chi)\); the two-distinct-coordinate mean of \(\chi(Y_i)\overline{\chi(Y_j)}\) is \(\prod_{k=1}^N r_k\), where
\[
             r_k=\frac{n|\widehat P_k(\chi)|^2-1}{n-1}.             \tag{5}
\]
Indeed the diagonal part of the squared sum of the \(n\) unit complex entries is exactly \(n\), and the other ordered pairs sample without replacement. This identity does not require the histograms to have symmetric marginals.

We have \(r_k\in[-1/(n-1),1]\) and \(r_k\le|\widehat P_k(\chi)|^2\). If no factors are negative their product is at most \(|\widehat P_*|^2\); if the product is negative it is also at most that value. The remaining case has at least two negative factors and product at most \(1/(n-1)^2\). The squared-mean formula
\[
  \mathbb E[|\widehat T(\chi)|^2\mid P_1,\ldots,P_N]
                   =1/n+(n-1)\prod_k r_k/n
\]
therefore gives a conditional mean-square error at most \(1/(n-1)\), even with arbitrarily many marks. Fourier Parseval and Cauchy–Schwarz give the uniform bound
\[
        \mathbb E[\|T-P_*\|_{\rm TV}^2\mid P_1,\ldots,P_N]
                              \le \frac{|G|-1}{4(n-1)}.            \tag{6}
\]
This directly approximates the empirical law using the product of supplied jump histograms. Approximating the joint law of the entire vector by an independent drawing is not required.

For large \(M\) one can instead average the squared-mean identity. From (4), with \(c_0=\min_{g\ne0}\sum_{\chi\in S}(1-\operatorname{Re}\chi(g))>0\), one has
\[
  \sum_{\chi\in S}(1-|\widehat P(\chi)|^2)
     \ge c_0(1-\textstyle\sum_g P(g)^2)
     \ge c_0a(P).                                               \tag{7}
\]
Integrating, some \(\chi\in S\) has integral at least \(c_0 M/|S|\). Poisson averaging in (5) gives, for that character,
\[
   \mathbb E|\widehat T(\chi)|^2\le 1/n+\exp(-c_0M/|S|).            \tag{8}
\]
If \(T\) is within \(\epsilon\) of \(\mathcal O(\mu)\) then \(|\widehat T(\chi)|\ge\alpha-2\epsilon\). For all sufficiently small \(\epsilon\), choose a fixed \(M_0=M_0(\mu,G)\) so large that (8) and Markov's inequality give probability at most \(e^{-1}/2+4/(\alpha^2n)\) whenever \(M>M_0\). No truncation of the total Poisson rate is needed.

## 4. A small-jump drift and a single effective count

It remains to assume \(M\le M_0\). Select a threshold \(h\in(0,1/4)\), separate the Poisson marks with \(a(P)\le h\) and \(a(P)>h\), and let \(Q\) be the convolution product of the small marks. Define the deterministic scalar compound Poisson law \(\rho\) by its Fourier exponent
\[
                  \int_{a(P)\le h}(\widehat P(\chi)-1)D(dP).       \tag{9}
\]
The scalar rate at each \(g\ne0\) is \(\int_{a(P)\le h}P(g)D(dP)\). We claim, uniformly for \(M\le M_0\), that
\[
          \Pr(\|Q-\rho\|_{\rm TV}>d_*/4)
                              \le C\exp(-c/h)                   \tag{10}
\]
for sufficiently small \(h\), with positive constants depending only on the fixed problem.

For \(|\widehat P-1|\le2a(P)\le1/2\), the analytic logarithm about 1 has modulus at most \(4a(P)\) and differs from \(\widehat P-1\) by at most \(8a(P)^2\), from the convergent power series. Thus the bias between its integrated mean and (9) is at most \(8hM_0\), and the integrated squared absolute value is at most \(16hM_0\). For either real component of this logarithm, the centered Poisson sum has logarithmic moment generating function \(\int(e^{u f}-1-u f)\,dD\). For \(|u|\le1/(4h)\) this is at most \(C_0u^2 h M_0\) by the exponential Taylor bound. For any fixed accuracy, take \(u=\pm c_1/h\) with sufficiently small fixed \(c_1>0\); exponential Markov bounds the two tails by \(C_2e^{-c_2/h}\). The same holds for the imaginary components. All the compared exponents have nonpositive real part, on which \(|e^x-e^y|\le|x-y|\) follows by integrating the derivative along the line segment. A finite union bound and Fourier inversion prove (10).

To use the large marks define the scalar, possibly infinite,
\[
            \ell(P)=-\sum_{\chi\in S}\log|\widehat P(\chi)|.
\]
It is nonnegative, translation invariant, and additive under convolution, including \(+\infty\). By \(-\log v\ge(1-v^2)/2\) for \(0<v\le1\) and (7),
\[
                              \ell(P)\ge(c_0/2)a(P).               \tag{11}
\]
There is a fixed \(B>0\) such that if \(P_*\) is within \(2\epsilon\) of \(\mathcal O(\mu)\) and \(4\epsilon\le\alpha/2\), then \(|\ell(P_*)-\ell(\mu)|\le B\epsilon\); this is the Lipschitz bound for the real logarithm on \([\alpha/2,1]\).

Choose \(\epsilon=\kappa h\) with fixed \(\kappa>0\) so small that \(2B\kappa<c_0/2\). On the good event of (10), \(Q\) cannot be within \(2\epsilon\) of the orbit for sufficiently small \(h\): every translate of \(\rho\) belongs to \(\mathcal E(G)\). Conditional on \(Q\) and on the infinite ordered i.i.d. list of possible large marks, the number selected has its independent \(\operatorname{Poisson}(\lambda)\) law, \(\lambda=D\{a>h\}\); an empty list suffices for \(\lambda=0\). Each successive large mark increases the scalar by at least \((c_0/2)h>2B\epsilon\) until it is infinite. Hence at most one count can put \(P_*\) within \(2\epsilon\) of the orbit, and if \(Q\) is good that count is positive. Its probability is at most \(1/e\): for \(k\ge1\), the maximum of \(e^{-\lambda}\lambda^k/k!\) over \(\lambda\ge0\) is \(e^{-k}k^k/k!\); the sequence decreases because \((1+1/k)^k<e\). We have proved
\[
   \Pr(\operatorname{dist}_{\rm TV}(P_*,\mathcal O(\mu))\le2\epsilon)
                              \le e^{-1}+C e^{-c/h}.              \tag{12}
\]

Use the event that the empirical distribution is within \(\epsilon\) of \(\mathcal O(\mu)\) as the TV comparison set. The true product \(\mu^{\otimes n}\) misses it with probability \(O_G(1/(n\epsilon^2))\) by the same mean-square estimate for independent observations. In the fitted law, undo its random diagonal shift and use (6) to replace \(T\) by \(P_*\) within the same error before applying (12). The large \(M\) case has already been treated. Finally take \(h=c' /\log(2+n)\) with fixed \(c'>0\) small enough that the exponential in (10) is \(O(n^{-2})\). Increasing the implicit constant covers the finitely many small dimensions, proving the lower bound in (1).

The proof also specifies the mechanism for near equality after the reduction (4). If fits have TV tending to \(1-e^{-1}\), the large-\(M\) case is eventually excluded. For \(h,\epsilon\) as above, their probability in (12) tends to \(1/e\), and the effective large-mark rate \(\lambda\) must tend to 1. In fact the bound by \(\max_{k\ge2} e^{-k}k^k/k! =2/e^2<1/e\) shows that the unique acceptable count is 1 with probability tending to one over the small marks and the list. Convolving one normalized large mark with the deterministic drift \(\rho\) then lands within \(o(1)\) of the orbit in probability; to see this, use (10) at each fixed positive accuracy instead of \(d_*/4\). This describes only the quotient-visible, normalized nonlocal mark. Diagonal shifts or jumps invisible on the quotient need not be represented uniquely.

## 5. Wrapped discrete Gaussians and prior scope

For \(0<t<1\), let the integer law have mass proportional to \(t^{j^2}\). Write its characteristic function as \(f(\theta)\); the values at \(2\pi k/q\) are the Fourier transform of its residue law. The [Jacobi product, DLMF 20.5.9](https://dlmf.nist.gov/20.5.E9), makes every \(f(\theta)\) positive. The coefficient of \(e^{i m\theta}\) in its real log, for \(m\ne0\), is
\[
        (-1)^{|m|+1}\frac{t^{|m|}}{|m|(1-t^{2|m|})}.              \tag{13}
\]
This follows by expanding the logs of \(1+t^{2j-1}e^{\pm i\theta}\) in the normalized product. For \(q\le3\) the nontrivial characters, if any, have one common positive value at most 1; (3) is realized by equal nonnegative rates at all nonzero residues. For even \(q\ge4\), aliasing (13) at the nonzero residue \(2\) gives only strictly negative terms. For odd \(q\ge5\), write the positive magnitude in (13) as
\[
       \frac{t^m}{m(1-t^{2m})}
         =\int_0^1 x^m\,\frac{\sum_{j\ge0}\mathbf1_{x\le t^{2j+1}}}{x}\,dx
           \qquad(m>0).
\]
At residue 2 the geometric sum inside this integral is \((-x^2+x^{q-2})/(1+x^q)<0\). Absolute convergence for \(t<1\) justifies the alias sums and integrals. Hence (2) fails for every \(q\ge4\), proving the asserted constant limit by (1). No assertion is uniform as the modulus or width varies with dimension. Every statement concerns one fully supplied law, not comparison over unknown centers.

The scalar decomposition is a finite case of [Parthasarathy and Sazonov's representation of infinitely divisible measures](https://doi.org/10.1137/1109012). [Baake and Sumner, Notes on Markov embedding, §5](https://arxiv.org/abs/1903.08736) investigate exact circulant embedding. [Crane, Combinatorial Lévy processes, Theorem 4.18](https://arxiv.org/abs/1612.05746) provides the broader jump decomposition for an infinite exchangeable process. Here the finite-dimensional histogram estimate (6) and the one-count argument treat an optimization over unrelated finite generators and do not require a limiting process. Related repository notes on [finite Gaussian Markov embedding](finite-gaussian-markov-embedding.md) and [exact two-width convolution](cyclic-gaussian-exact-convolution-cutoff.md) concern exact embeddability with a wider endpoint model and exact scalar conversion, respectively. The additional claim here is the sharp fixed-law high-dimensional TV optimum against exchangeable convolution endpoints, its uniform error bound and its one-count rigidity. The accompanying verifier checks selected exact finite algebraic instances and is not needed for the proof.
