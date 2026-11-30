# A marked Kubilius law for shifts of balanced prime products

This note concerns the joint distribution of congruence marks on a random product of two primes. Each local mark records **which** shifts are divisible by a small prime, not just whether at least one shift is divisible. The number of shifts and the range of local primes both grow. Only divisibility by the prime itself, not its higher powers, is observed.

## 1. Statement

Fix disjoint nondegenerate intervals \(I_i=(A_i,B_i]\subset(0,\infty)\), \(i=1,2\). For \(H\to\infty\), sample \(p_i\) independently and uniformly among the primes in \(HI_i\), and set \(N=p_1p_2\), \(L=\log H\). Fix \(0<a<1\) and \(0\le \gamma<(1-a)/2\). Write
\[
 \delta=(1-a)/2,\qquad D=\exp(L^{1-\delta}).
\]
The conclusion is uniform for \(2\le y\le \exp(L^a)\), integers \(1\le k\le L^\gamma\), and distinct integer shifts \(h_1,\ldots,h_k\). The shifts enter only through their residues; no bound on their size is needed.

For each prime \(\ell\le y\), put
\[
 R_\ell=\{-h_j\bmod \ell:1\le j\le k,\ \ell\nmid h_j\}
       \subset U_\ell=(\mathbb Z/\ell\mathbb Z)^\times .
\]
Write \(M_\ell(a)=a\) if \(a\in R_\ell\) and \(M_\ell(a)=*\) otherwise. This mark is equivalent to recording the set of indices \(j\) with \(\ell\mid N+h_j\): a nonempty set identifies its residue, and collisions of several shift labels at one prime are retained. Write \(\mathcal V\) for the law of \((M_\ell(N\bmod\ell))_{\ell\le y}\).

Let \(U=\prod_{\ell\le y}U_\ell\) with product uniform measure \(m\). Take a sufficiently small absolute constant \(c_{\rm LP}>0\). By Landau–Page there is at most one primitive real nonprincipal character \(\chi\bmod f\) of conductor \(f\le D\) with a zero \(\beta>1-c_{\rm LP}/\log(3D)\). If there is no such character, or if \(f\nmid\prod_{\ell\le y}\ell\), put \(\theta=0\) and use the density \(1\) on \(U\). Otherwise use the density \(1+\theta\chi\) on \(U\), with \(\chi\) evaluated on its CRT coordinates and
\[
 \eta_i=\frac{\displaystyle\int_{HA_i}^{HB_i}t^{\beta-1}\,\frac{dt}{\log t}}
              {\displaystyle\int_{HA_i}^{HB_i}\frac{dt}{\log t}},
 \qquad \theta=\eta_1\eta_2.
 \tag{1}
\]
The density is nonnegative, integrates to \(1\), and is at most \(2\). Denote the law of the coordinatewise marks of this model by \(\mathcal M_\theta\). In particular \(\mathcal M_0\) is the independent local model: each \(r\in R_\ell\) has probability \(1/(\ell-1)\), and \(*\) has the remaining probability.

**Theorem.** There is a constant \(c>0\) such that
\[
 d_{\rm TV}(\mathcal V,\mathcal M_\theta)
   \ll_{a,\gamma,I_1,I_2} \exp(-cL^\delta).
 \tag{2}
\]
Here \(d_{\rm TV}(\mu,\nu)=\sup_E|\mu(E)-\nu(E)|\); \(c\) and the threshold for (2) can be chosen in terms of the fixed parameters only. When \(f\mid\prod_{\ell\le y}\ell\) and the character is present, let \(\chi_\ell\) be its nontrivial local component at \(\ell\mid f\). Then
\[
 d_{\rm TV}(\mathcal M_\theta,\mathcal M_0)
    =\frac{\theta}{2}\prod_{\ell\mid f}
      \frac{|R_\ell|+\left|\sum_{r\in R_\ell}\chi_\ell(r)\right|}{\ell-1}.
 \tag{3}
\]
The right side is defined as \(0\) when \(\theta=0\). In particular (3) also gives the distance of \(\mathcal V\) from \(\mathcal M_0\), up to the error in (2). In the smaller range \(k\le C\log\log H\), for every fixed \(C>0\), the distance is \(o(1)\) unconditionally, uniformly within the stated parameter ranges.

