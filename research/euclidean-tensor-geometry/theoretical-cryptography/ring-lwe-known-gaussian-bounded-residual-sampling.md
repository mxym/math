# An exact classical Gaussian sampling subroutine with a bounded unresolved quotient

We give an explicit fair-bit implementation for a **supplied** lattice Gaussian when most Gram–Schmidt directions can be smoothed uniformly and the remaining quotient has bounded dimension. The narrow part can have arbitrarily large anisotropy and an arbitrarily displaced supplied center. The result is an exact expected-bit-time sampler, and also a strictly time-bounded sampler with arbitrarily small TV error. It is a partial elimination of a Gaussian sampling interface, not of a worst-case Ring-LWE reduction or its quantum step.

## 1. Statement and context

Let \(\Lambda\) be a full-rank rational lattice in its real span, with a supplied rational basis and a positive-definite rational inner product \(M\) on that span. Let \(y\) be a supplied rational center. We sample
\[
              D(x)\ \propto\ \exp[-\pi^2(x-y)^{\mathsf T}M(x-y)],
                         \qquad x\in\Lambda.                               \tag{1}
\]
Writing \(r=\operatorname{rank}\Lambda\), take exact size-reduced LLL in the \(M\)-metric, with parameter \(3/4\), and let \(a_i\) be the squared Gram–Schmidt lengths. Use
\[
                         B=\lceil\log_2(r+1)\rceil+12 .
\]
Call the maximal initial run with \(a_i\le1/B\) the broad prefix, and let \(d\) be the number of remaining indices. This is a certificate computed from the supplied data, not an assumed bound on shortest vectors. For this certificate there is an exact sampler using fair independent bits with expected bit time at most
\[
       2^{O(d^2)}(2+\log(r+1))^{O(d)}\operatorname{poly}(\text{input length}).
                                                                            \tag{2}
\]
For \(P\ge1\), there is also a capped sampler within TV \(2^{-P}\) of (1), with worst-case bit time
\[
       2^{O(d^2)}(2+\log(r+1))^{O(d)}
                           \operatorname{poly}(\text{input length}+P).       \tag{3}
\]
Thus both are polynomial bit time for bounded \(d\), even if individual widths are exponentially large or small in binary length. When \(d=0\) the construction is consistent with the usual wide-basis samplers. The novelty claimed here is the explicit *narrow residual* resource certificate and an exact positive implementation, not the composition of Gaussian samplers along a filtration, which is established.

For a supplied dyadic fractional ideal with a basis in rational power-basis coordinates, the canonical inner product is rational since the power-basis trace form is \(nI\). With rational squared spherical width, this is directly a sampler for the known canonical discrete Gaussian whenever the above certificate holds. [PRSD, Definition 2.10](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) names the Gaussian sampling problem with arbitrary supplied basis, and its main reduction concerns that problem at specific widths. The present algorithm only covers instances certified by \(d\); it is **not** a proof that every ideal or width seen in that reduction has bounded \(d\), or a replacement of its quantum part. There are no unknown lattice parameters or observed data in (1).

## 2. An exact fair-bit toolbox

A Bernoulli with parameter \(p\in[0,1]\) can be generated exactly when rigorous intervals for \(p\) to absolute precision \(2^{-h}\) are computable in polynomial bit time in input length and \(h\). Generate the binary digits of a uniform \(U\in[0,1]\), and compare the current dyadic interval for \(U\) with the current interval for \(p\). Stop when these intervals separate. The probability of still needing more than \(h+O(1)\) bits is \(O(2^{-h})\) uniformly in \(p\), since \(U\) would be within \(O(2^{-h})\) of a fixed value. The comparison costs polynomial expected bit time. The same estimate allows finite truncation with exponentially small failure. This applies to exponentials of supplied rational expressions and of their products with \(\pi^2\), after ordinary rigorous range reduction. In particular a very negative exponent can be bounded by zero to the requested absolute precision without computing an enormous denominator.

