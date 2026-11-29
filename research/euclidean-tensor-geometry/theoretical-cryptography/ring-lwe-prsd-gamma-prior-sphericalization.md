# A one-batch spherical comparison for the PRSD shifted-chi-square prior

[Peikert–Regev–Stephens-Davidowitz (PRSD), Theorem 6.2 and Corollary 7.3](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) pass from a random elliptical Ring-LWE error law to fixed spherical error at a cost containing the fourth root of the field degree. We give a different **positive, forward** comparison for their actual random prior. It does not need to work conditionally on an unknown width vector. A single nonnegative probability law added to the entire batch suffices. The spherical width cost is independent of the field degree apart from logarithms, and there is no increase in the number of input rows for this comparison.

The application below is a strengthening of the **spherical hardness implication** of PRSD under its oracle and quantum outer reduction. It is not a classical hardness proof or a Ring-LWE decision or search algorithm without an oracle. No property of a concrete scheme, implementation, or parameter set is used.

## 1. Batch comparison with an explicit error bound

Let the canonical Euclidean space of an arbitrary degree-\(n\) number field have \(m\) places, of real dimensions \(h_j\in\{1,2\}\), so \(\sum_j h_j=n\). Work in orthonormal real coordinates, including the scale \(\sqrt 2\) on each complex coordinate. Fix a batch size \(\ell\ge1\), prior scale \(\alpha>0\), public \(f>0\), and \(x\ge1\), and put
\[
  k_j=h_j\ell,\quad
  s_0^2=\frac{\alpha^2 f^2}{4\pi},\quad
  \theta_j=\frac{\alpha^2}{4\pi^2h_j},\quad a_j=\frac{h_j}{2},\qquad
  B=\frac{\alpha^2}{4\pi^2}\big(\sqrt{2\ell x}+x\big).
  \tag{1}
\]
Read \(\mathrm{Gamma}(a,\theta)\) as shape \(a\) and scale \(\theta\). Define \(P\) to be the exact unwrapped marginal law of the errors of \(\ell\) rows from PRSD Definition 6.1: independently over places draw \(V_j\sim\mathrm{Gamma}(a_j,\theta_j)\); conditionally on all the \(V_j\), draw the \(k_j\)-dimensional block independently with law \(N(0,(s_0^2+V_j)I_{k_j})\). In particular the **same** \(V_j\) is used for all rows at its place.

The normalization follows directly from PRSD's \(D_r\) convention (density proportional to \(\exp(-\pi\|y\|^2/r^2)\)). At a place \(j\), the squared width is \(\alpha^2(f^2+Z_j)/(2)\) with \(Z_j=\chi_{h_j}^2/(2\pi h_j)\); the conditional variance per real orthonormal coordinate is the squared width divided by \(2\pi\). This gives (1), with \(V_j=\alpha^2\chi_{h_j}^2/(8\pi^2h_j)\). Permuting coordinates to group all observations from one place is an orthogonal reindexing, not a change of torus or field embedding.

**Theorem.** There is an explicit probability law \(Q\), depending only on \((h_j),\ell,\alpha,f,x\) and the given Euclidean coordinates, independent of the input batch and all its latent parameters, such that
\[
   \operatorname{TV}\big(P*Q,N(0,(s_0^2+B)I_{n\ell})\big)
        \ \le\ m\,e^{-x}/x.
   \tag{2}
\]
In fact \(Q\) is a product across place blocks, but in general not across rows of each block. It has an elementary classical sampler with expected arithmetic work polynomial in \(n,\ell\), and a finite-bit version described below. One may take any larger \(B\) with the same guarantee, either directly or by adding a further independent Gaussian.

Equation (2) holds after adding **any** deterministic batch of signals and passing to **any** their common quotient torus, by translation and the data-processing inequality. It also holds jointly with any public random design and any randomly drawn signal parameters, if the stated error law is independent of them; average the same conditional bound. It is not a bound uniform in fixed values of the widths \(V_j\).

## 2. The positive correction

