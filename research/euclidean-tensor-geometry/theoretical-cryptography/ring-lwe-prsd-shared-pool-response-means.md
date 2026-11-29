# One spherical stock for simultaneous nearby-width response means

Many prescribed Gaussian widths may feed the same bounded test. If only its acceptance probabilities are needed, evaluating it on a separate set of fresh batches at every width is not necessary. We show that one scored pool at the original spherical width suffices for **all** declared one-place widenings up to a constant variance factor. The cost of the expensive response calls is logarithmic, rather than linear, in the number of declared widths and places. We give the exact price in target accuracy for an unrestricted score receiving only this spherical input, including the critical logarithm where the likelihood ratio first loses its second moment.

This is a calculation for known forward models. It cannot answer an oracle call that requires an actual independent draw from a widened law, and does not determine an unknown shift, label or width. The bounded test still has to be supplied. No consequence about recovery, a Ring-LWE solver, or the outer quantum step is claimed.

## 1. Common score and the continuous experiment

An input consists of a finite list of pairs \((i,h)\), with \(1\le h\le H\), and a fixed supplied response interface. Its initial input \(X\) has a spherical Gaussian law \(Q_0\); divide its coordinates into any number of declared orthogonal blocks. At \((i,h)\), change the covariance only in block \(i\), multiplying it by \(h\); denote this law by \(P_{i,h}\). Block \(i\) has dimension \(2\alpha\), with integer \(\alpha\ge1\); unequal block sizes bounded by \(2\alpha\) give the same upper bound using this largest \(\alpha\). An example is one complex canonical place over \(\alpha\) independent rows, or a pair of real coordinates; the Gaussian comparison itself does not require a field. Write \(U_i\) for half the squared Euclidean norm of block \(i\), divided by the baseline component variance. Under \(Q_0\) each \(U_i\) has \(\Gamma(\alpha,1)\) law. The likelihood weight for a changed block of dimension \(2\alpha\) is
\[
              w_h(U)=h^{-\alpha}\exp[(1-h^{-1})U].                          \tag{1}
\]
The response to \(X\) is a bit \(B\) with conditional mean \(F(X)\in[0,1]\). Each response uses fresh coins. Any fixed auxiliary random processing of \(X\) can be included in that conditional response, provided it is the **same kernel** for every requested width and place. In particular the bit law need not be smooth or computable from one or two moments. The requested means are \(p_{i,h}=\mathbb E_{P_{i,h}}F(X)\).

Let \(\Gamma\) be the number of declared pairs, \(0<\epsilon,\delta\le1/8\) the additive-error and failure goals, and \(\ell_\epsilon=\log(e/\epsilon)\). In the access model where each scored observation has \(X\) drawn from \(Q_0\), one pool of at most
\[
 \begin{cases}
 O_{\alpha,H}(\epsilon^{-2}), &1\le H<2,\\
 O_\alpha(\epsilon^{-2}\ell_\epsilon^\alpha),&H=2,\\
 O_{\alpha,H}(\epsilon^{-H}\ell_\epsilon^{(H-1)(\alpha-1)}),&H>2
 \end{cases}
                   \quad\text{times }\log(2\Gamma/\delta)                   \tag{2}
\]
scored observations estimates all the means to additive error \(\epsilon\) simultaneously, with probability \(1-\delta\). As \(\epsilon\to0\), these rates in \(\epsilon\), including the stated logarithmic powers, are necessary already for one fixed requested endpoint \(h=H\), up to constant factors and the displayed confidence factor, when the score is unrestricted and the observation model returns a scored baseline draw. The lower bound counts draws from that observation model, not arbitrary point queries to a score or arbitrary alternate-design draws. Unlimited baseline prescreening with a separate accounting for only the points selected for scoring is not the same resource model.

## 2. One pool and the sharp continuous upper bounds

