# Signed separation-rank and local quantum bond obstructions for supplied Ring-LWE factors

The full-dimensional code/noise tradeoff does not depend on nonnegative internal tensor weights. We prove a robust information-spectrum inequality for a general **signed** low-rank approximant. It extends the full-dimensional representation obstruction to arbitrary cancellations inside the factor trees, to the actual convolved digit law in two regimes, and to a particular local quantum tensor representation. This is a representation statement for given forward distributions, not a lower bound on general classical or quantum computation.

## 1. A signed one-shot rank inequality

Let \(P\) be a probability law on the product of two standard Borel spaces, with \(P\ll P_L\otimes P_R\). Let \(Q=\sum_{j=1}^{r}\mu_j\otimes\nu_j\) be any finite signed measure given by \(r\) signed product terms. It need not be positive or even have total mass one. Put
\[
    m=|Q|(\Omega),\qquad d_+=\sup_B[P(B)-Q(B)]
        =\tfrac12\bigl(|P-Q|(\Omega)+1-Q(\Omega)\bigr).
\]
If \(Q(\Omega)=1\), \(d_+\) is half the variation norm of \(P-Q\). For arbitrary \(Q\), if half the variation norm is at most \(\delta\), then \(d_+\le2\delta\) and \(m\le1+2\delta\). The convention allows negative entries in the reconstructed array, not just signed factors whose final reconstruction is positive.

For \(\epsilon>0,K>1,\tau>0\), write \(i_P=\log[dP/d(P_L\otimes P_R)]\). Then
\[
          P\{i_P>\log(r/\epsilon)+2\log K+\tau\}
                    \le d_++\epsilon+2m/K+e^{-\tau}.                        \tag{1}
\]
In the exact nonnegative case the usual singular-value proof also gives
\(I(P_L;P_R)\le\log\operatorname{rank}(P)\) for a finite probability matrix, not just a bound by the logarithm of its nonnegative rank. The contribution below is the absolute row/column weighting for the signed case and the spectrum-tail transfer in (1).

To prove it, choose finite dominating measures on the sides, for example
\(\Lambda_L=P_L+\sum_j|\mu_j|\) and \(\Lambda_R=P_R+\sum_j|\nu_j|\). Let \(q(x,y)\) be the product-base density of \(Q\) and let \(a(x),b(y)\) be the marginal densities of \(|Q|\). On the corresponding weighted \(L^2\) spaces consider
\[
             Tu(x)=\frac1{a(x)}\int q(x,y)u(y)\,d\Lambda_R(y)
\]
with zero used on \(a=0\). By Cauchy–Schwarz with respect to \(|q(x,y)|d\Lambda_R(y)\),
\[
       \int |Tu|^2 a\,d\Lambda_L
                \le\int\!\!\int |q(x,y)|\,|u(y)|^2d\Lambda_Rd\Lambda_L
                =\int |u|^2 b\,d\Lambda_R .
\]
Thus \(T\) is a contraction, even when the kernel is signed. For bounded \(u\) its range is in the span of the \(r\) functions \(d\mu_j/d\Lambda_L\) divided by \(a\), intersected with \(L^2(a\,d\Lambda_L)\). That finite-dimensional subspace is closed, so density of bounded functions extends the rank bound to all inputs. The finite-rank contraction has Hilbert–Schmidt squared norm at most \(r\). Its kernel relative to the two weighted measures is \(q(x,y)/(a(x)b(y))\). This kernel agrees with the finite-rank Hilbert–Schmidt kernel by testing both against bounded rectangles, which determines the integrable product measure. It follows that
\[
             \int \frac{|q(x,y)|^2}{a(x)b(y)}\,d\Lambda_Ld\Lambda_R\le r.     \tag{2}
\]
Zeros of \(a b\) may be omitted, as \(|Q|\) assigns them zero mass. Notice that we do not use the algebraic rank of \(|Q|\); taking absolute values entrywise could increase that rank arbitrarily. For the standard probability-matrix case, (2) gives the familiar order-two bound by the singular values of the normalized conditional expectation operator, and Jensen gives the corresponding mutual-information bound.

By (2), the \(|Q|\)-mass of \(\{|q|/(a b)>r/\epsilon\}\) is at most \(\epsilon\). On each side, exclude a \(P\)-null support of the singular part of the respective \(|Q|\) marginal and the region where its density relative to the corresponding \(P\) marginal exceeds \(K\). The resulting \(P\) mass loss is at most \(2m/K\). On the surviving rectangle, that part of \(|Q|\) below the ratio cutoff is dominated by \((r/\epsilon)K^2 P_L\otimes P_R\). Let \(H\) be the event on the left of (1); its \(P_L\otimes P_R\) mass is at most \((\epsilon/r)K^{-2}e^{-\tau}\). On the part of \(H\) in the rectangle, use \(P(B)\le Q(B)+d_+\le |Q|(B)+d_+\). Putting the three excluded masses and the ratio bound together gives (1).