For dimension \(k\), write \(g_B\) for the \(N(0,B I_k)\) density. Let \(L_{a,\theta}\) be the law of \(N(0,V I_k)\) averaged over \(V\sim\mathrm{Gamma}(a,\theta)\), and set \(L_{0,\theta}\) to the point mass at zero. With \(\widehat\mu(u)=\int e^{i\langle u,z\rangle}\,d\mu(z)\),
\[
    \widehat L_{a,\theta}(u)=(1+\theta\|u\|^2/2)^{-a}.
\]
Thus \(L_{a,\theta}*L_{1-a,\theta}=L_{1,\theta}\) for \(0<a\le1\). Introduce the signed density
\[
  M(z)=g_B(z)-\frac{\theta}{2}\Delta g_B(z)
      =g_B(z)\Big(1+\frac{k-\|z\|^2/B}{t}\Big),\qquad t=2B/\theta.
  \tag{3}
\]
Its mass is one and \(\widehat M(u)=(1+\theta\|u\|^2/2)\widehat g_B(u)\). Hence \(L_{1,\theta}*M=g_B\) as finite signed measures. This also explains the use of \(L_{1-a,\theta}\) for real places: completing the shape to 1 avoids a fractional differential operator.

The negative mass of \(M\) equals
\[
    \beta(k,t)=\frac{1}{t}\mathbb E (U-k-t)_+,\qquad U\sim\chi_k^2 .
    \tag{4}
\]
Use the genuine probability density \(M_+/(1+\beta)\), and choose block \(Q_j=L_{1-a_j,\theta_j}*[M_+/(1+\beta)]\) using block parameters \(k_j,\theta_j\). The total mass \(1+\beta\) and the positive/negative supports in (3) give exactly
\[
   \tfrac12\left\|M_+/(1+\beta)-M\right\|_1=\beta.
   \tag{5}
\]
Convolving by the independent base Gaussian and \(L_{1,\theta}\) cannot increase this norm. Therefore the corrected **positive** block law is at TV at most \(\beta(k,t)\) from \(N(0,(s_0^2+B)I_k)\).

Here is an explicit tail estimate, including the overshoot needed in (4). Let \(t_0=2\sqrt{kx}+2x\) and \(\lambda=\sqrt{x}/(\sqrt{k}+2\sqrt{x})\). The chi-square moment generating function gives
\[
 \log\mathbb E e^{\lambda(U-k)}
 =\frac{k}{2}[-\log(1-2\lambda)-2\lambda]
 \le \frac{k\lambda^2}{1-2\lambda}
 =\lambda t_0-x.
\]
The inequality is the power series with \(1/r\le1/2\) for \(r\ge2\). For any \(t\ge t_0\), integrate the bound
\(\Pr(U-k>t+v)\le e^{-x-\lambda(t-t_0)-\lambda v}\) over \(v\ge0\). Since \(\lambda t\ge\lambda t_0\ge x\),
\[
                      \beta(k,t)\le e^{-x}/x .
  \tag{6}
\]
The value of \(B\) in (1) ensures \(2B/\theta_j\ge2\sqrt{k_jx}+2x\) for both kinds of places. The source errors are a product across places **after averaging** the independent \(V_j\). Within each block the density is the Gamma mixture in all \(k_j\) coordinates jointly, never a product over rows. The independent correction leaves that between-place product intact. The product TV bound obtained by telescoping the \(m\) **whole-block** laws now proves (2).

This also identifies the exact signed correction in one complex place: its source transform is nowhere zero, so the unique finite signed additive factor to the prescribed Gaussian is (3). Its negative tails rule out exact additive conversion on the unwrapped space at any finite \(B\). This observation is not a claim about exact conversion on a quotient or about optimality of (2).

## 3. Classical sampling and precision

To sample \(M_+/(1+\beta)\), propose \(z\sim N(0,B I_k)\) and accept it with probability
\[
       \frac{(1+(k-\|z\|^2/B)/t)_+}{1+k/t}.
\]
The expected number of proposals is at most \(1+k/t\). One uses standard normal coordinates for this weight, so \(\|z\|^2/B\) is the squared norm of the proposed standard normal. The additional real-place term is just \(\sqrt{\theta/2}\,|G|G'\), with \(G,G'\) independent standard normal scalar and \(k\)-vector. It is zero for complex places. Every draw uses fresh randomness independent of the input.