Generate independent scored pairs \((X_j,B_j)\) from the spherical law, scoring each **only once**. For a fixed block and width use the empirical mean of \(B_j w_h(U_i(X_j))\) after retaining the energies \(U_i\le L\). One may replace the hard retention factor by \(\chi_L(u)=1\) for \(u\le L\), \(\chi_L(u)=0\) for \(u\ge L+1\), and linear between. This changes neither bound. The bias is at most \(P_{i,h}(U_i>L)\) by (1). For a block of dimension \(2\alpha\), under the changed law \(U_i/h\sim\Gamma(\alpha,1)\). A smaller shape is stochastically dominated by this one (add an independent gamma of the missing shape). For fixed \(\alpha,H\), the common choice
\[
            L=H\big(\ell_\epsilon+(\alpha-1)\log\ell_\epsilon+C_{\alpha,H}\big)
\]
makes every bias at most \(\epsilon/4\); use the integer-shape formula \(\Pr[\Gamma(\alpha,1)>z]=e^{-z}\sum_{j=0}^{\alpha-1}z^j/j!\). The clipped summand is nonnegative and bounded by \(M=\exp((1-1/H)(L+1))\). Its second moment is at most a constant times
\[
                 1+\int_1^{L+1} x^{\alpha-1}e^{(1-2/H)x}\,dx .
\]
For smaller shapes use the same upper density power on \(x\ge1\), and bound the contribution of \([0,1]\) by a constant.
For \(H<2\) this is bounded, for \(H=2\) it is \(O_\alpha((1+L)^\alpha)\), and for \(H>2\) it is \(O_{\alpha,H}((1+L)^{\alpha-1}e^{(1-2/H)L})\). Apply Bernstein to each estimate with sample count \(C(V/\epsilon^2+M/\epsilon)\log(2\Gamma/\delta)\), where \(V\) bounds the second moment, and take a union over the declared list. The quantities \(B_j\) in different estimates can be exactly the same; their dependence across estimates does not enter this argument. Evaluating the displayed weights is additional ordinary arithmetic, not an additional test call.

There need not be a finite width list known before the scored pool is generated. If desired, predeclare a width interval for each block and compute the estimates on a fine mesh. The actual means are Lipschitz in \(\log h\), uniformly over all bounded scores. Differentiating the likelihood gives derivative \(\mathbb E_{P_{i,h}}[F(U_i/h-\alpha)]\) (the second moment is finite locally, which justifies differentiation), of magnitude at most \(\sqrt\alpha\). A mesh of spacing \(O(\epsilon/\sqrt\alpha)\) in log variance thus gives a simultaneous approximation to every width in that interval, with the number of mesh points entering only the confidence logarithm. This is about the number of scored samples, not the time to list or evaluate all estimates. Repeated response comparisons that change the kernel are not automatically covered.

## 3. Why the critical price for a spherical-only access model cannot improve

For one requested width \(H\), compare two fixed bit-mean functions \(F_0,F_1\), with \(F_0=1/2\) and \(F_1=1/2+u(X)\) for \(0\le u\le1/4\). Conditional on the raw sample, the one-observation KL divergence in direction \(0\) to \(1\) is at most \(C u(X)^2\), by direct evaluation of the Bernoulli KL. The raw law is identical under both hypotheses. An estimate correct to \(\epsilon\) under both with probability \(1-\delta\), when the target means differ by \(4\epsilon\), distinguishes the hypotheses. Binary data processing forces transcript KL at least \(c\log(1/\delta)\) for \(\delta\le1/8\). A deterministic bound of \(m\) scored draws gives KL at most \(Cm\mathbb E_{Q_0}u(X)^2\); the same argument with sequential conditional KL bounds counts the expected number of draws under \(F_0\) at an integrable stopping time.

* If \(H<2\), take \(u=4\epsilon\) for sufficiently small \(\epsilon\).
* If \(H=2\), put \(L_0=2\log(1/\epsilon)\) and \(V_0=\mathbb E_{Q_0}w_H(U)^2\mathbf 1_{U\le L_0}\). The integral evaluates to \(2^{-2\alpha} L_0^\alpha/(\alpha\Gamma_{\rm Euler}(\alpha))\), where \(\Gamma_{\rm Euler}\) is the gamma function. Use \(u=4\epsilon w_H(U)\mathbf1_{U\le L_0}/V_0\). The maximum is \(O_\alpha(1/V_0)\le1/4\) for small enough \(\epsilon\); the effect on the target expectation is exactly \(4\epsilon\) and the one-draw KL is \(O_\alpha(\epsilon^2/V_0)\).
* If \(H>2\), choose \(L_0\) with \(P_{i,H}(U_i>L_0)=16\epsilon\) and use \(u=\tfrac14\mathbf1_{U_i>L_0}\). The KL is then \(O(Q_0(U_i>L_0))\). The gamma tail formula gives \(L_0/H\sim\log(1/\epsilon)\) and
  \[
          Q_0(U_i>L_0)=\Theta_{\alpha,H}\!
             \left(\epsilon^H\ell_\epsilon^{-(H-1)(\alpha-1)}\right),
  \]
  by comparing the \(e^{-L_0}\) and \(e^{-L_0/H}\) factors and the respective polynomial prefactors. The effect on the target mean is again \(4\epsilon\).

