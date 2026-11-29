# All-scale shifted Gaussian stock on sparse signed-graph ideal charts

A known Gaussian on a lattice need not have a useful short-basis certificate at its requested width. Here a bounded-width signed-graph chart supplies a different certificate: it gives both a deterministic logarithmic normalizer and a classical sampler, at every binary-encoded scale and every **given** shift. A strong component can contain a very stiff frustrated part or can expose an extremely broad common mode. Neither forces the entire integer alphabet, or the rank of a Schur correction, to be small.

## 1. Result

Let a supplied loopless signed multigraph on \(n\ge 1\) vertices have a supplied tree decomposition of width at most \(w\). Take rational nonnegative pin weights \(a_i\), rational nonnegative edge weights \(b_e\), and signs \(\sigma_e\in\{\pm1\}\), and form
\[
 E(x)=\sum_i a_i x_i^2+\sum_{e=ij}b_e(x_i-\sigma_e x_j)^2 .
\]
Assume \(E\) is positive definite; ignore zero-weight forms and let \(m\) count all others. Let \(c\in\mathbb Q^n\) be supplied. Set \(Z=\sum_{x\in\mathbb Z^n}e^{-\alpha E(x-c)}\) with fixed \(\alpha=1\) or \(\pi\).

**Theorem.** For fixed \(w\), one can compute \(\log Z\) deterministically to absolute error \(2^{-P}\) and draw from the normalized law to TV error \(2^{-P}\), in bit time polynomial in the complete input length and \(P\). The randomized algorithm can be capped at that time. A single computation can use exponentially stiff edges and exponentially broad directions; no numerical stiffness, condition number, shift or Schur-rank bound is imposed. Signs need not admit a common gauge.