For the finite-bit interpretation, fix a full-rank torus basis and write its real coordinate matrix from the canonical Euclidean coordinates as \(T\). Specify the output to be rounded modulo one at a dyadic grid of step \(2^{-b}\) in these coordinates, and let \(\epsilon'>0\) be the additional numerical error budget. The width and basis are given to precision polynomial in their standard bit data and the requested number of bits, as in PRSD's high-precision convention. More explicitly the following argument works with certified bounds for \(\|T\|_{\rm op}\), all row norms of \(T\) bounded away from zero by positive supplied lower bounds, and positive lower and upper bounds on widths, the logarithms of the bounds being included in the input size. No exact real-valued TV approximation by a discrete output is assumed.

Cap the rejection trials at \(O((1+k/t)\log(m/\epsilon'))\) per block; failure costs \(O(\epsilon')\) by a union bound. With the resulting polynomial number of scalar draws, couple to the ideal sampler using the same uniform random numbers. Truncate uniform seeds away from the endpoints by a fraction of the allocated error divided by the number of draws and compute the normal quantile (or Box–Muller variables on this truncated domain) to enough bits. The derivative bounds of these elementary functions on the truncated domains, the squared norm and clipping in the acceptance test, and the bounds on \(T\) and on the widths have logs polynomial in the input size and \(\log(1/\epsilon')\). A discrepancy in a rejection decision then costs at most the uniform seed's probability of an interval about the ideal threshold; make the sum of those probabilities \(O(\epsilon')\). Otherwise, before rounding, the result of this coupled computation can have any prescribed coordinate error \(\delta>0\) in time polynomial also in \(\log(1/\delta)\); allow input coordinates to have that same precision, using \(\delta\) for their combined error with the correction.

A wrapped real Gaussian of standard deviation \(s\) has Lebesgue density at most \(1+2/(\sqrt{2\pi}\,s)\): two terms adjacent to its center are at most \(1/(\sqrt{2\pi}s)\) each, and each of the two remaining monotone tails is bounded by the corresponding one-sided integral. Consequently under the spherical target, each output torus coordinate, even after a fixed translation, has density at most \(1+2/(\sqrt{2\pi}\sqrt{s_0^2+B}\|T_i\|)\) where \(T_i\) is the corresponding row. Under Haar the bound is 1. It follows that the probability of **any** output coordinate approaching a grid boundary by \(\delta\) is \(O(n\ell 2^b C\delta)\) under the target or Haar, where \(C\) is the maximum of those density bounds and 1. Under the exact corrected alternative add the bound from (2) for this one event. Choose \(\delta\) so the displayed bound is \(O(\epsilon')\). Thus the total error at the rounded interface is at most twice (2) plus \(O(\epsilon')\), preserving polynomial bit complexity and negligible error in the stated regime. Exact Haar preservation below refers to the continuous ideal law; the discretized simulator uses this bound. The accompanying verification script only checks scalar identities and synthetic moment/tail fixtures; it is not a reduction implementation.

## 4. Consequence for the specified hardness implication

Let the PRSD source input be an \(\ell\)-row batch with a uniform common parameter as in Definition 2.15, and with a single independent error law drawn from Definition 6.1. Add \(Q\) to the response torus coordinates. On the source Ring-LWE alternative the output law is within (2) of spherical Ring-LWE with width
\[
   \xi_\star=\alpha H,\qquad
   H^2=\frac{f^2}{2}+\frac{\sqrt{2\ell x}+x}{2\pi}.
   \tag{7}
\]
The bound holds jointly with the untouched public coefficients. On the source null, the entire response is Haar, independent of the coefficients, so an independent shift, even one correlated across output rows, leaves the **joint** null unchanged. A spherical decision oracle of advantage \(d\) at \(\xi\ge\xi_\star\) therefore gives an oracle of advantage at least \(d-m e^{-x}/x\) in the random-prior problem, using the same \(\ell\) source rows and a single spherical oracle call. Larger \(\xi\) is obtained by an extra independent spherical Gaussian. The decision statements all have exactly the same sample-count meaning on alternative and null.

For an explicit asymptotic choice take
\[
     x(n)=\lceil\log_2(n+2)\rceil^2,\qquad f(n)=\sqrt{x(n)},\qquad
     1\le\ell(n)\le n^D
\]
with fixed \(D\). This \(f\) meets Definition 6.1 and (2) is negligible. Formula (7) gives
\[
   H=\Theta\big(\log n+\ell^{1/4}\sqrt{\log n}\big).
   \tag{8}
\]
For any \(\alpha\in(0,1)\) satisfying the \(\alpha q\ge2\omega(1)\) assumption of Theorem 6.2 and any target \(\xi\ge\alpha H\), the theorem can use the newly constructed oracle. In particular set \(\alpha=\xi/H\) when \(0<\xi/H<1\) and \(\xi q/H\ge 2\omega(1)\). The resulting bound is the one from Theorem 6.2 with that substitution, namely
\[
 \gamma=\max\left\{
       \eta(I)\frac{\sqrt2}{\xi}H\,\omega(1),\
       \frac{\sqrt{2n}}{\lambda_1(I^\vee)}
       \right\}.
 \tag{9}
\]
The separate factors represented by \(\omega(1)\) can be chosen slowly divergent, subject to the cited theorem's hypotheses. The outer quantum reduction and its other representation and oracle assumptions stay exactly as in that theorem. The improvement relative to Corollary 7.3 is the replacement of its factor \((n\ell/\log(n\ell))^{1/4}\omega(\sqrt{\log n})\) in the **spherical comparison** by (8), and similarly in the sufficient lower bound on \(\xi q\). In particular when \(\ell=O(1)\) the new comparison costs only \(O(\log n)\), and for growing polynomial \(\ell\) it costs \(\ell^{1/4}\) times logarithmic factors, without the field-degree fourth root. The term \(\sqrt{2n}/\lambda_1(I^\vee)\) is unaltered, so a matching improvement of the maximum is not asserted when that term already dominates.

**Oracle composition matters.** Our oracle satisfies exactly the *average-case* decision promise from Theorem 6.2. That theorem is then used as a black box; we do not compare adaptive transcripts to spherical ones query by query under a conditional or modified prior. For \(J\) independent fresh standard batches with fresh latent widths and fresh corrections, a direct distribution comparison does cost at most \(J\) times (2). For multiple samples sharing one latent width across distinct invocations there is no such product claim: applying a single kernel designed for the whole larger batch is a different guarantee. This neither removes the original quantum step nor implies an algorithm for ordinary Ring-LWE decision or search. It gives no improvement for the fixed arbitrary unknown ellipse of PRSD Lemma 7.2 and no transfer for an arbitrary non-Gamma prior, a discrete error substituted directly for Definition 6.1, or a prior dependent on public coefficients.

## 5. Position relative to earlier work

* PRSD Definitions 2.15 and 6.1 provide the exact independent-across-places / shared-within-batch prior, Lemma 7.2 is a different comparison uniform over a fixed unknown width vector, and Corollary 7.3 uses that uniform comparison. See also [LPR, Claim 5.15 and Lemma 5.16](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) for the probability-transfer method underlying that step.
* [The previous centered compensation argument](ring-lwe-prsd-centered-spherical-comparison.md) retains the fourth root of \(n\ell\) by comparing the common auxiliary law to a chosen *conditional* ideal law. [The deterministic Gaussian approximation](prs-width-prior-gaussian-approximation.md) concerns TV of the unmodified source after variance retuning, not a separately sampled non-Gaussian addition. Neither implies (2).
* Resolvent identities and deconvolution by a signed differential kernel are classical, as is the [Laurent–Massart chi-square tail bound, Lemma 1](https://doi.org/10.1214/aos/1015957395). The point here is that clipping the small **negative mass**, rather than changing the latent variance or conditioning on it, gives a forward positive kernel for the exact hardness prior and directly yields (7)–(9). The theorem does not claim optimal spherical width or priority over unpublished work.
