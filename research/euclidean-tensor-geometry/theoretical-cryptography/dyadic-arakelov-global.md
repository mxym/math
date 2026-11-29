# The Arakelov size maximum over the full dyadic cyclotomic tower

Let \(d\) be a power of two, \(K=\mathbb Q(\zeta_{2d})\), and \(O=\mathbb Z[\zeta_{2d}]\). For \(d\ge2\) index the \(d\) embeddings by the odd residues modulo \(2d\), counting both members of every complex-conjugate pair. Let \(I\) be any nonzero fractional ideal, and let \(w_j=w_{-j}>0\) with \(\prod_j w_j=N(I)^{-2}\). Define
\[
 E_{I,w}(x)=\frac1d\sum_jw_j|\sigma_j(x)|^2,\qquad
 \Theta(t;I,w)=\sum_{x\in I}e^{-tE_{I,w}(x)} .
\]

**Theorem.** For every dyadic \(d\ge8\) and \(t\ge 3d\), and also for every dyadic \(d\ge64\) and \(t\ge2d\), one has
\[
               \Theta(t;I,w)\le \Theta(t;O,\mathbf1).
\tag{1}
\]
Equality in these ranges holds if and only if there exists \(\alpha\in K^\times\) with \(I=\alpha O\) and \(w_j=|\sigma_j(\alpha)|^{-2}\) at all embeddings. There is no archimedean eccentricity bound and no restriction on the ideal class.

