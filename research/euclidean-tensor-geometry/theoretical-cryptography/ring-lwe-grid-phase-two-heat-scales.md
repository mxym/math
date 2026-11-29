# Two different heat scales for declared Gaussian laws on the Ring-LWE grid phase

The phase obtained by multiplying a response by its modulus contains no grid shift. This note compares **two fully declared noise laws** on that phase. At high heat, a change of mean width enters at the first Fourier shell, whereas an equal-mean change of canonical shape only enters at the second shell. A two-shell formula gives the actual total-variation limit for repeated independent rows. For the random widths in the cited PRSD reduction, the entire phase is already close to Haar, even conditionally on the realized common width. This analysis is about forward distributions and does not infer a hidden width, input, or key and does not give a Ring-LWE algorithm.

## 1. Phase and main theorem

Let \(n\) grow through powers of two and \(K=\mathbb Q(\zeta_{2n})\). Identify its codifferent torus \(K_{\mathbb R}/R^\vee\) with \(\mathbb T^n\) using the basis \(\zeta_{2n}^j/n\), counting both members of each conjugate embedding pair in the canonical metric. The phase of the declared response \(Y=u/q+E\bmod\mathbb Z^n\), for a declared integer grid label \(u\), is
\[
                            Z=qY\bmod\mathbb Z^n=qE\bmod\mathbb Z^n .
\]
This identity holds jointly for any batch and arbitrary stipulated labels and rows. A real positive definite heat matrix \(T\) specifies the folded centered Gaussian by Fourier coefficients
\[
                   \widehat f_T(k)=\exp(-k^{\mathsf T}Tk),\quad k\in\mathbb Z^n.
\]
Thus \(T=2\pi^2\operatorname{Cov}(qE_{\mathrm{unwrapped}})\), not the covariance itself.

For fixed \(B<\infty\), let the two declared phase heats be
\[
 T=tI+aI+H,\qquad T'=tI+bI+J,\quad
 \operatorname{diag}H=\operatorname{diag}J=0,\quad
 \|aI+H\|_{\mathrm{op}},\|bI+J\|_{\mathrm{op}}\le B.
\]
The matrices are real symmetric, and \(t-\tfrac12\log n\to+\infty\). The equal diagonal assumption is automatic for the dyadic canonical variance chart below, but the theorem itself does not need the ring. With \(S=S_1+S_2\), define
\[
\begin{split}
 S_1&=2n e^{-2t}(e^{-a}-e^{-b})^2,\\
 S_2&=2e^{-4t}\sum_{i<j}\sum_{\epsilon=\pm1}
        (e^{-2a-2\epsilon H_{ij}}-e^{-2b-2\epsilon J_{ij}})^2.               \tag{1}
\end{split}
\]

