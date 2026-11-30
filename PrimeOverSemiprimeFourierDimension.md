# Fourier decay for approximation by prime-over-semiprime fractions

Fix \(0<a<b<c<d\) and an exponent \(v>2\). For each large real \(Y\), let
\[
 \mathcal D_Y=\{pq:p,q\text{ prime},\ a\sqrt Y<p\le b\sqrt Y,\quad
                         c\sqrt Y<q\le d\sqrt Y\}.
\]
Let \(\mathcal D=\bigcup_{Y\ge 2}\mathcal D_Y\). Write \(E_v\) for the set of \(x\in(0,1)\) for which
\[
 0<\ell<n,\quad \ell\text{ prime},\quad \ell\nmid n,\quad n\in\mathcal D,\qquad
 \left|x-\frac{\ell}{n}\right|<n^{-v}
\]
holds for infinitely many distinct denominators \(n\). The coprimality condition makes each fraction reduced. The two disjoint prime boxes make all products in each \(\mathcal D_Y\) distinct, and their cardinality is \(\asymp Y/(\log Y)^2\) by the prime number theorem.

**Theorem.** In every nonempty open subinterval \(U\) of \((0,1)\),
\[
 \dim_H(E_v\cap U)=\frac2v,\qquad \dim_F(E_v\cap U)\ge \frac{2}{5v}.
\]
For the Fourier assertion, more precisely, for each \(0<s<1/(5v)\) there is a probability measure supported on a compact subset of \(E_v\cap U\) with \(|\widehat\mu(\xi)|\ll (1+|\xi|)^{-s}\) for every real \(\xi\). This is a lower bound, not a Salem assertion and not a claim about the logarithmic Lebesgue-measure threshold.

## 1. Uniform Fourier estimates for the centers

Put \(e(t)=\exp(2\pi it)\), \(L=\log Y\), and define
\[
 B_Y(k)=\sum_{n\in\mathcal D_Y}\sum_{\substack{\ell<n,\ \ell\text{ prime}\\\ell\nmid n}}
                       (\log\ell)e(-k\ell/n),\qquad
 A_Y(k)=B_Y(k)/B_Y(0)\quad(k\in\mathbb Z).
\]
The removal of primes dividing a given \(n\) costs at most \(\log n\) since their product divides \(n\). The prime number theorem gives \(B_Y(0)\asymp |\mathcal D_Y|Y\asymp Y^2/L^2\). Also \(|A_Y(k)|\le 1\).

For each fixed \(V>1\) and \(0<\epsilon<1/5\), uniformly for integers \(1\le |k|\le Y^V\), we claim
\[
 |A_Y(k)|\ll_{V,\epsilon}\min(|k|,Y)^{-1/5+\epsilon}.                    \tag{1}
\]
Constants also depend on the fixed boxes. It suffices to take \(k>0\), by conjugation.

For \(1\le k\le \exp(L^{1/3})\), the classical PNT error for \(\vartheta(t)=\sum_{\ell\le t}\log\ell\) gives
\[
 \sup_{0\le t\le bdY}|\vartheta(t)-t|\ll Y\exp(-c_1\sqrt L).
\]
For \(t\le\sqrt Y\) the same uniform bound follows from the trivial estimate, and otherwise from the PNT with remainder. Partial summation for a fixed \(n\in\mathcal D_Y\) uses
\(\int_0^n e(-kt/n)\,dt=0\) for nonzero integer \(k\). The variation of the phase is \(O(k)\), so the stated numerator sum is \(O(Y(1+k)\exp(-c_1\sqrt L)+L)\), uniformly in \(n\). After division by \(B_Y(0)\), this gives an exponentially small bound in \(\sqrt L\), stronger than (1) in this range. It also proves \(A_Y(k)\to0\) for each fixed \(k\ne0\).