The increase over the [centered multiscale normalizer](https://github.com/mxym/math/blob/ad1474eddf5a2ff945d62fa1baaec8789a63768f/research/euclidean-tensor-geometry/theoretical-cryptography/multiscale-sparse-gaussian-elimination.md) is not just replacing \(x\) by \(x-c\): the shifted normalizer can be exponentially small in the **numerical** input. The shifted quotient needs a relative cutoff, and the signed moment computation needs local weights calibrated before evaluating exponentials. The [relative layer cutoff](https://github.com/mxym/math/blob/c29f1f2f92fcbf9c528b354a1a7bb2a3013d2de3/research/euclidean-tensor-geometry/theoretical-cryptography/stiff-signed-graph-gaussian-cutoff.md) alone instead requires inverse-polynomial global stiffness. We combine that argument on the strong quotient with a min-sum calibration and conditional sampling.

## 2. A relative cutoff confined to the strong quotient

Use \(K=512(m+1)(n+P+40)\). Call a form strong at weight at least \(1/K\). A component of the strong edge graph, including singletons, is free if it has no strong pin and its edge signs admit a consistent gauge. For a free component \(C\), fix one root \(i_C\), choose consistent signs \(\tau_i\) with \(\tau_{i_C}=1\), and write \(x_i=y_i+\tau_i z_C\), with \(y_{i_C}=0\). Elsewhere write \(x_i=y_i\). This is an integer bijection. In the same real chart, write the given center as \((\bar y,\bar z)\). With \(u=y-\bar y\), \(v=z-\bar z\), write the energy as
\[
 E_s(u)+E_w(u,v)=u^{\mathsf T}Bu+2v^{\mathsf T}Lu+v^{\mathsf T}Av.
\]
The strong energy is positive definite in the unfixed coordinates \(u\): inside a pinned component a zero makes all coordinates zero, an inconsistent cycle does the same, and in a free component the root is fixed to zero. Each weak form has derivative in \(v\) of Euclidean norm at most 2, so \(0\prec A\preceq 4m I/K\) if there are any free coordinates. In the zero-dimensional cases use empty matrices and empty sums.

Let
\[
 d(u)=u^{\mathsf T}L^{\mathsf T}A^{-1}Lu,\quad
 S(u)=u^{\mathsf T}Bu-d(u),\qquad
 C_A=\frac{(\pi/\alpha)^{\dim(v)/2}}{\sqrt{\det A}}.
\]
Because the weak part is a sum of squares, \(0\le d(u)\le E_w(u,0)\) and
\[
 E_s(u)\le S(u)\le E_s(u)+E_w(u,0).
\]
Poisson in the free integer coordinates gives
\[
 \sum_z e^{-\alpha E(x-c)}
   = C_A e^{-\alpha S(u)}(1+\delta_u),
 \quad |\delta_u|\le
  \sum_{j\in\mathbb Z^{\dim(v)}\setminus\{0\}}
             e^{-(\pi^2/\alpha)j^{\mathsf T}A^{-1}j}
     < 2^{-P-24}.
\]
The last bound follows from \(A\preceq4m I/K\), \(\alpha\le4\), and the scalar geometric bound on \(\sum_{\ell\ge1}e^{-s\ell^2}\). The phase coming from the arbitrary shift has modulus one. The same estimate, at adjusted \(P\), applies on every coordinate cylinder of the \(y\)-box below.

Here is the needed **relative** strong cutoff. Holding the roots fixed, for each integer \(h\ge1\),
\[
 \sum_{\|u\|_\infty>2nh} e^{-\alpha E_s(u)}
       \ \le\ n e^{-h^2/K}\sum_y e^{-\alpha E_s(u)}.                 \tag{1}
\]
Select a gap bigger than \(h\) in the ordered magnitudes above \(\|u\|_\infty/2\), counting the distance from that threshold as the initial gap. Move the coordinates above the gap by \(h\) towards zero. The roots have magnitude zero and are never moved. If \(\nu\) is the ternary signed indicator of the moved coordinates, every affected strong form decreases in squared magnitude by at least \(h^2\ell(\nu)^2\): for an edge crossing the gap this follows from the gap, while for an internal edge with nonzero \(\ell(\nu)\) the two magnitudes add. For a pin it is immediate. The nonzero \(\nu\) has \(E_s(\nu)\ge 1/K\) as a nonzero sum of strong integral squares. After moving, the selected coordinates are still a strict upper segment, so each image has at most \(n\) preimages. This proves (1), for any translated lattice and without finding a minimizing point.

Choose \(h_0=K(n+1)\), \(R_0=2nh_0\), \(U_0=16mR_0^2\). The strong mass in the box of radius \(R_0\) is at least half its total; on it \(\alpha E_w(u,0)\le U_0\), because \(|\ell(u,0)|\le2R_0\) for each weak form and each weight is at most 1. Hence the total \(S\)-mass is at least \(e^{-U_0}/2\) times the total strong mass. Use
\[
 h_1=K(U_0+n+P+40),\qquad R=2nh_1,\qquad U=16mR^2 .
\]
Then the \(S\)-mass outside the radius-\(R\) box is at most \(2^{-P-24}\) times its total by (1). In particular the sampler need not truncate \(z\) on that box. The numbers of labels, moment degrees, and all radii here are polynomial in \(n,m,P\), not the numerical widths or the shift.

## 3. Min-sum calibration before the signed integration

Use the preceding box, optionally fixing any set of \(y\)-labels to specified values in the box. We describe the computation for each such Cartesian domain; these computations will also sample \(y\). On the original bags with roots fixed, compute min-sum messages of the **strong** forms, tabulated on the corresponding separator. Let \(M\) be the optimum strong energy. If \(m_b\) is the message from bag \(b\), with \(m_{\mathrm{root}}=M\), set
\[
 r_b(y_b)=E_{s,b}(u_b)+\sum_{j\text{ child of }b}m_j(y_{b\cap j})
                         -m_b(y_{b\cap \mathrm{parent}(b)}).
\]
Min-sum gives \(r_b\ge0\) on every allowed bag assignment. Cancellation along the tree gives \(\sum_b r_b=E_s(u)-M\) pointwise. These quantities use only exact rational arithmetic. Write the box normalizer after removal of the factors \(C_A e^{-\alpha M}\) as
\[
 Z_{\rm cal}=\sum_y e^{-\alpha(\sum_b r_b(y_b)+E_w(u,0))}
                                      e^{\alpha d(u)} .
\]
The shift \(\bar y\) can have large binary numerator; evaluating \(u\) on its box still has polynomial bit length. The exponent \(0\le\alpha d(u)\le U\); also \(Z_{\rm cal}\ge e^{-U}\) by taking a minimizer of the finite strong problem. The minimizer need not be returned. Recalibrating **each** restricted box gives the same lower bound even on a rare branch.

Replace the last exponential by \(\sum_{j\le J}(\alpha d(u))^j/j!\), where \(J=\lceil 8(U+P+40)\rceil\). The relative tail is less than \(2^{-P-24}\). The polynomial can be computed without a dense factor of scope equal to the Schur complement. Use the common Gaussian with density proportional to \(e^{-z^{\mathsf T}Az}\); its expectation of \(e^{-2\xi z^{\mathsf T}Lu}\) is \(e^{\xi^2 d(u)}\). Truncate at degree \(2J\), integrate each coefficient, and use \(\alpha^j\) on degree \(2j\) at the end.

In the original tree decomposition add \(z_C\) to every bag meeting a free component \(C\). The bags meeting \(C\) form a connected subtree because \(C\) is connected in the original graph. The augmented bags have size at most \(2(w+1)\), including any roots that can be discarded. The pure continuous factors \(e^{-z^{\mathsf T}Az}\), each weak bilinear Taylor factor, and each calibrated discrete factor fit the augmented bags. Eliminate in bounded width as in the centered algorithm: products are truncated in \(\xi\), sums are over the finite labels, and integrations use rational conditional Gaussian moments. The quadratic in the live continuous variables does not depend on \(\xi\) or on the discrete labels. For a pivot with current term \(az_i^2+2 z_i b^{\mathsf T}z_{\rm rest}\), use mean \(-b^{\mathsf T}z_{\rm rest}/a\), variance \(1/(2a)\), and track the Gaussian normalization separately. Each degree-\(j\) polynomial in the live continuous variables has degree at most \(j\). This proves a polynomial arithmetic count for fixed \(w\).

For bit precision, round all calibrated discrete and weak-discrete factors to dyadics in \([0,1]\) before integration. If their total count is \(D\) and the number of box assignments is at most \((2R+2)^n\), absolute errors at most
\[
  2^{-P-40}\big/\bigl((D+1)(2R+2)^n e^{2U}\bigr)
\]
per factor suffice: the terminal polynomial for each assignment is nonnegative and at most \(e^U\), and \(Z_{\rm cal}\ge e^{-U}\). Exponential evaluation may return zero on sufficiently negative arguments, without encoding their exponential sizes. All remaining elimination steps can be exact rational, even if signed intermediate terms cancel. The rational Schur pivots and conditional moments have polynomial bit length by determinant bounds and the degree bound. To see that this also holds for the messages, take a common denominator for the finitely many local entries and moment maps. Each product term uses at most one entry per original factor and one per eliminated-variable map, and the logarithm of the number of products summed is polynomial. Denominators and signed numerator bounds therefore have polynomial bit size. For \(\alpha=\pi\), keep the degree coefficients rational until the final evaluation at \(\pi^j\); their polynomial bit lengths give a polynomial guard precision. Finally take \(\log Z_{\rm cal}-\alpha M+\log C_A\), not an explicit dyadic approximation of the possibly out-of-range \(Z\).

## 4. Sampling at the same precision

First generate the finite \(y\)-marginal proportional to \(e^{-\alpha S(y-\bar y)}\) on the box, using sequential conditional probabilities from §3. For a proposed value evaluate its restricted normalizer by recalibration; recover normalized probabilities by subtracting the largest log weight. Factors \(C_A\) common to these choices cancel. Uniform relative accuracy of all these computations gives uniform TV error per coordinate, independent of how small the conditioning event is. Dyadic categorical draws and \(P+O(\log(n+1))\) internal precision suffice. The Poisson and relative-cutoff estimates in §2 couple this finite proxy to the true \(y\)-marginal.

Given \(y\), the *actual* conditional law of \(z\) is the integer Gaussian with precision \(\alpha A\) and rational center \(\bar z-A^{-1}Lu\). All coordinate-basis Gram–Schmidt squared lengths in that precision are bounded by \(16m/K\). The backward one-dimensional sampler (as in [GPV, Thm. 4.1](https://web.eecs.umich.edu/~cpeikert/pubs/trap_lattice.pdf)) is applicable here with the explicit Poisson estimate: each scalar discrete sum differs relatively from its continuous normalizer by at most \(2\sum_{j\ge1}e^{-\pi^2 j^2 K/(16m)}\), uniformly at its conditional center. Multiplication of those factors gives error less than \(2^{-P-24}\). One-dimensional integer Gaussian draws can be capped at polynomial bit cost and error \(2^{-H}\) even at large numerical widths, e.g. using interval-CDF inversion with finite-difference sums of the truncated Gaussian series as in the [scalar bit-precision result](https://github.com/mxym/math/blob/da21c8c3ddccfab9c430718a895d902a63f26b72/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-entropy-efficient-fair-bit-stock.md). Exact rational conditional mean updates, plus scalar evaluation with the indicated guards, preserve the law by a sequential TV hybrid. The conditional centers have bounded bit length on the capped paths: each scalar output is in a Gaussian tail cutoff about a conditional affine rational center, and all pivot ratios and cutoff radii have logarithms of polynomial size. Return the affine integer chart inverse \((y,z)\mapsto x\). This samples the whole law, not just normalized residual labels or continuous weak directions.

## 5. A standard canonical ideal and the source interface

Let \(n\ge2\) be dyadic, \(\zeta\) a root of \(X^n+1\), and \(R=\mathbb Z[\zeta]\). The standard real canonical metric on \(R\) is \(n\) times the coefficient metric in squared lengths. Suppose the ideal is given with a generator \(\gamma=a+b\zeta^k\), \(a,b\in\mathbb Z\), \(1\le k<n\), \(\gamma\ne0\). In its given principal basis the centered or known-shift spherical precision is proportional to \((aI+bU^k)^{\mathsf T}(aI+bU^k)\), where \(U\) is the negacyclic signed shift. For \(ab\ne0\) decompose it as a unary term \((|a|-|b|)^2\|u\|^2\) plus \(|ab|\sum_i(u_i-\sigma_i u_{\pi(i)})^2\), with \(\pi,\sigma\) given by the signed permutation \(-\operatorname{sgn}(ab)U^k\). The interaction graph is a union of cycles with width at most two, including signed parallel edges in two-cycles. Monomials give independent coordinates. A given rational center in the canonical power-coefficient chart can be carried to this basis by rational linear algebra. With rational squared width \(r^2\), the common rational energy factor is \(n/r^2\), and \(\alpha=\pi\). This holds for every width, not just the smoothing regime or shifts onto lattice points.

The indicated ideal family need not have small additive exponent. For \(ab\ne0\), \(\gcd(a,b)=1\), \(n\) even, and odd \(k\), a cyclotomic automorphism sends the quotient to the one for \(a+b\zeta\). Its additive group is cyclic of order \(a^n+b^n\): multiplication by \(b\) is invertible modulo this integer, so \(\zeta=-a/b\) defines a surjection to the cyclic quotient, whose order equals the determinant of the multiplication matrix. This example identifies a chart unrelated to assuming the ideal contains a small prescribed integer multiple. It does not classify which arbitrary supplied ideals admit such a chart.

[Peikert–Regev–Stephens-Davidowitz (PRSD), Def. 6.4 and Lem. 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) assume independent stock on the input ideal at a spherical width \(r\ge\sqrt{2}q\eta(I)\) and one-place enlargements. On the explicit ideal family above, this theorem supplies the spherical sampler at every **prescribed** shift. At the original smoothing radius it can be composed with the [one-width widening interface](https://github.com/mxym/math/blob/ad1474eddf5a2ff945d62fa1baaec8789a63768f/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-single-width-widened-stock.md) to generate the declared enlarged stock using the supplied matrix factors. The uses here have a positive rational squared baseline width and the bit-accuracy inputs required by that interface. The smoothing condition is a premise, not a test produced by this result. This composition uses the coefficient isometry and the corresponding scaled width; it does not assume the widened metric itself has the sparse chart. Use \(P+\lceil\log_2 N_{\rm draws}\rceil+O(1)\) bits per fresh draw to obtain whole-stock TV \(2^{-P}\). No access to a Gaussian stock oracle is needed **for those supplied ideals**. This does not remove PRSD's decision oracle, its outer quantum step, its radius premise, or its general-ideal requirement. No observation with an unknown center is input.

[Barvinok, *Computing the Theta Series*](https://www.theoryofcomputing.org/articles/v022a009/v022a009.pdf), §§2–3, treats shifted forms under spectral hypotheses with randomized relative approximation. Bounded-width finite-domain elimination and Poisson smoothing are prior tools. The specific extension here combines a strong **relative** quotient cutoff with local min-sum calibration of a signed-moment evaluation, for all scales and known shifts, and then samples the actual broad conditional law. The accompanying standard-library replay checks finite algebraic identities and cutoff bookkeeping on synthetic graphs, not a cryptographic protocol, Gaussian sampler benchmark or general security assertion.