This proves the precise endpoint rates in (2). The endpoint \(H=2\) is not captured by a lower bound that varies the test only on one far tail.

## 4. A supplied discrete Gaussian lattice stock

Let \(\Lambda\) be a supplied full Euclidean lattice (e.g. a fractional ideal in its canonical real Euclidean metric). In this section \(r>0\) denotes its **baseline width**: draw \(m_0\) independent rows of the centered law \(D_{\Lambda,r}\) with point mass proportional to \(e^{-\pi\|x\|^2/r^2}\). The declared block \(i\) is an orthogonal projection onto a specified canonical place of real dimension \(d_i\in\{1,2\}\), repeated across all \(m_0\) rows. Then
\[
                         U_i=\frac{\pi}{r^2}\sum_{j=1}^{m_0}
                                             \|P_i X_j\|^2,\qquad
                         \alpha_i=m_0d_i/2 .
\]
The changed law has the width multiplied by \(\sqrt h\) in this place, leaving all other widths unchanged. Use the same observation/score interface for every pair. The scores can depend arbitrarily on the resulting supplied entire batch, but the computation of \(U_i\) must use the original lattice draws, not a later potentially lossy representation that no longer encodes them.

Assume \(r\ge\eta_{\epsilon_s}(\Lambda)\) in the usual dual Gaussian mass convention, and \(m_0\epsilon_s\le c\epsilon\) for a sufficiently small universal constant \(c\). The following is sufficient for **all** declared places and \(h\le H\), using one pool from the one spherical stock type, with the same confidence logarithm as (2):
\[
 \begin{cases}
 O_{\alpha,H}(\epsilon^{-2}), & H<2,\\
 O_\alpha(\epsilon^{-2}\ell_\epsilon^{\alpha+1}),& H=2,\\
 O_{\alpha,H}(\epsilon^{-H}\ell_\epsilon^{(H-1)\alpha}),& H>2 ,
 \end{cases}                                                              \tag{3}
\]
where \(\alpha=\max_i\alpha_i\) is treated as fixed. The one extra gamma tail power in this sufficient lattice bound is intentional; the sharp continuous logarithms do not follow just from a Poisson mass bound. No oracle for the anisotropic weights or for an unknown label is used.

For the proof, write \(Z_{i,h}\) for the discrete Gaussian mass of one row. Poisson gives
\[
   Z_{i,h}=\frac{r^{\dim\Lambda}h^{d_i/2}}{\det\Lambda}\,c_{i,h},
                             \qquad 1\le c_{i,h}\le1+\epsilon_s.
\]
All widened forms dominate the baseline. Thus the exact likelihood ratio of the whole batch differs multiplicatively from \(h^{-\alpha_i}\exp[(1-h^{-1})U_i]\) by \(e^{O(m_0\epsilon_s)}\). The expectation of a clipped nonnegative weighted bit under this approximation lies within factors \(e^{\pm O(m_0\epsilon_s)}\) of the exact expectation. Its bias from ignoring the ratio is therefore \(O(m_0\epsilon_s)\), independent of a large realized weight. This argument needs no partition-function evaluation. Further, for \(0\le v<1/h\), multiplication of the Gaussian weights by \(e^{vU_i}\) changes the place variance factor from \(h\) to \(h/(1-vh)\). This gives the uniform bound
\[
                    \mathbb E_{P_{i,h}} e^{v U_i}
                          \le e^{m_0\epsilon_s}(1-vh)^{-\alpha_i}.          \tag{4}
\]
In particular for \(u>H\), take \(v=1/h-1/u\) to get
\(\Pr_{P_{i,h}}(U_i>u)\le C_\alpha (1+u)^\alpha e^{-u/H}\).
Use \(L=H(\ell_\epsilon+\alpha\log\ell_\epsilon+C_{\alpha,H})\) and the same clipping estimate as above. At baseline \(h=1\), bound the second moment by
\[
  \mathbb E e^{(2-2/H)\min(U_i,L+1)}
    \le 1+(2-2/H)\int_0^{L+1} e^{(2-2/H)x}\Pr(U_i>x)\,dx .
\]
The three integrals and the bounded-summand contribution yield (3) by Bernstein. For \(H=1\), the displayed integral term is zero and the weight is one. The likelihood tilt and the moment bound use only a single place at a time, so no independent canonical coordinates of the **discrete** Gaussian are assumed. A continuum of widths can again be covered by a finite spacing if required: under any \(h\), (4) at \(v=1/(2h)\) bounds \(\mathbb E_{P_{i,h}}(U_i/h)\le 2(\alpha\log2+m_0\epsilon_s)\), by Jensen. The derivative of the normalized expectation in \(\log h\) is a covariance with \(U_i/h\), hence has magnitude at most twice this bound. Smooth domination on compact \(h\)-intervals follows from a slightly larger width in the same place.