**Theorem.** Write \(P=f_T\,dU\), \(Q=f_{T'}\,dU\) where \(U\) is torus Haar. The following bounds are uniform in the two declared matrices:
\[
\begin{split}
 S&\asymp_B n e^{-2t}(a-b)^2+e^{-4t}\|H-J\|_{\rm F}^2,\\
 \|f_T-f_{T'}\|_2^2&=S\bigl(1+O_B(n e^{-2t})\bigr),\\
 D(P\Vert Q),D(Q\Vert P)&=\tfrac12S(1+o_B(1)),\\
 \int(\sqrt{f_T}-\sqrt{f_{T'}})^2\,dU&=\tfrac14S(1+o_B(1)).      \tag{2}
\end{split}
\]
Equal matrices give zero in all formulas. In particular the same estimates apply to differences as small as desired; the errors are relative to \(S\), rather than absolute errors that dominate a tiny shape difference.

For an arbitrary number \(m=m_n\ge1\) of independent rows at the two respective declared heats, if \(mS\to\tau\in[0,\infty]\), then
\[
          \operatorname{TV}(P^{\otimes m},Q^{\otimes m})
                  \longrightarrow 2\Phi(\sqrt{\tau}/2)-1,                 \tag{3}
\]
with endpoint limits \(0,1\). No relation between \(m\) and \(n\) other than the stated product limit is needed. Equation (1) is a finite sum of declared forward Fourier moments. It specifies the product-distance exponent without integration in \(n\)-dimensional response space. No recovery experiment or use of observed responses to select either heat is included.

## 2. Signed shells and a uniform relative tail

Write \(\Delta a=a-b\) and \(D_0=H-J\). For nonzero \(k\), the coefficient difference is bounded by
\[
      \left(|\Delta a|\|k\|^2+|k^{\mathsf T}D_0k|\right)
                          e^{-(t-B)\|k\|^2}.                               \tag{4}
\]
Indeed between the endpoint values of the two quadratic forms the scalar exponential derivative has modulus at most \(e^{-(t-B)\|k\|^2}\). The squared Fourier coefficients on \(\|k\|^2=1\) and 2 are exactly (1): the former are \(\pm e_i\), the latter are \(\pm(e_i+\epsilon e_j)\). At fixed \(B\), the scalar exponential is bi-Lipschitz on all relevant bounded exponents. Summing \((\Delta a+D_{0,ij})^2+(\Delta a-D_{0,ij})^2\) makes the cross terms cancel. Consequently
\[
 S_1\asymp_B n e^{-2t}(\Delta a)^2,\qquad
 S_2\asymp_B e^{-4t}\bigl(n(n-1)(\Delta a)^2+\|D_0\|_{\rm F}^2\bigr).
\]
The scalar part of \(S_2\) can be absorbed in \(S_1\) since \(n e^{-2t}=o(1)\).

For tail control, let \(s=2(t-B)\), \(\theta(s)=\sum_{u\in\mathbb Z}e^{-s u^2}\), and \(M_j(s)=\sum_u u^j e^{-s u^2}\) for \(j=2,4\). Uniformly for \(s\ge1\),
\(M_j(s)=2e^{-s}+O(e^{-4s})\) and \(\theta(s)=1+2e^{-s}+O(e^{-4s})\). On either the whole lattice or a radial slice, the weight is unchanged by independent coordinate sign flips. Therefore in the square of \(k^{\mathsf T}D_0k=2\sum_{i<j}D_{0,ij}k_i k_j\), all mixed terms between distinct unordered pairs sum to zero. In particular,
\[
\sum_{\|k\|^2>2} e^{-s\|k\|^2}(k^{\mathsf T}D_0k)^2
     =4\sum_{i<j}D_{0,ij}^2\bigl(M_2(s)^2\theta(s)^{n-2}-4e^{-2s}\bigr)
     =O_B(n e^{-6t})\|D_0\|_{\rm F}^2.                                    \tag{5}
\]
The exactly removed term is the four signed minimal completions for a fixed pair. Since \(ne^{-s}=o(1)\), the displayed remainder follows by expanding the scalar factors. The diagonal remainder can already be bounded outside \(\|k\|^2=1\):
\[
\begin{split}
\sum_{\|k\|^2>1} e^{-s\|k\|^2}\|k\|^4
 &= n\bigl(M_4(s)\theta(s)^{n-1}-2e^{-s}\bigr)
       +n(n-1)M_2(s)^2\theta(s)^{n-2}
  =O_B(n^2e^{-4t}).                                                       \tag{6}
\end{split}
\]
Using \((x+y)^2\le2(x^2+y^2)\) in (4), Parseval now gives the exact relative bound in (2). In particular no independence among the original noise coordinates was used. The sign cancellations in (5), rather than just an unweighted count of pair frequencies, provide an error bound proportional to the actual matrix difference.

## 3. Log likelihood, Hellinger and the batch limit without a pointwise Haar approximation

The threshold here is \(ne^{-2t}\to0\), not \(ne^{-t}\to0\). Sup-norm approximation of the full phase density by Haar is therefore not assumed. For example at the spherical heat \(t=3\log n/4\) the density at zero is \(\theta(t)^n\to\infty\), even though this hypothesis holds.

We first record a dimension-independent \(L^2\) to \(L^4\) heat contraction. For a real function on one circle write \(h=a_0+h_0\) with \(\int h_0=0\). For any sufficiently large absolute \(\beta>0\), the scalar heat operator \({\cal H}_\beta\) obeys
\[
 \|{\cal H}_\beta h_0\|_\infty\le
   \left(\sum_{k\ne0}e^{-2\beta k^2}\right)^{1/2}\|h_0\|_2
   \le \tfrac14\|h_0\|_2 .
\]
With \(w={\cal H}_\beta h_0\) and \(l=\|h_0\|_2\), expand \(\int(a_0+w)^4\). The nonzero extra terms are bounded by
\((6c^2+2c^3)a_0^2l^2+(c^4+2c^3)l^4\), \(c=1/4\), using \(2|a_0|l^3\le a_0^2l^2+l^4\). This is no larger than \(2a_0^2l^2+l^4\), so \(\|{\cal H}_\beta h\|_4\le\|h\|_2\). Tensorize: apply the one-factor bound to each section and use \(\|v\|_{L_y^4L_x^2}\le\|v\|_{L_x^2L_y^4}\) by Minkowski to interchange factors. The same contraction holds on every dimension with the same \(\beta\).

Write \(f=f_T\), \(g=f_{T'}\) and \(\Delta=f-g\). On applying this product heat at time \(\beta\) to the densities at baseline \(t-\beta\), (2)'s already proved \(L^2\) formula yields
\[
                  \|\Delta\|_4=O_B(\sqrt S),\qquad
                  \|f-1\|_4+\|g-1\|_4=O_B(\sqrt n\,e^{-t}).                \tag{7}
\]
For the difference, shifting \(t\) by a constant scales each shell energy by at most \(e^{4\beta}\). For each density separately, bound its squared frequency sum at the shifted heat by \(\theta(2(t-\beta-B))^n-1\).

All fixed positive and negative density moments needed next are uniformly bounded. In fact \(f\) is the convolution of the scalar product density at time \(t-B\) and a probability measure (the remaining positive semidefinite Gaussian). For each fixed \(r\ge1\) or \(r<0\), Jensen gives
\[
   \int f^r\,dU\ \le\
   \left(\int_{\mathbb T}
       \left(\sum_{k\in\mathbb Z}e^{-(t-B)k^2}e^{2\pi i k y}\right)^r dy
   \right)^n
   = 1+O_{r,B}(n e^{-2t}).
\]
The scalar estimate follows by expansion around 1 with zero first-order integral and uniform scalar variation \(O_B(e^{-t})\). The same bounds hold for \(g\), and Hölder with (7) shows in particular \(\|1/g-1\|_2=o(1)\).

Under the reference \(Q\), put \(X=f/g-1\). It has mean zero and
\[
 \mathbb E_Q X^2=\int \Delta^2/g\,dU=S(1+o_B(1)),
\]
since the denominator replacement error is bounded by \(\|\Delta\|_4^2\|1/g-1\|_2=o(S)\). For any fixed \(j\ge0\) the quantities \(\mathbb E_Q[|X|^3(1+(1+X)^{-j})]\) are \(O_{B,j}(S^{3/2})\). For example the integrals are \(\int|\Delta|^3(g^{-2}+g^{j-2}f^{-j})\,dU\); use (7) and the fixed density moments by Hölder. On \(x>-1\), the third-order log remainder is bounded by \(C |x|^3(1+(1+x)^{-3})\), by integrating the third derivative along the segment. The mean-value bound also gives \(|(\log(1+x))^2-x^2|\le C |x|^3(1+(1+x)^{-3})\) by factoring the difference of squares and bounding the first- and second-order remainders. The third absolute moment of \(\log(1+X)\) is \(O_B(S^{3/2})\) by the first-derivative bound. Since \(S\le O_B(n e^{-2t}+(n e^{-2t})^2)=o(1)\), the log likelihood \(\log(f/g)\) under \(Q\) has mean \(-S/2(1+o(1))\), variance \(S(1+o(1))\), and the stated third moment. Reversing the laws gives the opposite mean under \(P\) and the same variance and third-moment bound. The Hellinger comparison follows from \(|(\sqrt{1+x}-1)^2-x^2/4|\le C|x|^3\) for all \(x\ge-1\); prove this first on \(|x|\le1/2\) by Taylor and then use the square-root difference formula on its complement.

For \(0<\tau<\infty\), the sum of \(m\) independent log likelihoods has limiting mean \(+\tau/2\) under \(P^{\otimes m}\) and \(-\tau/2\) under \(Q^{\otimes m}\), with common limiting variance \(\tau\). The Lyapunov condition holds since \(mS^{3/2}\to0\). The endpoint \(0\) in these continuous limiting normal distributions is a continuity point, so the difference of probabilities of a positive total log likelihood equals the limit in (3), as the set where one density exceeds the other realizes TV. For \(\tau=0\), the product squared Hellinger distance is \(o(1)\), by the affinity formula. For \(\tau=\infty\), product affinity decays to zero and bounds \(1-\mathrm{TV}\) above. The proof compares two fully specified product laws; it does not replace a single shared random heat by independent random heats across rows.

## 4. A dyadic one-place example, and the actual source prior

The real projectors \(B_j\), \(0\le j<n/2\), onto the paired odd-root Fourier planes satisfy \(B_j B_k=\boldsymbol1_{j=k}B_j\), \(\operatorname{tr} B_j=2\), \(\sum_jB_j=I\), and \((B_j)_{ii}=2/n\). Their coefficient matrix entry in positions \(i,h\) is \((2/n)\cos((i-h)(2j+1)\pi/n)\). Thus any canonical heat has all diagonal entries equal to its mean width-square in heat units. For two stipulated alternatives having equal mean, the first shell in (1) is identical; specifically at \(a=b=0\), for
\[
                          H=\eta(B_j-2I/n),\qquad J=0 ,
\]
with any given bounded \(\eta\), we obtain
\[
               S=(16+o(1))\,\eta^2 e^{-4t}.
\]
Indeed all entries have size \(O(|\eta|/n)\), so the pair expression in (1) is \((8+o(1))e^{-4t}\|H\|_{\rm F}^2\), and \(\|H\|_{\rm F}^2=(2-4/n)\eta^2\). Two different fixed places at the same stipulated amplitude give \((32+o(1))\eta^2e^{-4t}\). A pure mean change instead has leading \(2n e^{-2t}(e^{-a}-e^{-b})^2\). The scales are different because all unit-frequency marginals are identical for equal mean. The result does not imply any separation about labels.

In the canonical normalization of [PRSD, Definition 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), the realized squared widths \(r_j^2\) have the deterministic floor \(\alpha^2 f(n)^2/2\) at every paired complex place, where \(f(n)=\omega(\sqrt{\log n})\). The codifferent coordinate change multiplies length by \(\sqrt n\), and folding by \(q\) multiplies it again by \(q\). Therefore the **phase heat** has minimum eigenvalue at least
\[
                             t_*=\pi n(\alpha q)^2 f(n)^2/2 .
\]
Its centered phase density, conditionally on any realized common widths, satisfies
\[
           \|p-1\|_\infty\le \theta(t_*)^n-1=O(n e^{-t_*})
                   \quad\text{when } n e^{-t_*}=o(1).
\]
This uses only the floor, so no bounded-deviation assumption on the anisotropic prior is needed here. Every polynomial-row conditional phase law is within \(O(mn e^{-t_*})\) of Haar product, by union coupling. Integrating over the **one shared width draw** preserves that bound, even for the joint comparison to the product of the same width prior and independent Haar phases. With the width–modulus assumption \(\alpha q=\omega(1)\) in PRSD's Theorem 6.2, this is negligible. Thus a proposed alternative interface that uses only the grid phase is not automatically informative about the realized width in that model. PRSD does not assume that the realized width can be inferred from the phase, so this is not a gap in the published reduction. It says nothing about the information of the full responses, other models, or actual parameter choices.

The scalar Fourier-moment formula is classical, e.g. [Kurz et al., parameter estimation for the bivariate wrapped normal](https://isas.iar.kit.edu/pdf/CDC15_Kurz.pdf). [Cho–Jang, arXiv:2610.37526v1](https://arxiv.org/abs/2610.37526v1) analyze intrinsic completion and statistical uniformity for general covariance on a fixed torus. [The fixed-heat wrapped compensation theorem](ring-lwe-wrapped-compensation-fisher.md) in this repository studies a different minimax event probability at fixed heat. [The anisotropic theta cutoff](anisotropic-dyadic-theta-cutoff.md) controls absolute Gaussian sums and a smoothing window without forming paired relative likelihoods. The new statement here is the growing-dimensional, relative two-shell formula and actual pairwise product-distance limit, including the regime \(ne^{-2t}\to0\) where a uniform pointwise Haar approximation need not hold. Nothing here eliminates a decision oracle or a quantum step, and neither a width-inference algorithm nor a test of an implementation is provided.

The accompanying verifier uses only exact, finite, synthetic Fourier-shell and projector fixtures. It does not generate or analyze Ring-LWE observations.
