# Probability transfer for integer shifts in the same modular Gaussian incidence experiment

The published AFLLW proof separately compares a zero-centered conditional Gaussian batch with the same batch after prescribed integer shifts. The finite-residue retention result does not address that comparison. For independent coefficient Gaussian priors, however, reversal of incidence conditioning removes the need for a **separate smoothing condition on the random modular kernel in this step**. Each common event transfers with a loss controlled by the actual directional energy of the shifts. In the compatibility regime already given, the loss is asymptotically a factor one for events of inverse-polynomial probability, rather than a squared probability. None of this is a decision-advantage transfer or a general Ring-LWE solver.

## 1. Fixed experiments and transfer theorem

Use the prescribed experiment \(P\) of [Gaussian incidence order reversal](ring-lwe-gaussian-incidence-order.md) over \(S=R/qR\). Thus \(A\) is uniform in \(S^{n\times M}\), and \(X\in R^{M\times k}\) is drawn from a product coefficient Gaussian prior conditioned on \(A\bar X=0\). The law retains \(A\) and the actual integer lifts of \(X\). The scalar widths \(w_j>0\) run over all \(dMk\) real coefficient positions and are fixed. Compare \(P_0\), with the zero-centered prior, to \(P_c\), with integer coefficient center vector \(c=(c_j)\). The same widths and the same incidence event are used in both. Set
\[
                         {\cal E}=\sum_j \frac{c_j^2}{w_j^2}.
\]

Suppose the rank-moment estimate of the order-reversal theorem is at most \(\delta\). For example, its explicit inequality \(\gamma M\ge n+k+\log_2(8d\log_2 q/\delta)\) suffices when the prescribed widths have its common exponent \(\gamma\). Denote
\[
 G_{\cal E}(p)=p\exp\!\left[-\pi{\cal E}
                         -2\sqrt{\pi{\cal E}\log(1/p)}\right],\quad
             0<p\le1,\qquad G_{\cal E}(0)=0.
\]
For every common randomized test \(0\le f(A,X)\le1\),
\[
 \begin{split}
 \mathbb E_{P_c} f &\ \ge\ G_{\cal E}\big((\mathbb E_{P_0} f-\delta)_+\big)-\delta,\\
 \mathbb E_{P_0} f &\ \ge\ G_{\cal E}\big((\mathbb E_{P_c} f-\delta)_+\big)-\delta.          \tag{1}
 \end{split}
\]
A separate useful bound is
\[
                   \operatorname{TV}(P_0,P_c)
                     \le 2\delta+\sqrt{\pi{\cal E}/2}.                  \tag{2}
\]
In particular \({\cal E}\to0\) is not in itself a negligible-error assertion. Equations (1) and (2) have different uses.

**Proof.** For each center \(b\) let \(Q_b\) first draw \(X\) from its ambient unconditioned prior \(\mu_b\), then draw \(A\) from the uniform conditional-row kernel \(U\mid A\bar X=0\). This kernel depends on \(X\), not on \(b\), and exists for every \(X\). The rank-moment theorem uses the *same* zero-centered upper bound for both \(P_b,Q_b\), so \(\operatorname{TV}(P_b,Q_b)\le\delta\) for \(b=0,c\). Consequently the likelihood ratio of \(Q_0,Q_c\) is exactly the ambient ratio on \(X\); no conditional normalization involving \(A\) remains. This is an equality on the joint law including the shared matrix. In particular it does not require an extra independence premise about the columns after removing \(A\).

In coefficient notation, the normalizing constant of \(\mu_c\) is the same as that of \(\mu_0\) because \(c\) is integral. With \(L=\log(dQ_0/dQ_c)\) and \(X\sim Q_0\) this gives
\[
                   L=\pi{\cal E}-2\pi\sum_j c_j X_j/w_j^2 .
\]
An integer discrete Gaussian of width \(w\) at zero obeys \(\mathbb E e^{tZ}\le e^{w^2t^2/(4\pi)}\) for all real \(t\), by completing the square and using the maximality of the centered Gaussian lattice sum (Poisson summation). Independence of ambient coefficients yields
\[
          \mathbb E_{Q_0} L=\pi{\cal E},\qquad
          \mathbb E_{Q_0} e^{t(L-\pi{\cal E})}
                             \le e^{\pi{\cal E}t^2}.                    \tag{3}
\]
Under \(Q_c\), the reversed log likelihood has the identical bound by the centered variable \(X-c\). In fact the order-\(\alpha\) Rényi divergence of \(Q_0,Q_c\) is at most \(\alpha\pi{\cal E}\) in both directions for every \(\alpha>1\), with equality for integers \(\alpha\ge2\): in (3) the completion-of-squares center is an integer vector when \(t=\alpha-1\) is integral, so no shifted-normalizer loss occurs. This moment formula is for \(Q_b\); TV closeness does not by itself imply a Rényi-divergence bound on \(P_b\).

Let \(p=\mathbb E_{Q_0}f>0\) and let \(R_f\) have density \(f/p\) relative to \(Q_0\). Then \(D_{\rm KL}(R_f\|Q_0)\le\log(1/p)\) since \(f\le1\). For every \(t>0\), applying nonnegativity of relative entropy to the exponential tilt of \(Q_0\) by \(t(L-\pi{\cal E})\) gives
\[
     \mathbb E_{R_f}L\le \pi{\cal E}+\pi{\cal E}t+\frac{\log(1/p)}{t}.
\]
Optimize \(t\) (or take a limit if \(p=1\) or \({\cal E}=0\)). Jensen's inequality gives
\[
    \mathbb E_{Q_c} f= p\,\mathbb E_{R_f} e^{-L}
                          \ \ge\ p\,e^{-\mathbb E_{R_f}L}\ \ge\ G_{\cal E}(p).
\]
The same reasoning works in the opposite direction. The function \(G_{\cal E}\) is increasing, so the two TV errors for reversing the sampling order yield (1). Finally the equality \(\mathbb E_{Q_0}L=\pi{\cal E}\), the same uniform row kernel, and Pinsker's inequality yield (2). \(\square\)

