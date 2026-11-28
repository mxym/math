# Inverse rigidity of a nearly orthogonal power basis

Column-normalized power bases can be exactly orthogonal, as for a regular polygon of conjugates. We give a dimension-uniform inverse theorem near this equality, with sharp radial, mean square, and uniform angular scales. The logarithmic loss in the uniform matching bound is real even for conjugation-symmetric nodes and for monogenic orders. A spectral formula also identifies which angular errors survive in an aggregate Gaussian approximation.

## 1. Statement

Let \(\alpha_0,\ldots,\alpha_{n-1}\) be distinct nonzero complex numbers, \(n\ge2\), and let
\[
 d_k=\sum_j|\alpha_j|^{2k},\qquad
 M_{jk}=\alpha_j^k/\sqrt{d_k}\quad(0\le j,k<n),\qquad
 \varepsilon=\|M^*M-I\|_{\rm op},\qquad
 r=\Big(\prod_j|\alpha_j|\Big)^{1/n}.
\]
All constants below are absolute. If \(\varepsilon\le\varepsilon_0\) for a sufficiently small absolute constant, then:

* **Radial.** \(\max_j|\log(|\alpha_j|/r)|\le C\varepsilon/n\).
* **Angular.** There is a cyclic ordering of the nodes and a rotation of the regular \(n\)-gon for which the ordered angular errors, as real lifted angles, satisfy
\[
 \max_j|\theta_j-\theta_0'-2\pi j/n|\le C\varepsilon(1+\log n)/n,\qquad
 \left(\frac1n\sum_j|\theta_j-\theta_0'-2\pi j/n|^2\right)^{1/2}
       \le C\varepsilon/n.                                             \tag{1}
\]
Every successive angular gap is \( (2\pi/n)(1+O(\varepsilon))\), including the wrap.
* **Coefficients.** If \(\prod_j(z-\alpha_j)=z^n+\sum_{k<n}a_k z^k\), then
\[
                  \sum_{1\le k<n}|a_k|^2r^{2(k-n)}\le C\varepsilon^2.    \tag{2}
\]
In particular orthogonality is equivalent to the polynomial being a binomial. For an integral monic polynomial that is not a binomial, \(\varepsilon\ge c/|a_0|\). This bound is sharp in order for some irreducible families with slowly growing norm. An irreducible integral unit generator at defect below an absolute constant must have minimal polynomial \(z^{2^m}+1\).
* **Converse and sharpness.** The weighted coefficient \(\ell^1\) norm \(\sum_{k=1}^{n-1}|a_k|r^{k-n}\), when small, gives \(\varepsilon\) at most a constant times that norm. Weighted \(\ell^2\) tending to zero need not imply \(\varepsilon\to0\). The radial, angular gap, and angular RMS scales above cannot be improved; the angular supremum bound also cannot be improved in general, even allowing any bijection and rotation.

On the circle variant all radii are equal. Put \(t_j=n\theta_j/(2\pi)\) in cyclic order, and set \(\lambda_j=e^{2\pi i t_j}\), \(\widehat\lambda_k=n^{-1}\sum_j\lambda_j e^{-2\pi i jk/n}\). Then
\[
     \|M^*M-I\|_{\rm F}^2
       =(1+O(\varepsilon))\,\frac1n
                    \sum_{k=1}^{n-1} k(n-k)|\widehat\lambda_k|^2.        \tag{3}
\]
In particular small operator-norm distortion need not be small in total variation for a Gaussian, even after optimizing over all product laws.

## 2. Radial compression and the companion column

The row Gram \(MM^*\) has the same spectral defect. Let \(R_{\max}\) and \(R_{\min}\) be the two extreme radii and \(u=\log(R_{\max}/R_{\min})\). The difference of the associated squared row norms is at most \(2\varepsilon\), and at least
\[
  \sum_{k=0}^{n-1}\frac{R_{\max}^{2k}-R_{\min}^{2k}}{nR_{\max}^{2k}}
         =\frac1n\sum_{k=0}^{n-1}(1-e^{-2ku})
         \ \ge\ \frac13(1-e^{-nu}).
\]
There are at least \(n/3\) terms with \(k\ge n/2\), including \(n=2,3\). Thus \(u\le C\varepsilon/n\), proving the radial assertion because \(r\) is between the extremes.

Scale the nodes by \(1/r\), leaving \(M\) unchanged; use \(d_k'=d_k/r^{2k}\) for the resulting norms. Let \(Z\) be diagonal with entries \(\alpha_j/r\) and \(C=M^{-1}ZM\). Since \(MM^*=I+O_{\rm op}(\varepsilon)\) and \(Z^*Z=I+O_{\rm op}(\varepsilon/n)\), we have
\[
               C^*C=M^*Z^*(MM^*)^{-1} ZM=I+O_{\rm op}(\varepsilon).
\]
The first \(n-1\) columns of \(C\) are \(\sqrt{d'_{k+1}/d'_k}\,e_{k+1}\), for \(k=0,\ldots,n-2\). The last is \(w\) with entries \(w_k=-a_k r^{k-n}\sqrt{d'_k/d'_{n-1}}\), by the polynomial satisfied at each node. The entries of the last column of \(C^*C-I\) before its diagonal entry are exactly \(\sqrt{d'_{k+1}/d'_k}\,w_{k+1}\). Its Euclidean norm is \(O(\varepsilon)\); all ratios of the \(d'_k\) are \(1+O(\varepsilon)\) by the radial bound. This proves (2).

If \(\varepsilon=0\), (2) yields the binomial, whose nodes do give a unitary Fourier matrix after column normalization. For an integral polynomial, any nonzero intermediate coefficient has absolute value at least one and \(r^n=|a_0|\ge1\), so its contribution to the square root in (2) is at least \(1/|a_0|\). The bound with an absolute \(c\) also holds if \(\varepsilon>\varepsilon_0\). In the unit case \(a_0=\pm1\). Irreducibility rules out \(z^n-1\) for \(n\ge2\), and \(z^n+1\) is irreducible exactly when \(n\) is a power of two (factor through its odd part otherwise; in the power-of-two case shift by one and use Eisenstein at 2).

The radial part also reduces the angular proof to unit-circle nodes. Write \(u_j=\log(|\alpha_j|/r)\). The unnormalized scaled matrix \(T_{jk}=(\alpha_j/r)^k/\sqrt n\) equals \(M\operatorname{diag}(\sqrt{d'_k/n})\), so \(T^*T=I+O_{\rm op}(\varepsilon)\). The angle-only matrix \(V_{jk}=e^{ik\theta_j}/\sqrt n\) is
\[
      V=\sum_{\ell\ge0}\operatorname{diag}((-u_j)^\ell)\,
                   T\,\operatorname{diag}(k^\ell)/\ell!.
\]
Thus \(\|V-T\|_{\rm op}\le \|T\|_{\rm op}(e^{n\max|u_j|}-1)=O(\varepsilon)\) and \(V\) is invertible with defect \(O(\varepsilon)\). In particular the angles are distinct.

## 3. Uniform control of successive gaps on the circle

Work in circle units \(\mathbb R/n\mathbb Z\); the target gap is one. Write \(t_j\) for the nodes in increasing cyclic order, \(V_{jk}=e^{2\pi i k t_j/n}/\sqrt n\), \(A=VV^*\), and \(\eta=\|A-I\|_{\rm op}\). All lemmas in Sections 3–4 take \(\eta\) below an absolute threshold. The normalized Dirichlet kernel is
\[
  D_n(x)=\frac1n\sum_{k=0}^{n-1}e^{2\pi i kx/n},\qquad
  |D_n(x)|=\frac{|\sin(\pi x)|}{n|\sin(\pi x/n)|}.
\]
For circle distance at most \(1/2\), its modulus is at least \(2/\pi\); off-diagonal entries \(A_{ij}\) are bounded by \(\eta\), so the nodes are separated by more than \(1/2\). For any \(t\), evaluating \(V\) on its norm-one kernel vector at \(t\) gives \(\sum_j|D_n(t_j-t)|^2\ge1-\eta\). At circle distance \(x\in(0,n/2]\), \(|D_n|\le1/(2x)\); separation bounds the contribution of nodes at distances at least \(L\ge1\) by \(C/L\). In particular the gaps are at most \(2L\) for some absolute \(L\).

The two endpoints of a gap \(g\in(1/2,2L]\) give \(|\sin\pi g|\le 2\pi L\eta\). Hence \(g\) is within \(C_L\eta\) of a positive integer. If an arc from \(t_j\) to its next node has its integer at least two, there is no node within \(3/4\) of \(t=t_j+1\). Increase the fixed \(L\) if necessary so the contribution of distances \(\ge L\) to the kernel norm at \(t\) is at most \(1/4\). For any of the remaining \(O(L)\) nodes distinct from \(t_j\), use the entry with \(t_j\) to bound
\[
  |\sin\pi(t_i-t)|=|\sin\pi(t_i-t_j)|
       \le \pi(L+1)\eta .
\]
Here a shortest lift may be used in the bound on the denominator; changing the lift by \(n\) preserves the sine modulus. The same numerator is zero for \(t_i=t_j\). Because all these nodes are at distance at least \(3/4\) from \(t\), the contribution of the remaining nodes is \(O_L(\eta^2)\), contradicting \(1-\eta\) when \(\eta\) is small. Thus every gap is \(1+O(\eta)\). We will use both this estimate and the coarser absolute gap bound for an interval of ordered nodes.

## 4. A commutator and a multiscale phase lift

For a consecutive cyclic index interval \(I\) of size \(m\), let \(A_I\) be its row Gram submatrix, \(Z_I=\operatorname{diag}(e^{2\pi i t_j/n}:j\in I)\), \(\lambda_I=(e^{2\pi i t_j}:j\in I)\), and \(\mu_I=m^{-1}\sum_{j\in I}\lambda_j\). The geometric series gives the exact rank-two identity
\[
         n(A_I-Z_I A_I Z_I^*)=\mathbf 1\mathbf 1^*-\lambda_I\lambda_I^* .
                                                                         \tag{4}
\]
The norm on the right is \(m\sqrt{1-|\mu_I|^2}\), by diagonalizing the difference of two norm-one projections on their span. On the left one may replace \(A_I\) by \(A_I-I\). On the arc covering the interval, \(Z_I\) differs from a scalar unitary by \(O(m/n)\) in operator norm by the gap bound. For any \(B\),
\(\|B-Z_I B Z_I^*\|_{\rm op}\le2\|Z_I-z_0I\|_{\rm op}\|B\|_{\rm op}\) for \(|z_0|=1\). Consequently every interval satisfies
\[
  1-|\mu_I|^2=\frac1m\sum_{j\in I}|\lambda_j-\mu_I|^2\le C\eta^2 .        \tag{5}
\]
For \(I\subset J\) with comparable sizes, Cauchy–Schwarz on \(I\) gives \(|\mu_I-\mu_J|\le\sqrt{|J|/|I|}\sqrt{1-|\mu_J|^2}\). Therefore the arguments of their nonzero means are within \(O(\eta)\) modulo \(2\pi\). The same holds for any adjacent cyclic intervals of comparable sizes, by passing through their contiguous union.

Use the balanced binary partition of \(0,\ldots,n-1\) obtained by cutting an interval into two contiguous intervals of sizes differing by at most one, retaining each singleton as itself at later levels. At any depth the lengths differ by at most one, until the entire partition is singletons at depth \(\lceil\log_2 n\rceil\). Choose a real argument \(a_{\rm root}\) for the mean of all nodes, and at each split choose the child argument lift \(a_I\) closest to its assigned parent. Each change is \(O(\eta)\). Furthermore, at any level the selected lifts of consecutive blocks (including the wrap) differ by \(O(\eta)\): inductively, their parents are consecutive or the same, so their new raw difference is at most the previous \(O(\eta)\) and two changes \(O(\eta)\), less than \(\pi\) for small enough \(\eta\). Their modulo difference is \(O(\eta)\) with the same absolute bound available at every level by (5) on the adjacent intervals. This proves the induction with a uniform constant, not one growing by level.

Write \(a_j\) for the singleton lifts. By the gap estimate, \(a_{j+1}-a_j=2\pi(t_{j+1}-t_j-1)\) in an increasing lift \(t\), with cyclic convention at the wrap: both quantities agree modulo \(2\pi\) and are \(O(\eta)\). Thus a fixed integer \(b\) makes
\[
                         t_j=b+j+a_j/(2\pi)
\]
for all \(j\). Summing the level bounds gives \(|a_j-a_{\rm root}|\le C\eta(1+\log n)\), proving the uniform part of (1) with the regular rotation corresponding to \(b+a_{\rm root}/(2\pi)\). The equality of lifted increments is necessary here; simply approximating each phase modulo \(2\pi\) would not provide the asserted matching when \(\eta\log n\) is large.

The RMS bound for the **same** rotation has no logarithmic loss. Sample a uniform leaf, and let \(\mathcal F_\ell\) give its interval at level \(\ell\). The mean \(M_\ell=\mathbb E[\lambda_j\mid\mathcal F_\ell]\) is a complex martingale. Put \(D_\ell=M_\ell-M_{\ell-1}\). By (5), \(|M_\ell|\ge1-C\eta^2\), \(|D_\ell|\le C\eta\), and conditional remaining energy is
\[
       \mathbb E\!\left[\sum_{k>\ell}|D_k|^2\ \middle|\ \mathcal F_\ell\right]
          = \mathbb E[|\lambda_j-M_\ell|^2\mid\mathcal F_\ell]
          =1-|M_\ell|^2\le C\eta^2 .
\]
The argument change is
\(\Im(D_\ell/M_{\ell-1})+O(|D_\ell|^2)\), from the analytic logarithm near one. The first terms are real martingale differences whose sum has second moment \(O(\eta^2)\) by orthogonality. For the error sum, the diagonal contributions to \(\mathbb E(\sum_\ell |D_\ell|^2)^2\) are at most \(C\eta^2\sum_\ell\mathbb E|D_\ell|^2\), and the cross terms satisfy the same bound by conditioning at their earlier level and using the remaining energy identity. Therefore the errors have \(L^2\) norm \(O(\eta^2)\). It follows that \(\mathbb E|a_j-a_{\rm root}|^2=O(\eta^2)\). This proves (1) after returning to radians and applying Section 2.

## 5. Sharpness and a converse

**Uniform angular logarithm.** Take \(n\) divisible by four and centers \(c=n/4,-c\) in the cyclic group of indices. Set
\[
 t_j=j+a\{\log(1+\operatorname{dist}_n(j,c))-
                     \log(1+\operatorname{dist}_n(j,-c))\},
             \qquad 0<a\le c_0/(1+\log n)^2 .
\]
This cloud is conjugation-symmetric. If \(d=\operatorname{dist}_n(i,j)>0\) in index units, the logarithmic displacements differ by at most \(2ad\). Thus the circular distance of the two shifted nodes is at least \((1-2a)d\), and the Dirichlet kernel gives
\[
 |A_{ij}|\le C a\sum_{\sigma\in\{c,-c\}}\frac{|\log(r_{i,\sigma}/r_{j,\sigma})|}{d},
       \qquad r_{i,\sigma}=1+\operatorname{dist}_n(i,\sigma).
\]
Each summand matrix has bounded operator norm, uniformly in \(n\). Indeed fix \(\sigma\), majorize \(d\) by the lower bound \(|r_{i,\sigma}-r_{j,\sigma}|\) when the radii differ, and discard equal-radius terms (their numerator is zero). Apply the weighted Schur test with weights \(w_i=r_{i,\sigma}^{-1/2}\); each radius occurs at most twice, so the row bound reduces to
\[
 \sup_{r\ge1}\sum_{s\ge1:\,s\ne r}
       \frac{|\log(s/r)|}{|s-r|}\sqrt{r/s}<\infty.
\]
For \(s\in[r/2,2r]\) the mean-value theorem gives each term at most \(C/r\). For the remaining dyadic ranges \(s/r\) between \(2^k,2^{k+1}\) or between \(2^{-k-1},2^{-k}\), their sum is at most \(C(k+1)2^{-k/2}\) by counting the integers in the range and bounding each term. This proves \(\eta=O(a)\) (an entry at \(c\) and its neighbor also gives \(\eta\ge c_1 a\) for large \(n\)). At the two centers the displacements are opposite, of magnitude \(a\log(1+n/2)\). They are less than \(1/8\) in absolute value for small enough \(c_0\). For any rotation of a regular polygon, any matching error in circle units must dominate the largest distance from the node phases modulo one to the common target phase. That maximum is at least half the circular distance of the two extreme phases, namely \(a\log(1+n/2)\). Thus the logarithm in (1) is unavoidable.

These examples can be taken as roots of polynomials defining actual monogenic orders, without claiming an effective bounded-norm construction. Any simple monic real polynomial \(F\) of degree \(n\) is a limit, for \(B\to\infty\), of \(B^{-n}F_B(Bz)\) where \(F_B\) is monic integral Eisenstein at 2: round each nonleading coefficient to an even integer after scaling by \(B^{n-k}\), and take the constant congruent to 2 modulo 4. The approximating coefficient errors tend to zero. Simple roots, the Gram defect, and the minimum bottleneck angular matching error depend continuously on these finite node sets. For each \(n\), take \(B\) sufficiently large that the defect and lower matching bound above are changed only by a fixed-factor slack. Rescaling the nodes does not change either angular error or column-normalized defect. Eisenstein gives an integral generator of degree \(n\); the claim is about its order, not necessarily an integral basis of the maximal order.

**Other scales.** Changing the radius of a single root of unity by the factor \(e^{a/n}\) keeps \(\varepsilon=O(a)\) by the exponential matrix expansion of Section 2 applied in reverse (before column normalization, then normalize). It has radial spread \(a/n\). For even \(n\), the angles \(t_j=j+1/2+a(-1)^j\) give \(\varepsilon=O(a)\) by the same expansion with imaginary exponents and have successive gap errors \(2a\). The two equally weighted classes of phases modulo one are separated by \(2a\) for small \(a\), so the RMS error of any matching to a rotated polygon in circle units is at least \(a\). The bounds in Sections 2–4 give \(\varepsilon=\Omega(a)\) in these examples.

**Coefficient converse.** Scale the nodes by \(1/r\), put \(b_k=a_k r^{k-n}\), and write the resulting polynomial as \(z^n-\zeta+\sum_{k=1}^{n-1} b_k z^k\) with \(|\zeta|=1\). If \(\delta=\sum|b_k|\) is sufficiently small, each root \(\omega\) of \(z^n=\zeta\) has exactly one node in \(|z-\omega|\le4\delta/n\). Indeed on the boundary with \(R=4\delta\), the linear term of \(z^n-\zeta\) has modulus \(R\), the remaining binomial sum is at most \(e^R-1-R\), and the perturbation is at most \(e^R\delta\). The discs are disjoint and Rouché's theorem applies. Writing the nodes as \(\omega_j e^{v_j}\) with \(\max|v_j|=O(\delta/n)\) and expanding the exponential entrywise as above, the scaled matrix differs from the unitary polygon matrix in operator norm by \(O(\delta)\), also after column normalization. For \(F(z)=z^n+2z+B\), \(B\equiv2\pmod4\) positive, this converse and (2) give \(\varepsilon\asymp B^{-1+1/n}\) as \(B\to\infty\); it is Eisenstein and \(\log B=o(n)\) realizes the order of the norm gap. Conversely, for fixed small \(c>0\), the polynomials \(z^n-1-(c/n)\sum_{k=1}^{n-1}z^k\) have weighted coefficient \(\ell^2\) norm tending to zero, \(r=1\), and one positive real root larger than \(1+c/(8n)\) (the polynomial is negative there, since the last sum has magnitude at least \(c/2\)). The discs argument ensures distinctness; the radial bound forces \(\varepsilon\ge c_2c\). Thus a small weighted \(\ell^2\) norm is a necessary, not in general a sufficient, condition.

## 6. Phase energy and a fully specified Gaussian example

For equal node radii, \(M=V\), \(A\) has diagonal exactly one, and its off-diagonal squared entries equal
\[
           \frac{|\lambda_i-\lambda_j|^2}
                {4n^2\sin^2(\pi(t_i-t_j)/n)}.
\]
By the gap estimate, circular distances of \(t_i,t_j\) are \(1+O(\varepsilon)\) times the cyclic index distances, uniformly in the pair. On distances \(x\in(0,n/2]\), the logarithmic derivative of \(\sin(\pi x/n)\) has absolute value at most \(1/x\); one may therefore replace the denominator by \(4n^2\sin^2(\pi(i-j)/n)\) at relative error \(O(\varepsilon)\). Parseval gives
\[
 \sum_{i\ne j}\frac{|\lambda_i-\lambda_j|^2}{4n^2\sin^2(\pi(i-j)/n)}
   =\frac1n\sum_{k=1}^{n-1}|\widehat\lambda_k|^2
                   \sum_{\ell=1}^{n-1}\frac{\sin^2(\pi k\ell/n)}
                                                {\sin^2(\pi\ell/n)} .
\]
The inner sum is \(k(n-k)\): include \(\ell=0\) in the squared Fourier sum of the first \(k\) coordinates, use Parseval \(nk\), and subtract \(k^2\). The two Gram defects have the same squared Frobenius norm, proving (3).

For example take even \(n\), \(t_j=j+1/2+(b/\sqrt n)(-1)^j\) with fixed \(b\). These nodes come in conjugate pairs, so the column Gram \(G=M^*M\) is real. Its diagonal is one, its operator defect tends to zero, and (3) gives \(\|G-I\|_{\rm F}^2\to\pi^2 b^2\), since the single nonconstant phase mode \(k=n/2\) has squared magnitude \(\sin^2(2\pi b/\sqrt n)\). By the [closest-product Gaussian theorem](https://github.com/mxym/math/blob/3c5bcc30eda14af54a217bc5dbc3bbd1bbf8d642/research/euclidean-tensor-geometry/theoretical-cryptography/weak-quadratic-closest-product-tv.md), the minimum TV distance of the fully specified \(N(0,G^{-1})\) over **all** real-coordinate products tends to \(2\Phi(\pi|b|/(2\sqrt2))-1\). In particular operator closeness alone misses nontrivial forward distributional dependence. This example is not a claim about a secret, an estimator, or a deployed parameter.

The known optimal Fourier configuration goes back to [Gautschi](https://www.cs.purdue.edu/homes/wxg/selected_works/section_01/052.pdf), and [Ortega-Cerdà–Saludes](https://arxiv.org/abs/math/0507533) provide the classical sampling context (minimal Marcinkiewicz–Zygmund arrays; see also the separated-node and uniform-weight characterization of [Chui–Zhong](https://doi.org/10.1006/jmaa.1999.6337)). Here the hypothesis is a quantitatively near-one square Gram, not just bounded sampling constants; the conclusions are radial, simultaneous lifted RMS/supremum stability with sharp separation, and coefficient/phase-energy rules. The canonical power-matrix interpretation and the exact dyadic isometry are given in [the embedding discussion of 2025/1080](https://opencryptology.org/2025/1080/versions/20250906T104824Z.pdf), not asserted as new. All conclusions concern a supplied polynomial or supplied forward geometry. No hardness or applicability to other bases is inferred.

The companion checker uses exact rational row-norm/real-root inequalities, exact Fourier multiplicity counts, and floating-point replays of the commutator, phase-energy, and lift identities, including a deliberately wrapped phase example. Its finite checks illustrate but do not prove the uniform estimates.
