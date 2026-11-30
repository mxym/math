# The best spherical prior after the Albrecht–Deo radix chart

The rank–modulus tradeoff in [Albrecht–Deo, revised ePrint 2017/612](https://eprint.iacr.org/2017/612.pdf) replaces a \(k\)-fold rank block at modulus \(q\) by one ring coordinate at modulus \(q^k\). This reduces the rank but not the logarithm of the coefficient alphabet. Its search formulation with a spherical response still has a particular **pushforward label prior**. We determine when that prior can be directly replaced in total variation by any single spherical discrete Gaussian on the new quotient, optimizing both its width and its center. This is a comparison of declared distributions, not a procedure on noisy samples.

## 1. Statement

Write \(D_{t,\mu}\) for the probability on \(\mathbb Z\) with mass proportional to \(\exp(-\pi(x-\mu)^2/t^2)\) and write \(D_t=D_{t,0}\). Take integer \(q\ge2\), \(k\ge2\), \(n\ge1\), and put
\[
 Q=q^k,\qquad c=t/q,\qquad B=n(k-1),\qquad A=e^{-\pi c^2}.
\]
Use independent \(X_{ij}\sim D_t\) for \(1\le i\le n,\ 0\le j<k\). The first law below is on \((\mathbb Z/Q\mathbb Z)^n\):
\[
 P=\mathcal L\left((\textstyle\sum_{j=0}^{k-1}q^j X_{ij})\bmod Q\right)_{i=1}^n.
\]
Let \(H_{\sigma,\mu}\) be the reduction mod \(Q\) of \(\bigotimes_{i=1}^n D_{\sigma,\mu_i}\) (a common width \(\sigma>0\), arbitrary real center vector \(\mu\)); set
\[
 \Delta=\inf_{\sigma>0,\,\mu\in\mathbb R^n}
              \|P-H_{\sigma,\mu}\|_{\rm TV},\qquad
 \nu=\mathcal L(D_t\bmod q).
\]
Uniform measure on the residue group modulo \(q\) is \(U_q\). As \(q\to\infty\), the following hold.

1. **Retuning formula.** If \(c\ge c_0>0,\ c=o(q)\), and \(BA^2=O(1)\), then
\[
 \Delta=\|\nu^{\otimes B}-U_q^{\otimes B}\|_{\rm TV}+o(1).            \tag{1}
\]
The explicit centered comparison \(\sigma=cQ\) attains the right side up to \(o(1)\).
For fixed \(n,k\) and \(c\to c_*\in(0,\infty)\), the limit is
\[
 \left\|h_{c_*}^{\otimes B}\,dx^{\otimes B}-dx^{\otimes B}\right\|_{\rm TV},
 \qquad
 h_s(x)=\sum_{\ell\in\mathbb Z}e^{-\pi s^2\ell^2}e^{2\pi i\ell x}
 \quad (x\in\mathbb R/\mathbb Z).                                    \tag{2}
\]
This is strictly between zero and one. In particular the obstruction already arises for one discarded digit.
2. **Growing-dimension transition.** If \(c\to\infty,\ c=o(q)\) and \(BA^2\to\tau\in[0,\infty]\), then
\[
              \Delta\ \longrightarrow\ 2\Phi(\sqrt{\tau/2})-1,       \tag{3}
\]
where \(\Phi\) is the standard normal CDF and the endpoints are 0 and 1. The case \(BA^2\to0\) holds without the condition \(c=o(q)\).
3. **Narrow prior.** If \(t\to\infty,\ t/q\to0\), then \(\Delta\to1\), uniformly in \(n\ge1,k\ge2\). More specifically it is at least
\(1-C[t^{-1/2}+\sqrt{t/q}+1/q]\) for all sufficiently large \(t\) and small \(t/q\), with an absolute \(C\). For fixed \(n,k\) and \(t\to t_*\in[0,\infty)\), instead \(\Delta\to 1-p_*^{B}\), where \(p_*=D_{t_*}(0)\) for \(t_*>0\), and \(p_*=1\) at \(t_*=0\).

Only the *label law* is optimized here, not the response law. The center, width, and original digits describe the supplied laws; no sample, selected coordinate of a noisy response, or unknown label is supplied to any algorithm.

## 2. Carry errors in the full digit law

We work in ordinary radix digits \(0,\ldots,q-1\) of the residues modulo \(Q\). This is just a bijection of the finite output probability space. For one row of raw digits put \(S_{<j}=\sum_{u<j}q^u X_u\). Digit \(j\) of its sum is
\[
              Z_j=(X_j+C_j)\bmod q,\qquad
              C_j=\lfloor S_{<j}/q^j\rfloor .
\]
The formula includes negative raw integers: take the Euclidean division remainder of \(S_{<j}\) in \([0,q^j)\). The carry and all lower digits are independent of \(X_j\). A centered integer discrete Gaussian has mean zero and variance at most \(t^2/(2\pi)\). Indeed completing the square gives the mgf envelope \(\mathbb E e^{uX}\le e^{t^2u^2/(4\pi)}\), since Poisson summation makes the mass of the shifted Gaussian no larger than the mass at center zero. Consequently
\[
       \mathbb E C_j^2
       \le 2+ 2\,\mathbb E(S_{<j}/q^j)^2
       \le C(1+c^2)                                                  \tag{4}
\]
uniformly in \(j,k\): the variance sum uses \(\sum_{\ell\ge1}q^{-2\ell}=(q^2-1)^{-1}\).

Poisson summation (or the wrapped Gaussian Fourier series) gives, writing \(\Theta(s)=\sum_{\ell\in\mathbb Z}e^{-\pi s^2\ell^2}\),
\[
                        q\,\nu(x)=h_c(x/q)/\Theta(t).
\]
For \(c\ge c_0\) the right side is bounded above and below by positive constants depending only on \(c_0\); positivity follows also from the spatial periodization and the bounds are uniform as \(c\to\infty\). Termwise differentiation gives \(\|h_c'\|_\infty\le C_{c_0} A\). Translating \(\nu\) by an arbitrary integer \(v\) therefore gives relative pointwise error at most \(C_{c_0}A|v|/q\). The translational \(\chi^2\) divergence and hence relative entropy are at most \(C_{c_0} A^2 v^2/q^2\). Here relative entropy is bounded by \(\chi^2\) by \(\log u\le u-1\).

Given only \(Z_0,\ldots,Z_{j-1}\), the next digit's law is a mixture of these translates. Convexity of relative entropy and the chain rule, followed by independence across the \(n\) input rows, now give
\[
 D\!\left(\mathcal L(Z)\;\middle\|\;\nu^{\otimes nk}\right)
            \le C_{c_0}\,nk\,A^2(1+c^2)/q^2 .                        \tag{5}
\]
This estimates a joint law, not its one-digit marginals. In the window of (1), \(nk\le 2B\), so Pinsker's inequality gives \(o(1)\) error. Even without \(c=o(q)\), one can compare the digit conditionals directly with \(U_q\) for \(c\to\infty\): all translates have \(\chi^2(\nu,U_q)=O(A^2)\). The same convexity and chain rule yield \(D(\mathcal L(Z)\|U_q^{\otimes nk})\le Cnk A^2\). This proves the wide \(BA^2\to0\) assertion, since a spherical prior of width tending to infinity can approximate uniform to arbitrary precision at each finite \(n,Q\).

## 3. Upper and lower bounds for the best single Gaussian

For the upper bound use \(\sigma=cQ,\mu=0\). On one coefficient, in ordinary digits with top digit \(z\) and lower residue \(y\in[0,Q/q)\), its mass relative to \(U_Q\) is
\[
                 h_c(z/q+y/Q)/\Theta(cQ).
\]
The comparison law of an independent top digit \(\nu\) and uniform lower digits has relative mass \(h_c(z/q)/\Theta(cq)\). The numerator difference is \(O_{c_0}(A/q)\); the denominators differ by at most \(C_{c_0}A^{q^2}\), which is \(O_{c_0}(A/q)\). Positivity converts this pointwise relative error into a one-coordinate \(\chi^2\) bound \(O_{c_0}(A^2/q^2)\). Tensorization of relative entropy and \(n A^2\le BA^2=O(1)\) give \(o(1)\) joint TV. By (5) and the common independent top digit, the resulting distance is precisely the right side of (1) up to \(o(1)\).

The lower bound is uniform over centers and widths, including centers changing with \(q\). Set \(\gamma=\sqrt{(1+c)/q}\), which tends to zero in (1).
* If \(\sigma\ge\gamma Q\), project all coefficients modulo \(M=Q/q\). This keeps the lower \(k-1\) digits. For a centered or shifted integer Gaussian of width \(\sigma\), the projected mass relative to \(U_M\) is
\[
 \frac{h_{\sigma/M}((x-\mu_i)/M)}
      {\sum_{\ell}e^{-\pi\sigma^{2}\ell^2}e^{2\pi i\ell\mu_i}} .
\]
Its deviation from 1 is \(O(e^{-\pi(\sigma/M)^2})\) for \(\sigma/M\to\infty\), uniformly in the center and \(x\). The \(n\)-fold projection of the comparison law has distance at most \(C n e^{-\pi q(1+c)}=o(1)\) from uniform: \(\log n\le 2\pi c^2+O(1)\), and \(c=o(q)\). By (5), the projected first law is \(o(1)\)-close to \(\nu^{\otimes B}\). Projection cannot increase TV.
* If \(\sigma<\gamma Q\), the comparison law of its first coordinate has mass \(1-o(1)\) in the circular arc of radius \(\sqrt\gamma Q\) about its center mod \(Q\), uniformly in the center. To see the uniform tail, for width \(w\ge1\) the normalizing mass is bounded below by a constant times \(w\) and summing the tail outside \(Lw\) gives \(C e^{-aL^2}\) for \(L\ge2\); for \(w<1\) divide by the contribution of a nearest lattice point, at distance at most \(1/2\), to get the same bound outside \(L\). Here the arc radius is at least \(\gamma^{-1/2}\max(1,\sigma)\) for all large \(q\), since \(\gamma Q\to\infty\). Under \(P\), after using (5), the top digit on this coordinate has mass bounded by \(C_{c_0}/q\). The arc contains a subset of at most \(2\sqrt\gamma q+O(1)\) top digits (a lower residue changes the normalized coordinate by less than \(1/q\)). Its \(P\) probability is \(o(1)\). Thus the distance in this case is \(1-o(1)\).

This proves (1) without assuming that the best comparison is centered or at the covariance-predicted scale. For (2), \(q\nu(x)\) tends uniformly on the grid to \(h_{c_*}(x/q)\); the product TV is the Riemann sum of \(|h_{c_*}^{\otimes B}-1|/2\). The density is everywhere positive, and its frequency-one coefficient is positive, proving strictness at both ends.

## 4. The growing-dimension window

Let \(L\) be the likelihood ratio of \(\nu^{\otimes B}\) to \(U_q^{\otimes B}\). Under \(U_q\), write \(q\nu(x)=1+\xi\). For \(c\to\infty,\ q\to\infty\),
\[
            \xi=2A\cos(2\pi x/q)+O(A^4),\qquad
 \mathbb E\xi=0,\qquad \mathbb E \xi^2=(2+o(1))A^2 .
\]
The pointwise remainder follows from the \(|\ell|\ge2\) Fourier terms and the denominator; the variance uses the exact uniform-grid cosine square mean \(1/2\) for \(q\ge3\). If \(B A^2\to\tau\in(0,\infty)\), independent uniform digits, the Taylor expansion of \(\log(1+\xi)\), and the bounded triangular-array CLT yield \(\log L\Rightarrow N(-\tau,2\tau)\). In detail, the linear terms satisfy Lindeberg since \(\|\xi\|_\infty=O(A)\); the variance of \(\sum \xi^2\) is \(O(BA^4)=o(1)\), and the total cubic remainder is \(O(BA^3)=o(1)\). The function \(x\mapsto(1-e^x)_+\) is bounded and continuous, so its expectation tends to the TV limit, and completing the square in that normal integral gives \(2\Phi(\sqrt{\tau/2})-1\). No assertion about higher moments of the likelihood ratio is needed. At \(\tau=0\) use the argument after (5).

If \(BA^2\to\infty\), fix any \(T>0\). There are \(1\le n'\le n,\ 1\le l'\le k-1\) with \(n'l'A^2\to T\). For detail, let \(K=\lfloor T/A^2\rfloor\) and choose \(n'=\min(n,\lfloor\sqrt K\rfloor)\), \(l'=\lfloor K/n'\rfloor\) if the latter is at most \(k-1\). Otherwise take \(l'=k-1\) and \(n'=\lfloor K/l'\rfloor\). In the latter case the original min cannot have equaled \(n<\lfloor\sqrt K\rfloor\) for large \(q\), as \(n(k-1)/K\to\infty\); so \(l'=O(\sqrt K)\). In both cases the product differs from \(K\) by \(O(\sqrt K)\). Keep the first \(n'\) coefficients and reduce them modulo \(q^{l'+1}\). The first law is exactly the shorter chart and the comparison is still a single spherical prior of arbitrary width and center on that smaller quotient. Its optimal distance converges to the finite-\(T\) value. Data processing and \(T\to\infty\) prove the endpoint.

## 5. Narrow and bounded raw widths

Suppose \(t\to\infty\) and \(c=t/q\to0\). It suffices to analyze one coefficient. Use \(M=Q/q\) and \(\eta=\sqrt c\). Its lower contribution before wrap, \(U=\sum_{j<k-1}q^jX_j\), has \(\mathbb E(U/M)^2\le Cc^2\) by the same geometric variance sum as in (4). Consequently the source residue modulo \(M\) lies within \(\eta M\) of zero, circularly, with probability at least \(1-Cc\). If \(\sigma\ge M\), Poisson or the spatial periodization bounds the comparison's mass on this arc by \(C(\eta+1/M)\) uniformly over its center. If \(\sigma<M\), the comparison mass is at least \(1-Ce^{-a t}\) in an arc of radius \(\sqrt t M\) around its center. Conditional on \(U\), the source is spaced in steps \(M\) according to the independent top digit \(X_{k-1}\bmod q\); every atom of that digit is at most \(C/t\) for \(1\le t\le q\) (the sum on a fixed congruence class is bounded, while the full mass is \(\ge C^{-1}t\)). The arc intersects at most \(2\sqrt t+2\) of these residues. This proves the uniform bound in part 3, using \(M\ge q\).

For fixed \(n,k\) and \(t\to t_*<\infty\), let \(p_t=D_t(0)\). The overlap with \(H_{t,0}\) is always at least \(p_t^B\) by the event that all higher raw digits are zero. For the reverse bound, choose \(J\) so that all raw digits are in \([-J,J]\) with probability at least \(1-\varepsilon\), uniformly for large \(q\). This truncation leaves at most \((2J+1)^{nk}\) grid points. If \(\sigma\to\infty\), uniform-in-center maximal atoms of \(D_{\sigma,\mu_i}\bmod Q\) are \(O(1/\sigma+1/Q)\); this follows by bounding the spatial periodization sum by \(C(1+\sigma/Q)\) and the denominator below by a constant times \(\sigma\). Thus the overlap tends to at most \(\varepsilon\). If \(\sigma\) is bounded, in each coordinate the comparison lies within a fixed radius \(R_\varepsilon\) of its center, circularly, jointly with probability at least \(1-\varepsilon\). Different truncated higher-digit tuples give distinct multiples of \(q\) modulo \(Q\) (reduce mod \(q\) and induct on the signed digits after deleting the low digit). Their radius-\(J\) clusters are separated by at least \(q-2J\). The comparison box therefore intersects at most one higher-digit tuple on each coordinate for all large \(q\). The probability of each such joint tuple is at most \(p_t^B\). The overlap is at most \(p_t^B+2\varepsilon\). The two alternatives apply on further subsequences to any candidate tending to the supremal overlap. Letting \(\varepsilon\to0\) proves the stated limit, including \(p_*=1\) by continuity at \(t_*=0\).

## 6. Source interface and exact scope

* **Rank versus input length.** In the source Corollaries 1–2, rank \(d\), ring degree \(n\), modulus \(q\) go to rank \(d/k\), degree \(n\), modulus \(q^k\). Both finite coefficient alphabets have cardinality \(q^{nd}\), so the ideal coefficient bit count is the same \(nd\log_2 q\) per row. The same count is \(N\log_2 q\) before and after the composed degree change \(N=kn\to n\) in §5. Ordinary per-coordinate ceilings affect at most rounding overhead. This is a statement about public coefficient representation, not full bit complexity of an oracle call with represented torus responses.
* **Error and oracle.** In Theorem 1 (cf. Corollaries 1–2), the canonical-embedding squared widths after the chart depend on the given source label, with entries \(\alpha^2+r^2(\beta^2+\sum_{j=1}^d|\sigma_i(s_j)|^2)\), for a sufficient smoothing width \(r\) and padding bound \(\beta^2\ge d\max_{i,j}|\sigma_i(s_j)|^2\). Corollary 1 bounds them by \((\alpha')^2\ge\alpha^2+2r^2B_0^2 d\) for a certified maximum \(B_0\), with batch loss \(1-(1-\delta)^d+(2d+10)\varepsilon m\) in the source notation. The advertised dyadic estimate in §3.4 is a width overhead of roughly \(n^{1/2+u}\sqrt d\) for any \(u>0\), ignoring logarithmic and constant factors as there. In the particular composed cyclotomic degree change \(N=kn\to n\), §5 advertises a factor of order \(k^{3/2}n^{1/2+u}\) in the error-width bound; this is the paper's bound, not a lower bound or a fixed-width match. The predicate is for the bounded-ellipse family, not one fixed same-width spherical law. A common uniform-label rerandomization can make the new label uniform independent of the old label and thus independent of its shared ellipse; use of the resulting oracle still requires a guarantee across the resulting admissible ellipses, not success on one unrelated ellipse or merely an unrelated width prior. The separate spherical-response search comparison in §4 compares probabilities of the labeled success event by Rényi divergence. This does not itself give a signed decision-advantage comparison and does not change the stipulated pushforward prior \(G\chi^d\) in the raw chart. The cited trace and rank–modulus transformations are classical and probabilistic only as needed for the latter; any upstream quantum or worst-case hypothesis is separate. These observations concern the direction and promises of the cited conditional reduction, not an algorithm without its oracle.
* **Exact mathematical connection.** For a power-of-two cyclotomic integer ring of degree \(n\), the codifferent is \(R^\vee=(1/n)R\), because the derivative at the primitive root of \(x^n+1\) is \(n\) times a unit. Its basis \(\zeta^j/n\) is orthogonal of length \(1/\sqrt n\) in the full canonical Euclidean metric. Thus a spherical \(D_{R^\vee,w}\) has independent integer coordinates \(D_{w\sqrt n}\). For one Corollary 1 output block with \(G=(1,q,\ldots,q^{k-1})\), if the original integer representatives really are independent **untruncated** spherical discrete Gaussian draws in this basis, the raw target label law is exactly \(P\) with \(t=w\sqrt n\). This is not a claim for other choices of representatives of an abstract input residue: \(G\) on integers need not descend to the original quotient when representative lifts are altered. If representatives are forced into a chosen box, the theorem applies only if the raw-lift and chosen-lift experiments are separately shown close. The usual centered digit-box event fails with probability asymptotically nonzero for \(t/q\to c_*>0\) even in one input coefficient. Nothing here makes an invertibility claim on overflowing labels.
* **Meaning of the lower bound.** A joint comparison with the label retained cannot have a smaller TV error than its label marginal. Thus in the nonzero limits above one cannot justify a direct substitution of an arbitrary retuned spherical-oracle prior by ordinary TV of the joint labelled law, even if the response covariance has been separately treated. This is not a lower bound for *unlabelled* decision transcript distances, an impossibility of subsequent normal-form reductions using other promises, or a problem with the uniform rerandomization already identified in the source. No search, decision, unknown recovery, or deployed setting is constructed or tested.

**Related results.** [Genise–Micciancio–Peikert–Walter, §4](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf) give general sufficient convolution bounds using kernel smoothing. Albrecht–Deo themselves state that the transformed label prior is generally nonstandard. The repository's [fixed-radix Gaussian cutoff](radix-gaussian-cutoff.md) gives a sharp TV curve when a fixed radix has growing length and the comparison width is fixed by the continuous covariance (including a sufficient residue projection). Neither of these is the optimization in (1), which has a growing radix and permits arbitrary retuned width and center; the proof of (3) uses the joint carry entropy bound with changing \(q\). The repository's [mixed-radix chart](ring-lwe-mixed-radix-forward-chart.md) and [spectral padding](ring-lwe-rank-modulus-spectral-padding.md) concern public forward preparation and response noise, not this prior comparison. The accompanying small synthetic arithmetic and numerical checks are sanity checks on carry identities and heat/digit formulas only. The statements are proved above.
