# Frobenius marks of prime products in growing residue moduli

Fix a finite Galois extension \(K/\mathbb Q\) with group \(G\). Let \(p\) and \(q\) be independent uniform primes in \([X,2X]\) and \([3X,4X]\), respectively. We consider \(X\) large enough that all these primes are unramified in \(K\). For \(m\ge1\) let \(U_m=(\mathbb Z/m)^\times\) and set
\[
E_m=K\cap\mathbb Q(\zeta_m),\qquad J_m=\operatorname{Gal}(E_m/\mathbb Q),
\qquad G_m=G\times_{J_m}U_m
          \cong\operatorname{Gal}(K(\zeta_m)/\mathbb Q).
\]
The maps to \(J_m\) are restrictions. The model law is obtained by drawing \((g,a),(h,b)\) uniformly and independently in \(G_m\), and reporting \((ab,[g],[h])\), with brackets denoting conjugacy classes in \(G\). Compare this with the prime law \((pq\bmod m,[\operatorname{Frob}_p],[\operatorname{Frob}_q])\). In the comparison both laws are defined on \(\mathbb Z/m\) times two copies of the conjugacy classes; the model puts no mass on nonunits. Write \(d_m(X)\) for their total variation distance.

**Theorem.**

* On GRH for the finite-order Hecke \(L\)-functions of the fields \(K^{\langle\sigma\rangle}\), \(\sigma\in G\), for a fixed constant \(B\) one has
  \[
  d_m(X)\ll_K (\log(2Xm))^B
  \left(X^{-1/2}+\frac{\sqrt{\varphi(m)}}X\right)
  \qquad (1\le m\le 2X^2).
  \]
  In particular \(d_m(X)\to0\) uniformly in \(m\le X^{2-\varepsilon}\) for every fixed \(\varepsilon>0\).
* Unconditionally, for every fixed \(A>0\) and integer \(1\le Q\le X^2\),
  \[
  \frac1Q\sum_{Q\le m<2Q}d_m(X)^2
  \ll_{K,A}(\log X)^{-A}+\frac{Q(\log X)^2}{X^2}.
  \]
  Thus for every fixed \(\varepsilon>0\) the law holds, in total variation, outside a vanishing proportion in dyadic modulus intervals \(Q\le X^{2-\varepsilon}\). This does not give an unconditional uniform result for every modulus.

## 1. A twisted one-prime estimate

For either prime box \(I\), let \(P_I\) be its prime count. For a conjugacy class \(C\subset G\), define a subprobability measure \(\mu_{I,C,m}\) on \(U_m\): each prime in \(I\) of class \(C\) not dividing \(m\) contributes mass \(1/P_I\) at its residue. Define the model measure \(\mu_{C,m}\) by restricting the uniform law of \((g,a)\in G_m\) to \(g\in C\), then retaining \(a\). Use the Fourier convention \(\widehat\mu(\chi)=\sum_{a\in U_m}\mu(a)\chi(a)\).

For each \(\chi\bmod m\) the normalized twisted prime sum \(\widehat\mu_{I,C,m}(\chi)\) has main term \(\widehat\mu_{C,m}(\chi)\). Under the stated GRH its error is \(O_K(X^{-1/2}(\log(2Xm))^{B_0})\) for a fixed \(B_0\). Unconditionally it is \(O_{K,L,D}((\log X)^{-L})\) whenever \(m\le(\log X)^D\), for each fixed \(L,D>0\).