**Growing batch, local widenings.** Independently of fixing \(\alpha\), if \(1\le h<2\), the squared-weight identity bounds the second moment by
\[
                     e^{O(m_0\epsilon_s)}[h(2-h)]^{-\alpha_i}.              \tag{5}
\]
For the approximate weight this follows by (4) at baseline with \(v=2(1-1/h)\) and multiplying by \(h^{-2\alpha_i}\). For the exact weight multiply additionally by the squared ratio of the Poisson factors. It stays uniformly bounded for all \(h\le1+\min(1/2,A/\sqrt\alpha)\), with fixed \(A\). In this regime let \(M_*\) be a uniform bound in (5), replace the weight by \(\min(w,M_*/(\epsilon/8))\), and use \(\epsilon^{-2}\log(2\Gamma/\delta)\) scored samples by Bernstein: the clipping bias is at most \(M_*/(M_*/(\epsilon/8))\), the variance at most \(M_*\), and the maximum at most \(8M_*/\epsilon\). Thus a single given spherical type suffices across arbitrarily many places even when the number of rows grows, for the indicated local relative width change.

For encoded lattice draws the energy arithmetic and clipped weights can be computed to error \(O(\epsilon)\) in polynomial bit time in the given data, the working precision, and the bit sizes of the draws, assuming the supplied canonical projection on those draws admits polynomial-bit approximation. Use the continuous taper or a clipped weight so that decisions about exact equality at an energy cutoff are unnecessary; truncate exponents at declared bounds before exponentiating. If the spherical raw sampler is approximate in total variation, request accuracy small enough that a coupling of the whole scored pool fails with probability at most \(\delta/2\); postprocessing, including the fixed response kernel, does not amplify the error on that coupling event. This does not supply the spherical sampler itself or a polynomial-bit implementation for an arbitrary measurable score on real samples. The bit formulas in (2)–(3) are costs polynomial in \(1/\epsilon\) for fixed \(\alpha,H\), not generally polynomial in \(\log(1/\epsilon)\).

## 5. Relation to the Ring-LWE interface and prior work

[PRSD, Definition 6.4 and §6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) use one-place widenings of a prescribed spherical discrete Gaussian stock and explicitly request fresh widened samples. For the **restricted mean-estimation** task in which the unweighted input-processing/score kernel is fixed and only the forward stock width changes, the likelihood in (1) depends on the supplied stock coordinates, not on a nuisance inside that fixed kernel. Thus nearby-width expectation calculations can reuse one scored forward pool while preserving the response means to the requested error. This is not an assertion that all original adaptive calls share the same kernel, that their full query transcript can be replaced by weighted averages, or that the exponentially large variance factors allowed in the reduction satisfy the bounded-factor or local-batch assumption. It neither removes the decision oracle nor tests an unknown target.

[Ionides, *Truncated Importance Sampling*](https://ionides.github.io/pubs/ionides08-jcgs.pdf) supplies the established clipping methodology, and [Chatterjee–Diaconis](https://arxiv.org/abs/1511.01437) analyze large sample-size variation for importance sampling in general. The contribution here is the explicit single-stock reuse bound across all specified Gaussian place-width comparisons, the exact continuous error and confidence frontier in the spherical-only scored-input model, and the lattice transfer from a uniform Poisson normalizer with no dependence on ambient dimension. In contrast, the [coarse stock bank](ring-lwe-prsd-coarse-type-stock-bank.md) supplies *fresh exact* draws using rejection, and the [given width curve](ring-lwe-prsd-given-logwidth-curve.md) reduces evaluation locations in a fixed mathematical curve; neither assertion gives the single-pool scored-observation bounds above.