For \(\exp(L^{1/3})< k\le Y^V\), put \(D=\min(k,Y)^{2/5}\) and choose a constant \(0<c_2<ac/2\). Dirichlet approximation to \(k/n\), with cutoff \(\lfloor c_2Y/D\rfloor\), gives integers \(r,w\) with \((r,w)=1\), \(1\le w\le c_2Y/D<n\), and
\[
 |k/n-r/w|\ll\frac{D}{wY},\qquad |k/n-r/w|\le w^{-2}.
\]
If \(w>D\), apply the weighted prime exponential-sum estimate in Vaughan's *The Hardy–Littlewood method*, Theorem 3.1. Its three terms \(n/\sqrt w,\ n^{4/5},\ \sqrt{nw}\) give
\[
 \left|\sum_{\substack{\ell<n,\ \ell\text{ prime}\\\ell\nmid n}}
              (\log\ell)e(-k\ell/n)\right|
 \ll Y(D^{-1/2}+Y^{-1/5})L^4 .
\]
The exclusion cost \(O(L)\) is absorbed.

If \(w\le D\), multiply the first approximation bound by \(wn\). It implies \(wk-rn=h\) for an integer \(|h|\ll D\). Then \(n\) divides \(wk-h\), which is nonzero since \(k/D\to\infty\) uniformly in this band. For a given pair \((w,h)\), this integer has absolute value \(O(Dk)\), and the elementary divisor bound says, for every \(\delta>0\), that the number of its positive divisors is \(O_\delta((Dk)^\delta)\). Summing over \(O(D^2)\) pairs, and using \(D\le k^{2/5}\) with an adjusted divisor exponent, gives
\[
 \#\{n\in\mathcal D_Y:\text{a Dirichlet approximation has }w\le D\}
   \ll_\delta D^2 k^\delta.
\]
This estimate counts possible integer denominators, without assuming distribution of prime factors in residue classes. A trivial \(O(Y)\) PNT bound suffices for the contribution of each such denominator. Consequently
\[
 |A_Y(k)|\ll_\delta
       (D^{-1/2}+Y^{-1/5})L^4+
          D^2k^\delta L^2/Y .
\]
When \(k\le Y\), the last term is \(\ll k^{-1/5+\delta}L^2\). When \(Y<k\le Y^V\), it is \(\ll Y^{-1/5+V\delta}L^2\). Choose \(\delta<\epsilon/(2V)\); the logarithms are absorbed by the remaining \(\epsilon/2\), since \(k>\exp(L^{1/3})\). This proves (1), with a constant independent of \(Y\) and of every integer frequency in the stated band.

## 2. A measure and decay at all real frequencies

Choose \(0<c_0<(bd)^{-v}/2\), a nonnegative smooth function \(\phi\) on \(\mathbb R\) of integral 1 supported in \([-1,1]\), and the periodization \(\phi_Y\) on \(\mathbb R/\mathbb Z\) of \(t\mapsto \rho_Y^{-1}\phi(t/\rho_Y)\), where \(\rho_Y=c_0Y^{-v}\). Set
\[
 F_Y(x)=\frac{1}{B_Y(0)}
     \sum_{n\in\mathcal D_Y}\sum_{\substack{\ell<n,\ \ell\text{ prime}\\\ell\nmid n}}
                  (\log\ell)\phi_Y(x-\ell/n).
\]
It is smooth, nonnegative, has integral 1, and
\[
 \widehat F_Y(k)=A_Y(k)\widehat\phi(\rho_Y k)\quad(k\in\mathbb Z).
\]
For every \(0<\beta<1/(5v)\) we have, uniformly in \(Y\) and nonzero \(k\),
\[
 |\widehat F_Y(k)|\ll_\beta (1+|k|)^{-\beta},\qquad
 \widehat F_Y(k)\to0\text{ as }Y\to\infty\text{ for each fixed }k\ne0.     \tag{2}
\]
Indeed choose \(V>v\) sufficiently close to \(v\), and then \(\epsilon>0\) small enough that \((1/5-\epsilon)/V>\beta\). For \(k\le Y^V\) in absolute value, (1) implies (2) using \(\min(|k|,Y)\ge |k|^{1/V}\). For \(|k|>Y^V\), use the trivial bound \(|A_Y(k)|\le1\) and the rapid decay of \(\widehat\phi\) at \(\rho_Y|k|\ge c_0|k|^{1-v/V}\). Fixed frequency convergence follows from the low-frequency estimate above. This treats all frequencies, not just a bounded family or one polynomial band.