Here is the reduction including the case of a nontrivial intersection \(E_m\). Choose \(\sigma\in C\) and put \(H=\langle\sigma\rangle\). The induction formula gives
\[
{\bf1}_C=\frac{|H|}{|C_G(\sigma)|}\operatorname{Ind}_{H}^{G}{\bf1}_{\{\sigma\}}^{H}.
\]
The latter indicator on \(H\) is a finite linear combination of its one-dimensional characters. In \(G_m\), lift the subgroup \(H\) to its inverse image \(\widetilde H=H\times_{J_m}U_m\), where the notation means the restriction of the fiber product to \(H\). Inflation commutes with induction here, and the twist by \(\chi\) moves inside by the tensor identity for induction. The resulting inducing characters on \(\widetilde H\) are finite order and one dimensional, and the fixed field of \(\widetilde H\) is the **fixed** field \(K^H\), not an \(m\)-dependent field. Their Hecke conductors have norms \(\ll_K m^{[K^H:\mathbb Q]}\), by norm pullback for the Dirichlet twist and the fixed conductor for the character of \(H\). This is the standard inducing reduction used in [Murty and Petersen, §§0.5–0.6](https://www.math.fsu.edu/~aluffi/archive/paper443.pdf); working in the fiber product retains the actual intersection.

The prime-ideal estimates now apply in fixed fields. On GRH the explicit formula for the Hecke \(L\)-function (Iwaniec–Kowalski, Theorem 5.15) bounds its logarithmically weighted prime-ideal sum by its principal main term plus \(O_K(x^{1/2}\log^{B_1}(2xm))\), with a fixed log exponent. For the logarithmic modulus range use the fixed-field prime ideal theorem with its exceptional term ([Kai, Theorem 2.3.2](https://arxiv.org/abs/2209.11816)) and the Siegel bound. The inducing characters here have the exceptional-zero bound of [Murty and Petersen, Proposition 2.8](https://www.math.fsu.edu/~aluffi/archive/paper443.pdf). Its argument depends on the fixed tower, not on cyclotomic disjointness: for a real quadratic inducing character, the quadratic extension of the fixed base lies in \(K(\zeta_m)\). Compositing it with \(K\) transfers the zero by the zeta divisibility for a Galois extension. The discriminant of this compositum is bounded by a fixed power of the conductor norm (up to a fixed constant), and the tower version of Stark's lemma in that proof reduces a sufficiently close zero to a quadratic Dirichlet zero. Thus the exceptional term is at most \(O_{K,L,D}(X(\log X)^{-L})\) for every fixed \(L,D\): the alternatives are a gap of order at least an inverse log conductor, or, for any fixed \(\eta>0\), a gap \(\gg_{K,\eta}(\mathrm{N}\mathfrak f)^{-\eta}\) with ineffective constant. Take \(\eta\) small enough for the fixed log-power conductor range. This is the fixed-field Siegel–Walfisz step. Neither Artin holomorphy nor GRH for general nonmonomial Artin \(L\)-functions is used.

Under induction, the rational prime trace is the degree-one part of the prime-ideal sum (the fixed cosets of Frobenius). Higher-degree ideals and prime powers contribute \(O_K(x^{1/2}\log^{O(1)}x)\); omitting primes dividing the fixed discriminant or \(m\) costs at most \(O_K((1+\log m)\log x)\) even if their powers are included. The coefficient of the principal main term is the trivial-character inner product of the induced class function in \(G_m\), i.e. the mean of \({\bf1}_C(g)\chi(a)\) there. Partial summation on the two fixed-ratio boxes and the prime number theorem give the claimed normalized estimates. One may use the same prime estimate with \(C=G,\chi=1\) to normalize the prime counts with the same error.

## 2. Every modulus under GRH

For a class pair \(C,D\), the residue distribution on units is \(\mu_{I_1,C,m}*\mu_{I_2,D,m}\) using multiplicative convolution, and the model is \(\mu_{C,m}*\mu_{D,m}\). A model coefficient vanishes unless \(\chi\) is trivial on the kernel of \(U_m\to J_m\), by averaging over that kernel. There are at most \(|G^{\rm ab}|\) such characters. With
\(\delta=X^{-1/2}(\log(2Xm))^{B_0}\), the coefficient difference of the two convolutions is \(O_K(\delta)\) on that fixed-size set. Off the set it is \(O_K(\delta^2)\) since both model coefficients are zero. Parseval and Cauchy–Schwarz bound the residue \(\ell^1\) error by the square root of the sum of squared coefficient errors, namely \(O_K(\delta+\sqrt{\varphi(m)}\,\delta^2)\). The number of class pairs is fixed. Primes in either box dividing \(m\le2X^2\) number \(O(1)\), so their omitted mass is \(O(\log X/X)\). This proves the first claim.

## 3. Almost all moduli unconditionally

Fix the two class labels. Define \(a_n\) to be \(1/(P_{I_1}P_{I_2})\) if \(n=pq\) with \(p,q\) in the indicated boxes and classes, and zero elsewhere. The disjoint boxes imply uniqueness of the ordered representation, so
\[
\sum_n |a_n|^2\le(P_{I_1}P_{I_2})^{-1}\ll \frac{(\log X)^2}{X^2},
\qquad a_n=0\quad(n>8X^2).
\]
The true Fourier coefficient for \(\chi\bmod m\) is \(\sum_n a_n\chi(n)\), with characters extended by zero off the units. If \(\chi\) is induced from the primitive character \(\chi^*\bmod d\), its coefficient differs from \(\sum_n a_n\chi^*(n)\) by \(O(\log X/X)\) from those box primes dividing \(m\). Summing the squared cost of this replacement over characters gives \(O(m(\log X)^2/X^2)\). Model coefficients agree at \(\chi\) and \(\chi^*\), because restriction \(G_m\to G_d\) pushes uniform measure to uniform measure whenever \(d\mid m\).

Choose \(R=(\log X)^L\), with \(L\) a fixed large number. Model Fourier coefficients vanish for conductors \(d>R\) for large \(X\): a contributing character factors through \(J_m\), and the conductor of any such character divides the fixed conductor of \(K^{[G,G]}\) by Kronecker–Weber. For \(d\le R\), the estimate from §1, with inverse log power taken sufficiently large relative to \(L\), bounds the sum of squared coefficient errors at each modulus by \(O_{K,A}((\log X)^{-A})\), since \(O(R^2)\) primitive characters are possible.

For \(d>R\), group the conductors dyadically, \(T\le d<2T\). Each \(d\) divides \(O(Q/T)\) moduli in the range \(Q\le m<2Q\) when \(d<2Q\), so the multiplicative large sieve bounds the average over \(m\) contributed by this block by
\[
\ll \frac1T
       \sum_{T\le d<2T}\sum_{\chi^*\bmod d}
          \left|\sum_n a_n\chi^*(n)\right|^2
\ll \left(\frac{X^2}{T}+T\right)\frac{(\log X)^2}{X^2}.
\]
The sums over \(T\gtrsim R\), \(T\le2Q\), are geometric and give \(O((\log X)^2/R+Q(\log X)^2/X^2)\). Parseval, Cauchy–Schwarz, summation over the fixed finite class-pair labels, and the omitted nonunit mass give the second claim.

## 4. The overlap in the limiting law

Write \(\pi:G\to J_m\), \(\rho:U_m\to J_m\). In the model the observed product residue \(r\) is uniform on \(U_m\). Given \(r\), the ordered group elements \((g,h)\) are uniform on \(\{(g,h):\pi(g)\pi(h)=\rho(r)\}\): for each such pair there are exactly \(|\ker\rho|\) compatible ordered residues with product \(r\). Thus the overlap accounts for all dependence of the marks on the residue in the model. In particular, for a perfect \(G\) the model has independent residue and marks, whereas for general \(G\) any dependence factors through a quotient of \(G^{\rm ab}\).

The unmarked average variance and its conductor grouping are already present in [Friedlander, Kurlberg and Shparlinski, Theorem 1](https://arxiv.org/abs/0708.1562). The statements here retain the two Galois marks, the cyclotomic overlap, and the uniform per-modulus comparison under the stated Hecke GRH. The norms are total variation, not pointwise relative errors in every residue class.