For \(0<\eta\le1/2\) dyadic of the form \(\eta=2^{-b}\), write \(u=1-\eta\) and \(L=1/\eta\), an integer presented in binary. A nonnegative geometric law with mass \((1-u)u^j\) is sampled without \(L\) iterations. Decompose \(j=Lm+j_0\), \(0\le j_0<L\). Draw \(m\) as the number of successes before a failure of independent Bernoullis of parameter \(u^L\), and draw \(j_0\) by proposing a uniform integer in \(0,\ldots,L-1\) and accepting with probability \(u^{j_0}\). The elementary identities are
\[
 e^{-2}\le u^L\le e^{-1},\qquad
 \Pr(m=m_0)=(1-u^L)u^{Lm_0},\qquad
 \Pr(j_0=j)=(1-u)u^j/(1-u^L).
\]
Thus both loops have constant success rates, independent of binary \(L\), and the product is exactly the required law. Bernoulli probabilities \(u^a\) use bounded-precision repeated squaring or \(\exp(a\log u)\); the cost depends on the **bit length** of \(a\). Including zero with probability \((1-u)/(1+u)\), and otherwise taking a random sign of one plus a one-sided geometric draw, gives the symmetric law
\[
                         g_u(z)=\frac{1-u}{1+u}u^{|z|},\quad z\in\mathbb Z. \tag{4}
\]
All random excess bit lengths in this construction have bounded moments, since the geometric block count has a uniformly geometric tail. Finite uniform choices of powers of two use the usual fair bits.

A scalar Gaussian over a broad direction, of unnormalized mass
\(\exp[-\pi^2 a(z-\xi)^2]\) for \(z\in\mathbb Z\), \(a\le1/B\), and rational shift \(\xi\), can now be sampled exactly in expected polynomial bit time. Let \(j\) be a nearest integer to \(\xi\) and propose \(z=j+Z\), where \(Z\sim g_u\) with \(\eta=1-u\) a dyadic comparable to and at most \(\sqrt a/8\). Such a dyadic is selected by comparing squared rational powers of two. We have
\[
      e^{-\pi^2 a(z-\xi)^2}\ \le\ 2 u^{|z-j|}.
\]
Indeed \((z-\xi)^2\ge(z-j)^2/2-1/4\) and \(-\log u\le2\eta\). Completing the square in \(|z-j|\) bounds the log of the ratio by \(\pi^2 a/4+2\eta^2/(\pi^2 a)<\log 2\) for this broad \(a\). Accept the proposal with probability \(e^{-\pi^2 a(z-\xi)^2}/(2u^{|z-j|})\). This Bernoulli is exact by the preceding toolbox; if \(|z|\) is numerically large, all rationals in its exponent still have only binary height cost. The proposal envelope normalizer is \(2(1+u)/(1-u)=O(1/\sqrt a)\). By the scalar Poisson identity the actual normalizer is \(\gg1/\sqrt a\), uniformly in \(\xi\), so acceptance has a fixed positive lower bound. The accepted law is the exact scalar Gaussian.

## 3. Positive proposal for the narrow quotient

In integer coordinates of the LLL basis, the energy in (1) has triangular form
\[
                 \sum_{i=1}^r a_i(z_i-\xi_i(z_{>i}))^2 .
\]
The centers are rational affine functions of the indicated later coordinates. The tail is the projected lattice \(\Lambda'\) after removing the broad prefix, with projected target \(y'\). The size-reduction coefficients satisfy \(|\mu_{ij}|\le1/2\) and \(a_{i+1}\ge a_i/2\); the tail therefore has \(a_i\ge2^{-d}/B\) for every remaining \(i\). These statements use exact rational Gram–Schmidt, which can be done in polynomial bit time by the usual [LLL](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf) algorithm on the rational Gram matrix after clearing denominators.