**Poisson corollary.** Use \(h_j=j\), \(1\le j\le k\), and take \(2k\le z<y\). Put
\[
 W_j=\#\{\ell\text{ prime}:z<\ell\le y,\ \ell\mid N+j\},
 \qquad \lambda=\sum_{z<\ell\le y}\frac1{\ell-1}.
\]
Then, without any assumption on exceptional zeros,
\[
 d_{\rm TV}\bigl(\mathcal L(W_1,\ldots,W_k),\operatorname{Pois}(\lambda)^{\otimes k}\bigr)
 \ll_{a,\gamma,I_1,I_2}
 e^{-cL^\delta}+\frac{k}{z}+\frac{k^2}{z\log z}.
 \tag{4}
\]
The estimate is simultaneous over all events in the \(k\)-dimensional count space. It yields convergence whenever the last two terms tend to zero. The corollary holds with \(\lambda=0\) if there are no primes in the indicated interval.

## 2. A joint congruence estimate

All primes sampled in the boxes exceed \(D\) and \(y\) for sufficiently large \(H\). Hence they are units modulo every \(2\le d\le D\). [Thorner–Zaman, Corollary 1.4](https://arxiv.org/html/2108.10878v2) applies to all such \(d\) and to interval endpoints \(t\asymp H\), since \(t\ge d^{12}\). Here the two errors in that corollary are
\[
 \exp(-c_1\log t/\log d)
  +\exp(-c_1(\log t)^{3/5}/(\log\log t)^{1/5})
  \ll \exp(-c_2L^\delta);
\]
the relative error is converted to an absolute error with the normalization \(t/\varphi(d)\), because their main factor is bounded above. If an exceptional zero in that corollary is not the selected Landau–Page zero, then \(1-\beta_d\ge c_{\rm LP}/\log(3D)\). Its contribution \(t^{\beta_d}/\beta_d\) is also \(O(t e^{-c_3 L^\delta})\), with \(\beta_d\) bounded away from zero by the definition of their local exception. Conversely, if the selected conductor divides \(d\), our threshold with \(c_{\rm LP}<1/13\) ensures it is the exceptional zero in the Thorner–Zaman formula for \(d\). The zero criterion used for the global choice is the classical Landau–Page criterion; see for instance [Ford, Green, Konyagin, Maynard and Tao, Lemma 7.1](https://arxiv.org/abs/1412.5029).

Apply partial summation to the resulting weighted count at both endpoints and throughout each fixed interval \(HI_i\), using \(1/\log t\). The two main densities in the cumulative formula are \(dt\) and \(t^{\beta-1}dt\), so this gives their unweighted integrals in (1), together with an error \(O(H e^{-c_4 L^\delta}/(\varphi(d)\log H))\). Normalize by the prime count of the whole interval; summing over unit classes makes the nonprincipal term vanish and preserves the relative error to the uniform baseline. Thus for \(\varepsilon=\exp(-c_5 L^\delta)\) and every unit \(r\bmod d\),
\[
 \Pr(p_i\equiv r\bmod d)
 =\frac{1}{\varphi(d)}\left(1-\mathbf1_{f\mid d}\eta_i\chi(r)\right)
    +O\bigl(\varepsilon/\varphi(d)\bigr).
 \tag{5}
\]
The character term is omitted if no global exception exists. In (5) the global exception may be used when \(f\mid d\) independently of \(y\); cylinders below use only \(d\mid\prod_{\ell\le y}\ell\), so an invisible global exception never enters them. The uniform error at \(d=1\) can be replaced by zero.

For positive box endpoints and sufficiently large \(H\), \(0<\eta_i\le1\) whenever defined, and the main terms in (5) are probability vectors. In the multiplicative unit group, convolution of these vectors has density \(1+\mathbf1_{f\mid d}\theta\chi\) relative to uniform: the linear terms average to zero, and \(\chi(u)\chi(r/u)=\chi(r)\). The convolution error in sup norm is \(O(\varepsilon/\varphi(d))\), since each of the two differences can be convolved against a nonnegative probability vector of norm one in \(\ell^1\). This proves the joint congruence estimate for \(N\).

A marked cylinder specifies non-\(*\) states \(r_\ell\in R_\ell\) at a set \(S\) of primes. If \(|S|\le R=\lfloor L^\delta/2\rfloor\), its modulus \(d=\prod_{\ell\in S}\ell\) satisfies \(\log d\le R L^a\le L^{1-\delta}/2\), hence \(d\le D\). The marginal of \(\mathcal M_\theta\) on \(S\) retains the character only if \(f\mid d\): if a nontrivial local component is missing, its uniform mean is zero. It follows that for every such cylinder \(C_{S,r}\)
\[
 |\mathcal V(C_{S,r})-\mathcal M_\theta(C_{S,r})|
    \ll \varepsilon\prod_{\ell\in S}\frac1{\ell-1}.
 \tag{6}
\]

## 3. From marked cylinders to total variation

The following calculation uses finite-set Möbius inversion. Put \(w_\ell=|R_\ell|/(\ell-1)\), \(\mu=\sum_{\ell\le y}w_\ell\). Under the baseline \(\mathcal M_0\), the total number \(Z\) of non-\(*\) coordinates is a sum of independent indicators of means \(w_\ell\). The sum of baseline probabilities of all order-\(j\) marked cylinders is the \(j\)-th elementary symmetric polynomial in the \(w_\ell\), at most \(\mu^j/j!\). The density of the tilted model is bounded by \(2\); applying (6) to all cylinders of order \(R\) shows
\[
 \mathbb E_{\mathcal V}{Z\choose R}
  + \mathbb E_{\mathcal M_\theta}{Z\choose R}
 \ll \mu^R/R!.
 \tag{7}
\]
If there are fewer than \(R\) available coordinates, the left side is zero.

For an arbitrary function \(F\) on configurations with \(0\le F\le1\), and a configuration \(u\) specified at a set \(S\) of non-\(*\) positions (and set to \(*\) elsewhere), write
\[
 b(u)=\sum_{T\subseteq S}(-1)^{|S|-|T|}F(u|_T),
 \qquad |b(u)|\le2^{|S|}.
\]
For a full configuration \(v\), Möbius inversion gives \(F(v)=\sum_{S\subseteq\operatorname{supp}v}b(v|_S)\). Truncate this expansion at \(|S|<R\), giving \(F_{<R}(v)\), which agrees with \(F(v)\) if \(Z<R\). If \(Z\ge R\), the error is at most
\[
 1+\sum_{j<R}2^j{Z\choose j}
 \le (1+3^R){Z\choose R},
\]
using \({Z\choose j}\le {Z\choose R}{R\choose j}\) for \(j\le R\le Z\). Take expectations under both measures, then use (7) and the cylinder errors for the truncated expression. The result is, uniformly for all \(F\),
\[
 |\mathbb E_{\mathcal V}F-\mathbb E_{\mathcal M_\theta}F|
 \ll (1+3^R)\mu^R/R!+\varepsilon\sum_{j<R}2^j\mu^j/j!
 \le (1+3^R)\,O(\mu^R/R!)+O(\varepsilon e^{2\mu}).
\]
Now \(\mu\ll k(1+\log\log y)\ll L^\gamma(1+\log L)=o(R)\), uniformly by the fixed gap \(\gamma<\delta\). Both errors are \(O(e^{-cL^\delta})\), by \(R!\ge(R/e)^R\). Taking \(F\) to be event indicators proves (2).

## 4. The independent baseline and the Poisson consequence

Pushing the tilted density onto the marks gives a density \(1+\theta\mathbb E_m(\chi\mid(M_\ell)_\ell)\) relative to \(\mathcal M_0\). Under \(m\) the coordinates are independent, hence the conditional character mean is the product of the local conditional means at \(\ell\mid f\). For a singleton observed state \(r\), the absolute conditional mean is \(1\). In the unmarked state, summing the character over \(U_\ell\setminus R_\ell\) is the negative of its sum over \(R_\ell\). The expected absolute conditional mean is thus the local factor in (3), including when the unmarked state has zero probability. The definition of total variation as half the \(L^1\) density difference proves (3).

For the assertion \(k\le C\log L\), fix \(B>0\). If \(f\) has a prime divisor \(\ell>B\log L\), its local factor in (3) is at most \(2k/(\ell-1)\), giving \(O(C/B)\). Otherwise, since \(f\) is squarefree whenever it enters the model, \(\log f\le \sum_{\ell\le B\log L}\log\ell=O(B\log L)\). Then \(f\le L^{C_B}\), with \(C_B\) fixed. By Siegel's lower bound on \(1-\beta\) at a suitably small fixed exponent, no such conductor has \(1-\beta<c_{\rm LP}/\log(3D)\) for all sufficiently large \(H\) (the threshold here may be ineffective). First let \(H\to\infty\) with \(B\) fixed and then let \(B\to\infty\). This proves the assertion.

For (4), restrict the observations to primes in \((z,y]\), a projection which does not increase total variation. If any nontrivial character component is outside this range, the projected model has no correction. Otherwise at any of its nontrivial components the local factor in (3) is at most \(2k/(\ell-1)\ll k/z\). Thus on this interval the independent baseline differs from the projected true law by \(O(e^{-cL^\delta}+k/z)\).

At a prime \(\ell>z\ge2k\), the residues of \(1,\ldots,k\) are distinct and nonzero. The local baseline contributes exactly one hit, with a uniform label, with probability \(k/(\ell-1)\), or no hit otherwise. Compare it to a vector of independent \(\operatorname{Pois}(1/(\ell-1))\) variables at this prime. Given total count one, the two label laws agree. Their distance is \(O((k/(\ell-1))^2)\), by comparing the probabilities of total counts zero, one and at least two in a Bernoulli and a Poisson law of that mean. Tensor over primes and sum the vectors; the total variation costs add, and \(\sum_{\ell>z}1/(\ell-1)^2\ll1/(z\log z)\) by the prime-counting upper bound and dyadic summation. The resulting independent Poisson sums have mean \(\lambda\) at each label, proving (4).

## 5. Prior work and scope

- [Ford, *Poisson approximation of prime divisors of shifted primes*](https://arxiv.org/abs/2408.03803) treats one fixed shift of one random prime, with the whole truncated exponent vector and a wider prime cutoff in that different setting. His theorem also gives independent Poisson counts on disjoint prime sets at the same shift.
- [Gorodetsky, *A Kubilius model for sieve-theoretic sequences*](https://arxiv.org/html/2608.14190v1), particularly Section 1.2 and the main theorem and its Bernoulli variant, gives unmarked local factor-vector estimates from divisibility data. Section 1.2 describes the earlier Uždavinis and Barban–Elliott polynomial cases. Applying the unmarked result to one polynomial which is a product of several shifts merges its root labels. The estimate above retains the labels, handles a growing number of shifts, and gives explicitly the effect of a possible exceptional character.
- [Tenenbaum, *Note sur les lois locales conjointes de la fonction nombre de facteurs premiers*](https://www.sciencedirect.com/science/article/pii/S0022314X18300350) studies joint prime-factor counts of fixed distinct polynomials on integer arguments and upper bounds, a different sampling law and conclusion.
- The [squarefree-shift note](./BalancedSemiprimeSquarefreeShifts.md) uses an exceptional-character convolution too, but treats one simultaneous squarefreeness event, not the law of all marked prime coordinates. The truncated-expectation step here is needed even when the CRT product of the observable primes is vastly larger than \(H\).

The directly compared results do not give (2)–(4) for these boxed prime products and growing marked shifts. The parameter condition is \(a+2\gamma<1\); no claim is made at the boundary or for the entire prime-divisor vector at untruncated scales.