## 2. Sharp rare-event scale and scope of the improvement

Let \(\lambda\to\infty\) be an asymptotic accuracy index, and let \(\delta\) be negligible in \(\lambda\). If \(p_\lambda=\mathbb E_{P_0}f_\lambda\ge\lambda^{-a}\) for a fixed \(a\), and \({\cal E}\log\lambda=o(1)\), then
\[
                        \mathbb E_{P_c} f_\lambda=(1+o(1))p_\lambda     \tag{4}
\]
uniformly over these tests. The lower bound follows from (1); for the upper bound, the lower bound already proved makes \(\mathbb E_{P_c} f_\lambda\) at least a constant multiple of \(\lambda^{-a}\), so applying (1) in the reverse direction also has factor \(1-o(1)\). If \({\cal E}=O(1)\) instead, (1) still costs only a subpolynomial factor \(e^{O(\sqrt{\log\lambda})}\) on such rare events. Neither conclusion is a relative bound on an arbitrarily small *signed difference* of two probabilities, such as decision advantage; positive events are the object being transferred.

The leading \(2\sqrt{\pi{\cal E}\log(1/p)}\) loss has the right constant at fixed shift energy over this class. Fix \(a>0\) and \(e>0\). Take a single changing scalar marginal with width \(w=\lambda\) and positive integer shift \(c=\lfloor\sqrt e\,w\rfloor\); other shifts are zero. The event in that scalar coordinate is \(X_j\le-\lceil wt\rceil\), with \(t=\sqrt{a\log\lambda/\pi}\). The ratio of its probabilities in the centered and shifted laws is the ratio of the two discrete Gaussian tails at \(t+O(1/w)\) and \(t+c/w+O(1/w)\). For a decreasing Gaussian tail on a grid of mesh \(1/w\), upper and lower Riemann sums bracket it by the integrals with endpoints differing by \(1/w\). The relative error is \(O(t/w)\) when \(t\to\infty\) and \(t/w\to0\), by the Gaussian tail estimate \(\int_t^\infty e^{-\pi x^2}\,dx\sim e^{-\pi t^2}/(2\pi t)\). The two ambient normalizers are exactly the same. Thus \(p_\lambda=\lambda^{-a+o(1)}\) and
\[
     \log\big(\mathbb E_{\mu_c}f_\lambda/\mathbb E_{\mu_0}f_\lambda\big)
                 =-\pi e-2\sqrt{\pi e\log(1/p_\lambda)}+o(1).
\]
This is also realized for the *matrix-first conditioned* laws in a prescribed family: take \(R=\mathbb Z\), \(q=2\), \(n=k=1\), \(M=\lceil\lambda^2\rceil\), and all other widths equal to 1. The known moment budget allows \(\delta=2^{-\lambda}\), which is negligible relative to both tail probabilities, so the same asymptotic holds for \(P_0,P_c\). This mathematical example concerns a given test of a Gaussian marginal and not an unknown target.

## 3. Reading the original proof at the right interface

The two AFLLW numbering conventions must not be conflated. [AFLLW, Lemma 7.2](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) changes the order of drawing a modular matrix and shifted Gaussian hints. Its actual output comprises the public modular matrix and the integer hints; a retained parity of the auxiliary input is not a required public output. In contrast, AFLLW Lemma 7.5 changes zero-centered hints to shifted hints and uses Lemmas 2.16–2.18 to restrict to a separately smoothed modular kernel and bound a Rényi loss. In the product-coefficient setting, (1) applies to that **second** positive-event transfer without this extra modular-kernel smoothing invocation; it uses explicit rank-moment regularity instead. The usual Gaussian completion-of-squares and Rényi argument for already specified Gaussian distributions is standard (see AFLLW Lemma 2.17 and its cited [Langlois–Stehlé–Steinfeld](https://users.monash.edu.au/~rste/GGHLite.pdf)); the difference here is transporting those stronger quantitative identities through the actual shared incidence experiment.

In the [same experiment with diagonal shaping](ring-lwe-joint-diagonal-incidence-compatibility.md), the desired \(r\) coordinate-unit shifts all lie in the wide block of coefficient width \(\tau\). Hence the actual energy is \({\cal E}=r/\tau^2\), not an estimate by the narrowest width in both blocks. In canonical units each shifted unit has squared length \(d\) and its width square is \(d\tau^2\), giving the same value. With the already stated polynomial-size family, \({\cal E}\log\lambda=o(1)\) and the common rank-moment error is negligible, so (4) pertains to exactly the same prescribed widths and modulus, without increasing the width for this step. The resulting event comparison can be followed by the previously bounded joint statistical replacement for the shifted experiment; no attempt is made to treat the zero-centered and shifted distributions as statistically indistinguishable at an unproved negligible error.

The hypotheses still include product coefficient priors and the sufficient dimensional condition of the incidence reversal. The paper's other steps require their own exact relations, norm bounds and computational hypotheses. A modularly retained auxiliary parity is not a replacement for a full integer completion, and neither this result nor any preceding comparison yields a decision oracle, changes an outer quantum step, or establishes a computational reduction at arbitrary parameters.

The small standard-library checker verifies exact integer completion-of-squares identities and preservation of the Rényi moment under the common forward kernel. It does not implement any inference or reproduce a cryptographic experiment.