Fix \(s<\beta<1/(5v)\). For any fixed smooth periodic \(g\), Fourier convolution gives
\[
 \begin{split}
 &\sup_{k\in\mathbb Z}(1+|k|)^s\bigl|\widehat{g F_Y}(k)-\widehat g(k)\bigr|\\
 &\quad\le
 \left(\sum_{j\in\mathbb Z}(1+|j|)^s|\widehat g(j)|\right)
 \sup_{\ell\ne0}(1+|\ell|)^s|\widehat F_Y(\ell)|\ \longrightarrow0 .     \tag{3}
 \end{split}
\]
Here the \(0\) coefficient cancels, the weights are submultiplicative under addition, and (2) makes the supremum tend to zero by taking a finite set and its uniform tail.

Take a nonnegative \(g_0\in C^\infty_c(U)\) of integral 1, viewed on the circle, and let \(J\subset U\) be a compact interval containing its support. Iteratively choose \(Y_j\) so large that (3), with \(g=g_{j-1}\), is at most \(2^{-j-2}\), and put \(g_j=g_{j-1}F_{Y_j}\). Choose the scales to make the denominator ranges disjoint and to make all \(\rho_{Y_j}\) smaller than the distance of \(J\) to \(\{0,1\}\). The nonnegative measures \(g_j\,dx\) have masses bounded above and away from zero and have a weakly convergent subsequence on the compact circle. The telescoping estimate (3) gives \(|\widehat\mu(k)|\ll(1+|k|)^{-s}\) at every integer \(k\) for the limit. For each fixed \(j\), all subsequent measures are supported on \(J\cap\operatorname{supp}F_{Y_j}\), a closed set. Thus the limit is supported on their intersection. On \(J\) every such circle approximation is a real one, and \(\rho_{Y_j}<n^{-v}\) for each corresponding denominator \(n\le bdY_j\). The disjoint ranges give infinitely many distinct denominators.

To pass from integer to real frequencies, choose \(\chi\in C^\infty_c((0,1))\) equal to 1 near \(J\). The Fourier series of the periodic extension of \(x\mapsto\chi(x)e(-\xi x)\), for fixed real \(\xi\), gives the bound
\[
 |\widehat\mu(\xi)|\le\sum_{k\in\mathbb Z}
          |\widehat\chi(\xi-k)|\,|\widehat\mu(k)|.
\]
For clarity, this is obtained by expanding \(\chi(x)e(-\xi x)\) in the basis \(e(-kx)\); its coefficient at \(k\) is \(\widehat\chi(\xi-k)\). The series is absolutely convergent. By \(1+|\xi|\le(1+|k|)(1+|\xi-k|)\) and rapid decay of \(\widehat\chi\), the right side is \(O((1+|\xi|)^{-s})\): the sum of \((1+|\xi-k|)^{-2}\) over integers is uniformly bounded. Normalize the nonzero limit by its mass. Taking the supremum over \(s<1/(5v)\) gives the asserted Fourier dimension bound.

## 3. The Hausdorff dimension by a direct Cantor estimate

The upper bound follows from the convergent covering sum \(\sum_n n(2n^{-v})^s\) for \(s>2/v\). For the lower bound no assertion about the Lebesgue limsup set, no mass transference, and no application of a prime-denominator theorem to semiprimes is needed.

Fix \(0<s<s_0<2/v<1\). Choose a compact starting interval \(I_0\subset U\), and large scales \(Y_j\) with \(\log Y_j=(\log Y_{j-1})^3\) for \(j\ge2\). Write \(L_j=\log Y_j\) and \(\rho_j=c_0Y_j^{-v}\), and at level \(j\) use the closed intervals of radius \(\rho_j\) centered on the eligible prime fractions with \(n\in\mathcal D_{Y_j}\) in the middle half of each parent. If \(\rho_0\) denotes the radius of \(I_0\), then for each parent at level \(j-1\) there are
\[
 \gg \rho_{j-1}Y_j^2/L_j^3                                             \tag{4}
\]
children. Indeed every \(n\in\mathcal D_{Y_j}\) is comparable to \(Y_j\), and the numerator interval has length \(n\rho_{j-1}\) and endpoints in a fixed positive compact range after division by \(Y_j\). The classical PNT with the same type of remainder for \(\pi(t)\) estimates the count by its logarithmic integral up to \(O(Y_j\exp(-c_3\sqrt{L_j}))\). This error is \(o(\rho_{j-1}Y_j/L_j)\) uniformly, by \(\sqrt{L_j}=L_{j-1}^{3/2}\); the first level is obtained by enlarging \(Y_1\). The exclusion of primes dividing \(n\) removes at most two primes. The resulting \(\gg \rho_{j-1}Y_j/L_j\) numerator choices per denominator give (4). Different reduced fractions at level \(j\) are spaced by at least \((bdY_j)^{-2}\); since \(v>2\) the child intervals are disjoint and lie within their parents. The denominator ranges at different levels are disjoint after choosing the first scale sufficiently large. Each nested point is therefore in the approximation set.