Write \(V(x)=\|x-y'\|^2_M\) for the tail energy, \(m=\min_{\Lambda'}V\), and choose a minimum \(x_\gamma\) of \(V\) in each coset \(\gamma\) modulo \(2\Lambda'\). These are computed only for the supplied low-dimensional Gaussian. The [bounded-prefix enumeration](ring-lwe-declared-projection-theta-evaluation.md) takes \(2^{O(d^2)}\) visits of polynomial bit length, including a shifted parity coset: once later coefficients are fixed, sequential nearest integers give prefix energy at most \(\sum_{j\le i}a_j/4\), hence the optimal \(i\)-th coefficient lies within \(2^{i/2}\) of its rational center. Enumerating all these finite possibilities and comparing energies exactly finds \(x_\gamma\) and \(m\). Doubled bases for parity cosets satisfy the same ratios. This is not an enumeration at radius \(\sqrt m\).

In coset \(\gamma\) write uniquely \(x=x_\gamma+2B' z\), with \(B'\) the projected tail basis and \(z\in\mathbb Z^d\). The midpoint identity gives, since \(V(x_\gamma)\le V(x)\),
\[
                 V(x)-m\ge\tfrac14\|x-x_\gamma\|_M^2.                       \tag{5}
\]
This holds even if \(m\) is very large. If \(w\) is the triangular size-reduced transform of \(z\), with diagonal one, then \(\|z\|_1\le d(3/2)^{d-1}\|w\|_2\) by reverse substitution. Indeed each preceding coordinate can be at most \((3/2)\) times the accumulated uniform upper bound. Thus, for \(d>0\),
\[
       \tfrac14\|x-x_\gamma\|_M^2
             \ge \frac{2^{-d}}{B d^2(3/2)^{2d}}\|z\|_1^2
             =\kappa_0^2\|z\|_1^2 .                                       \tag{6}
\]
Proposal \(\pi(x)\): choose \(\gamma\) uniformly and every coordinate of \(z\) independently from (4), with \(\eta\le\min(1/2,\kappa_0)\) and within a fixed factor of that minimum. All choices of \(\eta\) need only rational comparison, since \(\kappa_0^2\) is rational. By completing the square,
\[
 e^{-\pi^2(V(x)-m)}
       \le 2u^{\|z\|_1}
       = M_{\rm tail}\,\pi(x),\quad
 M_{\rm tail}=2^{d+1}\left(\frac{1+u}{1-u}\right)^d
                     =2^{O(d^2)} B^{O(d)} .                                \tag{7}
\]
For \(d=0\) set \(m=0\), take the one-point proposal, and set \(M_{\rm tail}=1\). Formula (7) is a global positive bound in an infinite coset, not a tail truncation. The dependence on excess energy is important: a uniform proposal based on the absolute distance from the real center could cost exponential time even at fixed \(d\).

## 4. Exact correction of the broad prefix

Take a full trial by choosing the tail with proposal \(\pi\) and then sampling the broad coordinates in reverse order using the exact scalar sampler. Their conditional normalizers are
\[
 Z_i(\xi)=\sum_{z\in\mathbb Z}\exp[-\pi^2 a_i(z-\xi)^2].
\]
For each broad index, the centered Poisson identity gives
\[
 Z_i(\xi)=(\pi a_i)^{-1/2}\left(1+2\sum_{h\ge1}
           e^{-h^2/a_i}\cos(2\pi h\xi)\right).
\]
Uniformly in the center, the parenthesis differs from one by at most \(4e^{-B}\). Let \(c_r=1/[64(r+1)]\) and \(\overline Z_i=(1+c_r)(\pi a_i)^{-1/2}\). The ratio \(Z_i(\xi)/\overline Z_i\) lies in \([(1-c_r)/(1+c_r),1]\). It is exactly Bernoulli-computable from the Fourier series: truncate at \(O(\sqrt{h+1})\) terms for an \(h\)-bit interval, use rigorous bounds on exponentials and cosines, and note that the irrational prefactor cancels in the ratio. The product of these ratios is bounded below by a fixed positive constant, uniformly in all later sampled coordinates.

After the full trial, accept with the product of the following exact Bernoulli probabilities, implemented using independent fair randomness:
\[
 \frac{e^{-\pi^2(V(x_{\rm tail})-m)}}{M_{\rm tail}\pi(x_{\rm tail})},
                      \qquad
                  \frac{Z_i(\xi_i)}{\overline Z_i}
                          \quad(i\text{ in the broad prefix}).              \tag{8}
\]
The first is at most one by (7); its denominator can be evaluated via logs with the dyadic parameter in (4), and the numerator uses the exact rational excess energy. The other ratios have just been certified to lie in \([0,1]\). The trial density before acceptance is
\(\pi(x_{\rm tail})\prod_{i\text{ broad}}\exp[-\pi^2 a_i(z_i-\xi_i)^2]/Z_i(\xi_i)\).
Multiplying by (8) cancels the proposal and all scalar factors \(Z_i\), leaving exactly (1) divided by constants independent of the proposed point. Hence repeat-until-accept is exact. No oracle supplying mass, continuous random real, or rounding rule selected from an unknown parameter is needed.

The success probability of a full trial is at least a universal constant times \(1/M_{\rm tail}\). To see this, after averaging the first probability of (8) over the tail proposal, the answer is \(\sum_x e^{-\pi^2(V(x)-m)}/M_{\rm tail}\ge1/M_{\rm tail}\); multiplying by the uniform lower bound on the product of broad ratios loses only a constant. The tail truncation from the earlier forward density algorithm is therefore not used in the sampler.

## 5. Expected and capped bit complexity

The deterministic preprocessing is polynomial in the rational input sizes plus \(2^{O(d^2)}\) times such a polynomial for the parity representatives. The geometric parameters and all normalizer-ratio inputs have polynomial binary length. Within a trial, offset draws in (4) have binary lengths with polynomial moments: \(L=1/\eta\) may have large value but only its binary length is charged, and the block-count tail is uniform. Accepted scalar proposals have the same type of moment bounds since their acceptance rates are bounded below by a constant. An affine center at an earlier index may use previously drawn integer coordinates, but its bit length is polynomial in the basis data and their maximal bit length; triangular substitution adds only polynomial overhead over the \(r\) steps. The Bernoulli-comparison cost has polynomial moments in the requested precision, which has an exponentially small tail by §2. This proves a polynomial expected cost per trial apart from the stated preprocessing. As independent trials succeed with probability \(\gg M_{\rm tail}^{-1}\), their total expected cost is that per-trial expectation divided by the success probability (the stopping decision can be correlated with the cost of its own trial, but not of a fresh trial). Inserting (7) yields (2).

For a time-bounded implementation, cap the number of outer trials at \(O(M_{\rm tail}(P+1))\). Their geometric failure probability is at most \(2^{-P-2}\) with a large enough absolute constant. Cap each scalar rejection loop and the geometric block and residual loops, and each Bernoulli precision refinement, at a common \(O(P+\log(r+M_{\rm tail}+P+2))\) scale. The internal failure probabilities decay exponentially in that scale, uniformly conditional on all earlier successful choices. A union bound over the polynomial number of capped calls then makes their total failure at most \(2^{-P-1}\) (increasing the absolute constant handles products of capped loop bounds). All generated integers now have polynomial bit lengths, since the geometric block index is capped and its block width was binary input. On failure use any fixed lattice point. Coupling the capped procedure with the exact one through its first timeout proves the TV bound and (3). For a declared polynomial number of independent samples, reduce the per-sample error by the corresponding factor and use fresh bits.

## 6. Comparison and limits

The conditional scalar construction is related to [Gentry–Peikert–Vaikuntanathan](https://eprint.iacr.org/2007/432) and [Peikert's parallel sampler](https://eprint.iacr.org/2010/088). [Espitau–Wallet–Yu](https://opencryptology.org/2023/1654) give a general framework for combining Gaussian sublattice and quotient samplers, including filtrations and special cyclotomic cases. We do not claim the combination principle as new. Here the narrow quotient is handled at every width by the dimension-sensitive midpoint envelope (5)–(7), permitting an exact correction instead of assuming that every Gram–Schmidt factor is in its wide range. The fair-bit sampling construction is for a fully supplied law, with no claim that the bounded-\(d\) certificate holds on general ideal-lattice inputs to a hardness reduction. It provides neither an unrestricted classical replacement for quantum discrete-Gaussian stages, nor a decision or search algorithm for Ring-LWE.