The standard van der Geer–Schoof size function at degree zero is \(h^0(I,w)=\log\Theta(\pi d;I,w)\) with this normalization. Thus this proves the maximum-at-the-trivial-class assertion in [van der Geer–Schoof, Section 5](https://reneschoof.github.io/arakelov.pdf) for all dyadic cyclotomic fields of degree at least eight, with uniqueness. The rational and Gaussian-integer rings are principal and have one archimedean place, so their degree-zero classes are trivial. At degree four apply [Tran's Theorem 1.1](https://www.numdam.org/item/JTNB_2017__29_1_243_0.pdf) to the quadratic extension \(\mathbb Q(\zeta_8)/\mathbb Q(i)\). Together these facts give the standard assertion throughout the dyadic cyclotomic tower. This is a family case, not a proof for general Galois fields.

The main new step is an absolute count of short root-of-unity orbits **over each integral ideal determined by the element**. A Vandermonde across several different units, rather than a discriminant across one unit's conjugates, allows arbitrary archimedean weights. The elementary per-ideal bound below is valid for any CM field.

## 1. Weighted Vandermonde and pair separation within one ideal

In a CM field of degree \(d\) use the same normalization \(E=d^{-1}\sum_j w_j|\sigma_j(x)|^2\), \(\prod w_j=N(I)^{-2}\), and count all embeddings. For \(0\ne x\in I\), \(J=(x)I^{-1}\) is an integral ideal. If \(m=N(J)\), then
\[
      \prod_j w_j|\sigma_j(x)|^2=m^2,\qquad E_{I,w}(x)\ge m^{2/d}\ge1.
\tag{2}
\]
The second part is arithmetic–geometric mean.

Fix \(J\). If \(x_1,\ldots,x_N\) yield this same ideal, every \(x_a/x_1\) is a unit. Put \(u_a=(x_a/x_1)\overline{(x_a/x_1)}\in O^\times\), a totally positive unit. Two such \(u_a\)'s coincide if and only if the corresponding elements differ by a root of unity. In the nontrivial direction their quotient has all conjugate absolute values one, and a unit with this property is a root of unity by Kronecker's theorem. This last fact also follows by bounding all coefficients of all minimal polynomials of its powers by fixed binomial constants.

Take distinct root-of-unity orbits and put \(X_{j,a}=w_j|\sigma_j(x_a)|^2/m^{2/d}=c_j\sigma_j(u_a)\), where \(\prod_jc_j=1\). Let \(L\ge1\) be a lower bound on \(|N_{K/\mathbb Q}(u_a-u_b)|\) for distinct \(a,b\); \(L=1\) is always allowed. Then
\[
             \prod_j X_{j,a}=1,\qquad
             \prod_j|X_{j,a}-X_{j,b}|\ge L .
\tag{3}
\]
For a pair, use \((X_{j,a}+X_{j,b})^2=(X_{j,a}-X_{j,b})^2+4X_{j,a}X_{j,b}\). The geometric mean is superadditive on nonnegative lists: apply weighted AM–GM to the lists divided by their geometric means and multiply. Together with (3) and ordinary AM–GM, this gives
\[
 \frac{E_{I,w}(x_a)+E_{I,w}(x_b)}{2m^{2/d}}
             \ge \frac{\sqrt{4+L^{2/d}}}{2}.
\tag{4}
\]
Thus below the threshold on the right there is at most one root-of-unity orbit in that ideal, regardless of the weights.

For larger lists let
\[
 D_N=\max_{\substack{y_1,\ldots,y_N\ge0\\\sum_a y_a=N}}
              \prod_{a<b}(y_a-y_b)^2,\qquad \eta_N=D_N^{-1/(N(N-1))}.
\]
Write \(\bar X_j=N^{-1}\sum_a X_{j,a}\). Scaling the \(j\)-th list by this positive mean and using (3) yields
\[
 L^{N(N-1)}
  \le \prod_j\prod_{a<b}(X_{j,a}-X_{j,b})^2
  \le D_N^d\prod_j \bar X_j^{N(N-1)} .
\]
Hence among \(N\) root-of-unity orbits in one ideal,
\[
        \max_a \frac{E_{I,w}(x_a)}{m^{2/d}}
               \ \ge\ L^{1/d}\eta_N .
\tag{5}
\]
This transfers a positive-real Vandermonde bound across arbitrarily scaled embeddings: the common scale cancels in every algebraic norm before the arithmetic mean is used. No bound on individual \(w_j\)'s is used.

### The real Vandermonde maximum

For completeness its explicit classical Schur–Laguerre expression, with \(r=N-1\), is
\[
           D_N= r^{-N(N-1)}(N!)^2
                     \prod_{j=1}^r j^j(j+1)^{j-1}.
\tag{6}
\]
Indeed at a nonzero maximum the numbers are distinct. If the smallest were positive, subtracting it from all the numbers and rescaling to sum \(N\) would enlarge the product. Thus one is zero and the remaining \(r\) positive entries are interior critical points among distinct positive entries. For each such entry \(x_i\), differentiation of the logarithm of the unsquared product gives \(1/x_i+\sum_{j\ne i}1/(x_i-x_j)=\lambda\). Multiplying by \(x_i\) and summing gives \(\lambda=r/2\). After setting \(y_i=r x_i\) the monic polynomial \(P_r\) on the positive entries satisfies
\[
             yP_r''+(2-y)P_r'+rP_r=0.
\]
In fact the left side has degree at most \(r-1\) and vanishes at each root by the critical equations. This determines the monic polynomial uniquely by coefficients; it is the monic Laguerre polynomial of parameter one. For a direct discriminant check, these monic polynomials satisfy
\[
 P_j=(y-2j)P_{j-1}-(j-1)jP_{j-2},
 \qquad yP'_j=jP_j+j(j+1)P_{j-1};
\]
both identities follow by coefficient comparison in the differential equation. The first recurrence gives \(|\operatorname{Res}(P_j,P_{j-1})|=\prod_{i=1}^{j-1}[i(i+1)]^i\) by evaluating at the previous roots. The constant term has absolute value \((j+1)!\), either by the same recurrence or the coefficients. Taking the product of the second identity at the roots of \(P_r\) gives discriminant \(\prod_{j=1}^r j^j(j+1)^{j-1}\). Including the distances from zero and rescaling proves (6). In particular \(\eta_N\to\sqrt e\) by \(\sum_{j\le r}j\log j=(r^2/2)\log r-r^2/4+o(r^2)\). The proof below uses specific finite rational inequalities from (6), not this limit.

This real optimization is from the classical Schur trace method; see [Smyth's account of the trace problem](https://numdam.org/item/AIF_1984__34_3_1_0/) and its references to Schur and Siegel. Our argument uses it on a list of several elements in one ideal rather than on the conjugates of a single totally positive algebraic integer.

## 2. Dyadic arithmetic and a global shell budget

For these fields, the group of roots of unity has size \(2d\): no odd prime can divide the order of a root of unity in \(K\), since \(K\) is unramified at odd primes, and any larger power-of-two order would have degree greater than \(d\). They act freely on nonzero elements and do not change the weighted energies. The unique prime above \(2\) is \(P=(\pi_2)\), \(\pi_2=1-\zeta_{2d}\), of norm 2 and with \((2)=P^d\); this follows from the polynomial \(X^d+1\) and its reduction modulo 2. At an odd prime ideal the image of \(\zeta_{2d}\) has order exactly \(2d\), since its \(d\)-th power is \(-1\ne1\). Thus every odd prime ideal has norm at least \(2d+1\).

For \(d\ge4\) the stronger \(L=16\) is allowed in (3) for units of the form \(u_a=(x_a/x_1)\overline{(x_a/x_1)}\). Indeed every dyadic unit \(\epsilon\) has residue
\(\epsilon\equiv1+a\pi_2+b\pi_2^2+c\pi_2^3\bmod P^4\) with \(a,b,c\in\{0,1\}\). In this quotient \(2=0\), and
\(\overline{\pi_2}\equiv \pi_2+\pi_2^2+\pi_2^3\bmod P^4\). Multiplying the two truncated expansions gives \(\epsilon\bar\epsilon\equiv1\bmod P^4\): the coefficients at degrees \(1,2,3\) reduce respectively to \(0,\ a+a^2,\ a+a^2\). Thus every nonzero difference \(u_a-u_b\) has absolute norm at least \(N(P^4)=16\). We use this improvement only for \(d=8\).

For \(s\ge4\) the Euler product and the odd prime-ideal norm bound give
\[
 \zeta_K(s)\le (1-2^{-s})^{-1}
    \exp\!\left(2d(2d+1)^{1-s}\left(1+\frac{1}{s-1}\right)\right).
\tag{7}
\]
Indeed at each odd rational prime \(p\) there are at most \(d\) prime ideals, each of norm at least \(\max(p,2d+1)\). Sum over all positive integers instead of rational primes, using the integral test above \(2d+1\), and use \(-\log(1-x)\le2x\) on the odd factors. In particular
\[
 \zeta_K(6)<1.016 \quad(d\ge8),\qquad
 \zeta_K(4)<1.067 \quad(d\ge64).
\tag{8}
\]
For example the two exponential corrections in (7) are at most \(3/(40d^4)\) and \(1/(3d^2)\), and \(e^z\le (1-z)^{-1}\) for \(0\le z<1\).

We use a cutoff \(E_0\) for the energy \(E\), and divide the terms with \(E\le E_0\) by a *relative* short cutoff \(E/m^{2/d}\le b_0\). In each ideal there is at most one such short orbit by (4). Write \(s=2t/d\), so \(e^{-t(m^{2/d}-1)}\le m^{-s}\). The total of all short orbits having \(m\ne1\), divided by \(2d e^{-t}\), is at most \(\zeta_K(s)-1\). If a short orbit for \(m=1\) is present, write \(\mu\) for its energy; it contributes \(e^{-t(\mu-1)}\) to this normalized sum. It is present only when \(I\) is principal.

For the **medium** part, \(E\le E_0\) but \(E/m^{2/d}>b_0\). Order those orbits separately within each ideal. The \(j\)-th has \(E/m^{2/d}\ge L^{1/d}\eta_j\) for \(j\ge2\) by (5), and also the lower bound \(b_0\). If a normalized lower bound is \(1+c\), its relative Boltzmann weight is at most \(e^{-tc}m^{-s}\), because \((1+c)m^{2/d}-1\ge c+(2/d)\log m\). Thus the following per-ideal staircase counts suffice; after summing over all \(J\) their right-hand weights are multiplied by \(\zeta_K(s)\).

| range | \(E_0\) | \(b_0\) | medium upper weight before the zeta factor |
|---|---:|---:|---|
| \(d=8,\ t\ge24\) | \(3/2\) | \(6/5\) | \(3e^{-t/5}+e^{-11t/50}+e^{-7t/20}+e^{-23t/50}\) |
| \(d\ge16,\ t\ge3d\) | \(3/2\) | \(11/10\) | \(7e^{-t/10}+2e^{-13t/100}+6e^{-t/5}+48e^{-8t/25}\) |
| \(d\ge64,\ t\ge2d\) | \(41/25\) | \(11/10\) | \(2047e^{-t/10}\) |

Here is the justification of each list. In the first row \(L^{1/d}=\sqrt2\), so (4) permits \(b_0=6/5<\sqrt6/2\). Formula (6) gives \(\sqrt2\,\eta_4>61/50\), \(\sqrt2\,\eta_5>27/20\), \(\sqrt2\,\eta_6>73/50\), \(\sqrt2\,\eta_7>3/2\), leaving at most six medium terms. In the second row use \(L=1\), \(b_0<\sqrt5/2\), and \(\eta_8>113/100,\ \eta_{10}>6/5,\ \eta_{16}>33/25,\ \eta_{64}>3/2\); then there are at most 63 terms. In the last use \(\eta_{2048}>41/25\). Each finite inequality follows by substituting (6), or by replaying the accompanying exact rational/integer verifier. Inequality (5) applies to a prefix of any length, so no monotonicity claim about the sequence \(\eta_j\) is needed.

For the **high** part, \(E>E_0\). The real \(d\)-dimensional Euclidean lattice of the weighted embedding has minimum distance at least 1, by (2), including differences of points. Packing disjoint open half-unit balls therefore bounds the number of vectors of energy at most \(y\) by \((1+2\sqrt y)^d\). For \(y\ge E_0\ge1\), the derivative of \(\log(1+2\sqrt y)\) is at most \(1/3\). Integrating the counting bound against \(t e^{-ty}\,dy\) from \(E_0\) gives
\[
 \sum_{E>E_0} e^{-tE}
   \le \frac{t}{t-d/3}(1+2\sqrt{E_0})^d e^{-tE_0}.
\tag{9}
\]
For \(E_0=3/2\), \(\log(1+2\sqrt{E_0})<13/10\). At \(t\ge3d\) the ratio of (9) to \(2d e^{-t}\) is at most \(9e^{-d/5}/(16d)\). For \(E_0=41/25\) use \(\log(1+2\sqrt{E_0})<51/40\); at \(t\ge2d\) the same ratio is at most \(3e^{-d/200}/(5d)\).

Combining (8), the medium table at the smallest \(t\) in each range, and (9), we get
\[
  \frac{\Theta(t;I,w)-1}{2d e^{-t}}
       \le {\bf1}_{\{\text{short }m=1\}}e^{-t(\mu-1)}+\epsilon_0,\quad
 \epsilon_0<
 \begin{cases}
  1/16,&d=8,\ t\ge24,\\
  1/12,&d\ge16,\ t\ge3d\text{ or }d\ge64,\ t\ge2d.
 \end{cases}
\tag{10}
\]
For clarity the three separate budgets for nonunit-short, medium, and high can respectively use the rational values
\((.016,.031,.015)\), \((.016,.064,.002)\), and \((.067,.0062,3/320)\). The exact script confirms each inequality with non-floating estimates. In particular (10) is uniform in both the ideal class and the weights.

## 3. From the global budget to strict extremality

Suppose \(\Theta(t;I,w)\ge\Theta(t;O,\mathbf1)\). The reference has at least \(1+2d e^{-t}\) from zero and the roots of unity. Hence the short \(m=1\) orbit in (10) must exist. Take one of its elements \(\alpha\); \(m=1\) means \(I=\alpha O\). Multiplication by \(\alpha\) identifies the sum with one on \(O\) having weights \(b_j=w_j|\sigma_j(\alpha)|^2\) of product one and common mean \(\mu\). By (10),
\[
        t(\mu-1)\le -\log(1-\epsilon_0)
            \le \frac{\epsilon_0}{1-\epsilon_0}
                 <\begin{cases}1/15,&d=8,\\1/11,&d\ge16.\end{cases}
\tag{11}
\]
Writing \(h_j=\log b_j\), we have \(\sum h_j=0\) and \(\sum_j(e^{h_j}-1-h_j)=d(\mu-1)\). In the first case this sum is \(<1/45\) by \(t\ge3d\), and in the other it is \(<1/22\) by \(t\ge2d\). The nonnegative function \(e^z-1-z\) increases away from zero on each side. Since \(e^{-1/4}>7/9\) and \(e^{-1/3}>5/7\), its value at \(-1/4\) exceeds \(1/36\), and at \(-1/3\) exceeds \(1/21\); its positive-side values are larger. Therefore \(\max_j|h_j|<1/4\) in the first case and \(<1/3\) in all the others.

The dyadic power basis is orthonormal for \(d^{-1}\operatorname{Tr}(x\bar y)\), by the odd-root Fourier identity. More explicitly the vectors \((\sigma_j(\zeta_{2d}^\ell)/\sqrt d)_j\) are the columns of a unitary matrix with all entry magnitudes \(1/\sqrt d\). In these integral coordinates the weighted Gram matrix \(Q=e^H\) is real symmetric and \(H\) is unitarily diagonalized with eigenvalues \(h_j\); realness follows from the equality of weights on conjugate pairs. Along \(Q_v=e^{vH}\), \(v\in[0,1]\), every diagonal entry equals \(d^{-1}\operatorname{tr}Q_v\). Put \(a=7/9\) if \(d=8\) and \(a=5/7\) otherwise. The first shell consists of the \(2d\) ordinary norm-one integer vectors, each of weighted energy \(\mu\) at \(v=1\), and their total loss from \(v=0\) to \(v=1\) is at least
\[
 2d e^{-t}(1-e^{-t(\mu-1)})
       \ge \frac a2\,t e^{-t}\|H\|_{\mathrm F}^2.
\tag{12}
\]
In fact \(\mu-1\ge a\|H\|_{\mathrm F}^2/(2d)\) by the exponential Taylor remainder, and \(1-e^{-x}\ge x/2\) in the range (11).

It remains to control the whole higher ordinary shell, not just its value at one weight. Let
\[
               T(v)=\sum_{\|y\|^2\ge2}e^{-t y^{\mathsf T}Q_v y}
     \qquad (y\in\mathbb Z^d).
\]
By signed coordinate permutation symmetry at \(v=0\) and \(\operatorname{tr}H=0\), \(T'(0)=0\). Termwise derivatives are justified by the uniform positive spectral bound \(Q_v\succeq aI\). For \(u=\|y\|^2\ge2\), \(\|\exp(vH)\|_{\rm op}<7/5\) in every range, so differentiation gives
\[
 |T''(v)|\le3t^2\|H\|_{\mathrm F}^2\sum_{\|y\|^2\ge2}\|y\|^4 e^{-at\|y\|^2}.
\]
The factor three bounds \((7/5)^2+(7/5)/(tu)\). The scalar inequality \(u^2\le4 e^{u-2}\) for \(u\ge2\) gives an upper bound on the remaining sum of
\[
 4e^{-2}\left[\vartheta(at-1)^d-1-2d e^{-(at-1)}\right].
\]
Here \(\vartheta(s)=\sum_{j\in\mathbb Z}e^{-sj^2}\). Put \(x=e^{-(at-1)}\). In our ranges \(3dx\le1\), and the unary bound \(\vartheta(at-1)\le1+2x+4x^4\) yields
\(\vartheta(at-1)^d-1-2dx\le17d^2x^2\), by the elementary inequality \(e^z-1-z\le ez^2/2\) for \(z\in[0,1]\). Thus
\[
                   |T(1)-T(0)|
                   \le102\,d^2t^2e^{-2at}\|H\|_{\mathrm F}^2 .
\tag{13}
\]
In all three ranges \(102d^2t\,e^{-(2a-1)t}<a/2\). For fixed \(d\) the left side decreases in \(t\) from the asserted lower endpoint; for \(d\ge16\) (or \(d\ge64\) in the \(2d\) range) the resulting bound is a constant times \(d^3 e^{-cd}\) decreasing in \(d\). The same endpoint monotonicity applies to \(3d e^{-(at-1)}\). It is therefore enough to check \((d,t,a)=(8,24,7/9),(16,48,5/7),(64,128,5/7)\), done by the exact estimates in the verifier. Comparison of (12) and (13) is strict if \(H\ne0\). A competing theta must therefore have every \(h_j=0\), exactly the trivial degree-zero Arakelov class. Conversely that class is isometric to the reference by multiplication, so equality holds. This proves (1).

## Relation to the bounded-principal result and reproducibility

The [earlier bounded-eccentricity dyadic theorem](https://github.com/mxym/math/blob/e01a8ab09c5a4581e8d5dcfcd4cb6859e05acd70/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-bounded.md) applies on the bounded band in the principal component already for \(t\) of order \(\log d\) and sufficiently large \(d\). The present theorem does not improve that width range on its restricted domain. It instead proves the standard \(t=\pi d\) comparison on **all** ideal classes and **all** weights, eliminates the one remaining higher-degree dyadic gap through the local norm saving at degree eight, and supplies explicit sufficient scales. The prior local Hessian idea is used only after a new global localization, and the local bound is supplied here with explicit constants. Known results on the general size function include [Tran's quadratic-extension theorem](https://www.numdam.org/item/JTNB_2017__29_1_243_0.pdf) and [Tran–Tian–Feaver's cyclic sextic theorem](https://arxiv.org/abs/2302.05987); neither covers higher dyadic degrees by its field hypothesis.

The verifier `verify-dyadic-arakelov-global.js` checks the eight small Vandermonde inequalities by exact rational products, the 2,048-entry inequality by rigorous binary log intervals, the three shell budgets and Hessian bounds by rational Taylor estimates, and the eight dyadic unit residues. The proof has no computational search over weights or ideal classes. This is a number-theoretic theta comparison only; no cryptographic procedure or concrete scheme conclusion is drawn.