Give each child an equal share of its parent's mass, starting with mass 1 on \(I_0\). This defines a probability measure \(\nu\) on the nested intersection: for example take weak limits of measures constant on the intervals at each level, whose disjoint gaps preserve each previously assigned mass. Every level-\(j\) interval has mass at most \(C L_j^3/(\rho_{j-1}Y_j^2)\le C'\rho_j^{s_0}\). The last inequality holds since \(\rho_{j-1}^{-1}=Y_j^{o(1)}\) and \(v s_0<2\), and finitely many first levels can be absorbed into the constant.

For an arbitrary small interval of length \(r\), choose \(j\) with \(\rho_j\le r<\rho_{j-1}\). It meets at most one level-\((j-1)\) parent for all sufficiently large \(j\), by the separation just proved. By the same spacing it meets at most \(O(1+rY_j^2)\) children. When \(r\le Y_j^{-2}\) it therefore has mass \(O(\rho_j^{s_0})\ll r^s\). Otherwise, using (4), its mass is
\[
 \ll \rho_{j-1}^{s_0}\min(1,C L_j^3 r/\rho_{j-1})
 \ll r^s\,\rho_{j-1}^{s_0-s}L_j^{3s}\ll r^s.
\]
The last inequality follows from \(L_j=L_{j-1}^3\). The mass distribution principle gives dimension at least \(s\). Letting \(s\) increase to \(2/v\) finishes the proof.

## Scope and precedents

- R. Kaufman, [On the theorem of Jarník and Besicovitch](https://doi.org/10.4064/aa-39-3-265-267), and K. Hambrook, [Explicit Salem sets and applications to metrical Diophantine approximation](https://arxiv.org/abs/1604.00411), give the Fourier-decaying-measure method and denominator restrictions with unrestricted numerators. Section 2 uses this type of product construction. The additional estimate here is (1), which retains primality of the numerator and does not use exact Fourier vanishing of a full numerator grid.
- B. Tan and Q.-L. Zhou, [Fourier Dimension in Inhomogeneous Duffin–Schaeffer Conjecture](https://arxiv.org/abs/2604.13868), treat a coprimality condition on a linear expression in the numerator; this is not a primality condition.
- G. Harman, [Metric Number Theory](https://academic.oup.com/book/53380), Theorem 10.8, establishes the exact Hausdorff dimension for fractions with two prime entries, and his [two-prime metric paper](https://doi.org/10.1016/0022-314X(88)90112-6) concerns a Lebesgue-measure criterion. The Hausdorff comparison here is proved directly for the balanced composite denominator boxes; it does not extend the Lebesgue-measure result.
- The analytic input in Section 1 is de la Vallée Poussin's [prime number theorem with a remainder](https://books.google.com/books?id=_O0GAAAAYAAJ) and R. C. Vaughan, [The Hardy–Littlewood method](https://www.cambridge.org/core/books/hardylittlewood-method/5B45E102D5AFAD6FADDD66E4B510E7FA), 2nd ed., Theorem 3.1.

Apart from the supply of denominators, the proof uses only their size and distinctness. The same argument works with any denominator families in a fixed interval \([cY,CY]\) having cardinality \(\gg Y/(\log Y)^A\) for fixed \(A\); the logarithmic losses change but the exponents do not. The theorem as stated singles out the balanced semiprime case and does not claim an optimal Fourier exponent.