The exact probability-case operator and singular values have classical precedents; see [Asoodeh–Alajaji–Linder](https://mast.queensu.ca/~communications/Papers/max-cor-mi-priv-cwit15.pdf). The [positive-mixture spectrum lemma](ring-lwe-critical-product-mixtures.md) instead bounded its approximating density by posterior mixture labels. Inequality (1) removes that positivity condition on the final approximation itself.

## 2. Consequence for the full-dimensional linear-basis tradeoff

Use the model of the [basis-independent tradeoff](ring-lwe-basis-independent-code-noise-width.md): dyadic \(n\), any odd prime \(q\) including growing primes, fixed \(1\le k<\ell\), independent uniform public \(A\), and a common fixed-compact positive heat interval. Work with the full conditional digit arrays at fixed arbitrary phases. With probability \(1-O(n^{-1/2})\) in \(A\), in **every** invertible finite-field basis and common subcubic coordinate tree there is a cut at which either the uniform code indicator's mutual information or the transformed noise's mutual information is at least \(c n\). The same holds, with a third candidate factor, when the noiseless code and the noise are put in two different bases and the joining linear relation is represented on the common tree with paired coordinates. This is the earlier structural theorem; no new probability exceptional set is needed here.

At a cut of the uniform code (or the uniform transfer graph law), \(i_P\) is exactly constant on its support, equal to the cut information. For the noise, for constants \(a_*,b_*>0\) uniformly independent of \(q\) and of phases, each scalar mass times \(q\) lies in \([a_*,b_*]\). In any invertible basis its full density relative to uniform lies between \(a_*^N\) and \(b_*^N\), \(N=\ell n\), and both projected densities relative to uniform are at least \(a_*^N\). Hence \(i_P\le C N\), with \(C\) independent of \(q\), even though \(i_P\) can be negative. If \(\mathbb E_P i_P\ge c n\), then
\[
                     P\{i_P> c n/2\}\ \ge\ c/(2C\ell).
\]
Indeed \(\mathbb E_P i_P\le c n/2+C N P\{i_P>c n/2\}\). Both cases therefore give a constant positive mass at a linear-order information level.

Choose a sufficiently small fixed \(\delta_0>0\) and fix \(\epsilon,1/K,e^{-\tau}\) sufficiently small in (1), using \(m\le1+2\delta_0\). Then for any approximate factor of half-variation error at most \(\delta_0\), its ordinary signed separation rank must be \(\exp(\Omega(n))\) on at least one common tree cut for at least one of the required factors. In particular **arbitrary signed contractions inside the factor representation** do not evade the obstruction: a tensor tree with bond size \(r\), of any real or complex entries, gives a separated expansion of length at most \(r\) across that one edge. For a genuinely complex reconstructed table, its real part is a real signed expansion with length at most \(2r\) and no larger approximation error; the constant factor does not affect the conclusion. For exact factor arrays this follows independently from the ordinary probability-rank bound, but (1) also covers a constant approximation error and negative reconstructed values.

There is a restricted local quantum version. Across a cut let a pure shared state have Schmidt rank \(D\), with any extra ancillary registers assigned entirely to the two indicated sides. Each side may apply any local POVM to yield its own classical outcome, without communicating across that cut during the readout. With Schmidt form \(\sum_{i=1}^D \sqrt{\lambda_i}\,u_i\otimes v_i\), the probability matrix is a sum of at most \(D^2\) products, by multiplying out the two local matrix elements at indices \(i,j\). Its real matrix rank is therefore at most \(D^2\), since complex and real ranks coincide for the resulting real matrix. This is the elementary rank bound underlying the more general psd-rank framework of [Jain–Shi–Wei–Zhang](https://www.comp.nus.edu.sg/~rahul/allfiles/QStateGen.pdf). Thus readout of a pure quantum tensor tree (or a local purification with the stated Schmidt bound) cannot approximate every required factor on the common tree with subexponential bond. The conclusion does not cover general mixed states with unbounded shared classical randomness, communication across the cuts, nor arbitrary quantum circuits or algorithms. It is not a comparison of P, BPP and BQP for Ring-LWE.

## 3. A signed strengthening at the critical Shannon window

There is also a different application to the **already convolved** known forward law, avoiding an inference from factor complexity to the output factorization. Work under the [full-row Shannon critical result](ring-lwe-critical-product-mixtures.md), fixed odd prime \(q\), \(k<\ell\), equal scalar wrapped heat time, and normalized window position \(z_n\to z\). Put
\[
       s_n=\sqrt{\ell n\operatorname{Var}[-\log p_U(J)]}.
\]
For a nontrivial complete-row cut let \(r_\delta^{\rm sign}(A)\) be the least length of a signed product expansion with **total mass one** and half-variation error at most \(\delta\) from the given forward law (the infimum can be used if necessary). The continuous result has exactly the prior one-product success threshold:
\[
 \liminf_{\Pr(A)}\frac{\log r_\delta^{\rm sign}(A)}{s_n}
                 \ge [z-\mathsf N^{-1}(\delta)]_+,\qquad 0<\delta<1,         \tag{3}
\]
where the probabilistic liminf means the probability of any fixed undershoot tends to zero. If total mass is not stipulated, the same lower bound holds with \(2\delta\) instead, for \(\delta<1/2\). For \(\delta>\mathsf N(z)\) the same explicit positive rank-one phase reference works with high probability.

For the proof recall the matched log-likelihood property from that note. The two proper complete-row marginals are exponentially close in TV to their respective phase references. Let \(T=(\ell-k)n\log q-\sum [-\log p_U(J)]\) on a true draw. The full density ratio to the phase reference is at least \(e^T\), contributed by the stipulated generating term. At \(\gamma=12\log n\), the log of each marginal ratio is at most \(\gamma\) off an exponentially small probability under the true joint distribution, for typical \(A\). Thus the cut information density is at least \(T-2\gamma\) there. Apply (1) with \(\epsilon=e^{-\gamma}, K=e^\gamma,\tau=\gamma\). The variation \(m\) of the competing signed approximation is at most \(1+2\delta\). This gives \(\Pr(T>\log r+6\gamma)\le d_++o(1)\) for all such approximations on those same good designs. The scalar CLT gives (3), using the appropriate bound on \(d_+\). No restriction on the signs, component shape, or Gaussianity of the factors is used. Since \(s_n\asymp\sqrt n\), below the TV profile this rules out polynomial signed rank, not only polynomial mixture rank. The result is restricted to whole-row cuts; the earlier sharp linear-in-\(n\) exponent for signed \(L^2\) rank uses a different norm and a different window.

## 4. The actual convolved digit law in arbitrary linear coordinates

The factor obstruction in §2 does not automatically lower-bound a representation of the final convolution. That stronger statement does hold in two regimes at **fixed** odd prime \(q\), by a separate argument. We include it because it permits a common loophole in principle: eliminate the uniform code direction first and only then attempt to factor the remaining actual law.

Use the same fixed \(k,\ell\) model. At each phase \(\phi\), let \(P_\phi\) be the actual digit law \(U_C+J\), where \(U_C\) is uniform on the supplied grid image. We allow either:

* the full \(N\)-dimensional digit array in any invertible finite-field linear coordinates; or
* the induced digit law on the full quotient by \(C\), in any linear coordinates on that quotient.

A signed approximation may choose its linear basis, its subcubic tree, and its factors separately at each phase. Measure its error by the average, under the given phase law, of half the variation norm from the corresponding true digit array. For some fixed \(\delta_0>0\), with probability \(1-e^{-\Omega(n)}\) over the public design, no such representation with average error at most \(\delta_0\) can have a uniform bond bound smaller than \(\exp(c \sqrt n)\) at the finite Shannon window of §3. If \(\ell(\log q-H(J\mid U))-k\log q\) is positive by a fixed margin instead, the bound is \(\exp(cn)\). Constants may depend on the chosen finite window position or fixed margin. This is an actual output representation result, not just a tradeoff for separately represented factors. Local quantum readout with a uniform pure Schmidt-bond budget is covered through the same elementary \(D^2\) rank bound.

Here is the proof. On an exponentially likely event \(C^\perp\) has no nonzero word with support at most \(c_0 n\). For a fixed nonzero word the dimension of its generated ideal is at least \(c_q n\), since for fixed odd \(q\) the common irreducible degree is \(\operatorname{ord}_{2n}(q)=\Theta_q(n)\). Thus its probability to belong to \(C^\perp\) is at most \(q^{-k c_q n}\); the count of words with support at most \(c_0 n\) is \(e^{o_{c_0\downarrow0}(n)}\) by the binomial entropy bound. This proves the event by taking \(c_0>0\) small. It requires no typical phase assumption.

For any onto linear marginal of rank \(s\), the Fourier modes pull back injectively to the original \(N\)-dimensional alphabet. Its nonzero Fourier coefficients vanish unless that pullback lies in \(C^\perp\), and in that case have modulus at most \((1-a_*)^{c_0 n}\) for a fixed \(a_*>0\). This follows from the scalar uniform component of weight \(a_*\) granted by the positive floor \(p_{\phi_i}(j)\ge a_*/q\), and the nonzero mode support lower bound. The assertion is simultaneous over all linear marginals and all phases, and applies to linear marginals of the quotient by composing maps. Consequently for \(s\le s_0=\lfloor c_1 n\rfloor\), with \(c_1>0\) sufficiently small, the density of each such marginal relative to its uniform digit law is between \(1-e^{-c_2 n}\) and \(1+e^{-c_2 n}\) pointwise, since the sum of the at most \(q^s-1\) error terms is bounded by \(q^s(1-a_*)^{c_0 n}\).

For every chosen tree, recursively cut components at balanced edges until their remaining pieces have at most \(s_0\) leaves. There are only a bounded number \(h_0\) of splits, uniformly over trees and phases, since any final piece has more than \(s_0/3\) leaves and there are at most \(\ell n\) leaves in total. The quotient has at least \((\ell-k)n\) leaves, so there is a split after taking \(c_1\) sufficiently small. At a split \(H\to H_1,H_2\) put \(i_{\rm loc}=\log[p_H/(p_{H_1}p_{H_2})]\), evaluated at coordinates of a true draw in that component. Positivity of all tables makes the log well defined. These local information densities telescope:
\[
        \sum_{\text{splits}} i_{\rm loc}
              =\log p_{\rm all}-\sum_{\text{final pieces}}\log p_{\rm piece}
              =\log(q^{d_{\rm all}}p_{\rm all})+O(e^{-c_2 n}).               \tag{4}
\]
Here \(d_{\rm all}\) is the dimension of the represented digit alphabet. The last equality uses the pointwise uniformity of the small marginals, not just a mean entropy bound.

At a true draw of the known noise and uniform grid shift, the full digit density to uniform is at least \(q^{(\ell-k)n}K_\phi(J)=e^T\), by its generating term. This is also true of the quotient density to its own uniform law: its mass at the noise quotient is at least \(K_\phi(J)\), and there are at least \(q^{(\ell-k)n}\) quotient values. These inequalities are exact even if some designs are rank deficient. Thus the sum in (4) is at least \(T-o(1)\). In the finite Shannon window choose any fixed \(a>0\); \(\Pr(T>a\sqrt n)\) has a positive limit. In the fixed-margin regime choose \(a>0\) sufficiently small that \(\Pr(T>a n)\to1\). Both statements use the supplied scalar source and follow from the CLT or from concentration, and these probabilities are independent of the design. Write \(b_n=a\sqrt n\) or \(a n\) as appropriate so that \(\Pr(T>b_n)\) is bounded below by some fixed \(p_0>0\).

A bond of size \(r\) at an original full cut also bounds the signed rank of the projected local approximation across the corresponding child pieces: taking marginals is a linear map on each side and never increases the separation rank. The projected half-variation error at each phase is at most the full error \(\delta_\phi\). Apply (1) at each of the at most \(h_0\) local cuts with threshold \(\log r+\log(1/\epsilon)+2\log K+\tau\), and use \(d_+\le2\delta_\phi,m\le1+2\delta_\phi\). If all bonds are at most \(\exp(b_n/(2h_0))\), the event \(T>b_n\) forces at least one such local threshold crossing by (4), for all large \(n\). Summing the \(h_0\) bounds and averaging over phases then makes its probability at most
\[
         h_0[\,2\mathbb E_\phi\delta_\phi+\epsilon+
                     2(1+2\mathbb E_\phi\delta_\phi)/K+e^{-\tau}\,].
\]
Select the fixed error budget and the three displayed slack constants small relative to \(p_0/h_0\). This contradicts the positive lower bound for the same event and proves the claim. It is the use of likelihood tails, not just the order-\(\sqrt n\) mutual information, that preserves a constant approximation tolerance in the critical regime. The bound does not assert the exact largest allowable error for all trees; the sharper \(\mathsf N(z)\) threshold in §3 concerned complete-row cuts without this tree argument.

The underlying code/noise tradeoff is directly in the full standard same-width dyadic digit model at one input column, while the critical signed bound compares only the fully given forward joint law and one explicit reference. Neither is a search-to-decision or hardness reduction. In particular no independent implication about unrestricted classical solution, quantum solution, or actual cryptographic parameters follows from these restricted rank bounds.
