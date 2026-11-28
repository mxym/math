# A one-jump approximation gap with an unbounded alphabet

The fixed-alphabet [one-jump theorem](exchangeable-poisson-product-gap.md) compared a product target with exchangeable compound-Poisson noise. A negative off-origin coefficient of the scalar logarithmic Fourier spectrum gives a version uniform in the alphabet size. The alphabet may grow arbitrarily fast. The rate depends on how many target atoms carry most of its mass, not on the ambient group cardinality.

## 1. Statement

For each \(n\ge2\), let \(G=G_n\) be any finite abelian group, \(\mu=\mu_n\) a given probability law on it, and
\[
  s_n(u)=\min\{\,|A|: A\subseteq G_n,\ \mu_n(A)\ge1-u\,\}.
\]
Suppose that there are fixed \(\alpha,\gamma>0\) and \(b_n\ne0\) in \(G_n\) such that, using \(\widehat p(\chi)=\sum_x p(x)\chi(x)\),
\[
 \inf_{\chi\in\widehat G_n}|\widehat\mu_n(\chi)|\ge\alpha,\qquad
 \frac1{|G_n|}\sum_{\chi\in\widehat G_n}
                    \log|\widehat\mu_n(\chi)|\,\overline{\chi(b_n)}
                              \le-\gamma .                      \tag{1}
\]
The second coefficient is real since the logarithmic magnitude is even under complex conjugation. Both conditions are invariant under translating \(\mu_n\). Let \(\mathcal C_n\) consist of compound Poisson endpoints on \(G_n^n\) with permutation-invariant jump rates, allowing any deterministic diagonal shift. As before, jump rates may depend arbitrarily on \(n\), with any finite total rate and unrestricted dependencies within a jump.

There are positive \(C,c\) depending only on \(\alpha,\gamma\) such that
\[
\begin{split}
 1-e^{-1}- C\,\frac{\log(2+n)}{n}\,
       s_n\!\left(\frac{c}{\sqrt{\log(2+n)}}\right)
 &\le \inf_{\nu\in\mathcal C_n}\|\mu_n^{\otimes n}-\nu\|_{\rm TV}\\
 &\le 1-e^{-1}.                                                  \tag{2}
\end{split}
\]
In particular the sharp limit is \(1-e^{-1}\) whenever the error term tends to zero. Neither \(|G_n|\) nor the total jump rate enters the bound. The constant \(c\) can be taken less than one. This is a one-sided extension of the fixed-group dichotomy: it assumes a uniform *negative* coefficient and does not classify every varying target on the boundary.

For every fixed \(0<t<1\), consider the integer law proportional to \(t^{j^2}\) wrapped modulo an integer \(q_n\ge4\). The conditions hold uniformly in **all** \(q_n\), including their growth with \(n\), and the gap in (2) is
\[
                  1-e^{-1}-O_t\!\left(\frac{\log(2+n)
                                   \sqrt{\log\log(4+n)}}{n}\right).
                                                               \tag{3}
\]
The matching upper bound is valid with zero deterministic shift. This compares supplied forward laws, e.g. an iid coefficient noise law on an additive polynomial quotient. It is not a reconstruction procedure, does not say anything about a concrete scheme, and (2)–(3) do not remove the exchangeability requirement when the modulus grows.

## 2. Size-free histogram estimates

The upper bound is realized by a rate-one Poisson process whose one-jump law is the target product: its one-jump event contributes \(e^{-1}\mu^{\otimes n}\) to the fitted law.

For the lower bound, independently condition each jump vector on its histogram and translate its most frequent symbol to zero, using any fixed tie rule. These translations add a common shift to the final vector and do not affect distance of its empirical law to the translate orbit \(\mathcal O=\{\tau_g\mu\}\). The normalized histogram \(P\) has \(a(P)=1-P(0)=1-\max_x P(x)\). Let \(D\) be their Poisson rate measure and put \(M=\int a(P)\,D(dP)\). Conditional on the normalized histograms \(P_1,\ldots,P_N\), the individual jumps are independent uniform assignments of their histograms to the \(n\) slots. Denote the histogram of their sum by \(T\), and the convolution of the histograms by \(P_*=P_1*\cdots*P_N\).

For a character \(\chi\), the one-coordinate Fourier mean is \(\widehat P_*(\chi)\) and the two-distinct-coordinate conjugate-product mean is the product of
\[
                        r_j=\frac{n|\widehat P_j(\chi)|^2-1}{n-1}.
\]
This is the ordered-pair identity for sampling from each histogram without replacement, since the diagonal of the squared Fourier sum contributes \(n\). If all \(r_j\ge0\), their product is bounded by \(|\widehat P_*|^2\); if the product is negative this also holds, and otherwise there are at least two negative factors and product at most \(1/(n-1)^2\). It follows from the exact squared empirical mean \(1/n+(n-1)\prod_j r_j/n\) that every conditional Fourier variance is at most \(1/(n-1)\). Use Parseval **before** converting to total variation:
\[
                       \mathbb E[\|T-P_*\|_2^2\mid P_j]
                                           \le\frac1{n-1}.      \tag{4}
\]
The norm here is the unweighted squared mass sum over the group. The Fourier averaging factor is \(1/|G|\), so (4) pays no alphabet size.

For large \(M\), Parseval in the other direction gives
\[
          \frac1{|G|}\sum_\chi\int(1-|\widehat P(\chi)|^2)\,dD
                     =\int(1-\textstyle\sum_xP(x)^2)\,dD\ge M .
\]
Thus some character has integrated deficit at least \(M\). Averaging the exact squared empirical mean over the Poisson marks gives
\[
                              \mathbb E|\widehat T(\chi)|^2
                                                   \le 1/n+e^{-M}.
\]
On the event \(\operatorname{dist}_{\rm TV}(T,\mathcal O)\le\varepsilon\le\alpha/4\), the magnitude there is at least \(\alpha/2\). Consequently for \(M>M_0=\log(16e/\alpha^2)\) this event has probability at most \(1/(4e)+4/(\alpha^2 n)\), already more than enough.

## 3. Small marks and a logarithmic witness

Assume \(M\le M_0\). Fix \(h\le1/8\), and divide the independent Poisson marks into small (\(a(P)\le h\)) and large (\(a(P)>h\)). Let \(Q\) be the convolution of the small marks, and \(A_{\rm sm}\) the sum of their \(a(P)\)'s. Small marks satisfy \(|\widehat P(\chi)-1|\le2a(P)\). The power series of the logarithm about 1 gives, simultaneously for every character,
\[
 \left|\log|\widehat Q(\chi)|-
                 \sum_{\text{small }P}(\operatorname{Re}\widehat P(\chi)-1)\right|
                                      \le 8h A_{\rm sm}.         \tag{5}
\]
Indeed each remainder is at most \(8 a(P)^2\), and no Fourier coefficient of a small mark is zero. At any nonzero position, the Fourier inverse coefficient of \(\operatorname{Re}\widehat P-1\) is \((P(x)+P(-x))/2\ge0\). Therefore the off-origin witness coefficient of \(\log|\widehat Q|\) at \(b_n\) is at least \(-8h A_{\rm sm}\).

By the Poisson moment generating expression and the secant bound for \(e^x\) on \([0,1]\),
\[
    \mathbb E e^{A_{\rm sm}/h}
        =\exp\!\left(\int_{a(P)\le h}(e^{a(P)/h}-1)\,dD\right)
                              \le e^{(e-1)M_0/h}.
\]
For \(h\le\gamma/[64(e-1)(1+M_0)]\) we obtain
\[
             \Pr(A_{\rm sm}>\gamma/(32h))
                             \le \exp(-\gamma/(64h^2)).          \tag{6}
\]
Outside this exceptional event the witness in \(Q\) is at least \(-\gamma/4\). Any probability law within \(4\varepsilon\) of \(\mathcal O\), with \(\varepsilon=\alpha h/100\), has all Fourier magnitudes at least \(\alpha/2\). Its logarithmic witness differs from that of \(\mu\) by at most \(16\varepsilon/\alpha\): Fourier differences are bounded by twice TV, and the real logarithm is \(2/\alpha\)-Lipschitz on \([\alpha/2,1]\). For \(h\le\gamma/64\), this is incompatible with (1) and the good-event witness of \(Q\). In particular the product histogram cannot be near the orbit if the large-mark count is zero. Unlike a simultaneous concentration bound over characters, (5)–(6) incur no size-dependent union bound.

To control positive counts, define the translation-invariant statistic
\[
                    \ell(P)=-|G|^{-1}\sum_\chi\log|\widehat P(\chi)|,
\]
with value \(+\infty\) if any coefficient vanishes. It is additive under convolution. Since \(-\log x\ge(1-x^2)/2\), Parseval gives \(\ell(P)\ge a(P)/2\). Being within \(4\varepsilon\) of \(\mathcal O\) forces \(|\ell(P)-\ell(\mu)|\le16\varepsilon/\alpha\). Conditional on the small marks and an ordered independent infinite list of possible large marks, each added large mark raises the statistic by more than \(h/2\), unless it is already infinite. The short acceptance interval has length \(32\varepsilon/\alpha=0.32h<h/2\), so at most one count on the list can land in it. On the good event from (6) the actual acceptable count, if any, must be positive. The number of marks is an independent Poisson variable. Its mass at any prescribed \(k\ge1\) is at most \(e^{-1}\), by maximizing over the rate at \(\lambda=k\) and using \((1+1/k)^k<e\). This proves
\[
              \Pr(\operatorname{dist}_{\rm TV}(P_*,\mathcal O)
                               \le4\varepsilon)
                      \le e^{-1}+\exp(-\gamma/(64h^2)).          \tag{7}
\]

## 4. Effective support and the Gaussian corollary

Take a set \(A\) of size \(s=s_n(\varepsilon/2)\) carrying at least \(1-\varepsilon/2\) of \(\mu\). For any probability \(p\),
\[
                   \|p-\mu\|_{\rm TV}
                           \le \|(p-\mu)|_A\|_1+\mu(A^c).
\]
Indeed the off-set \(L^1\) distance is at most twice the target tail plus the on-set mass discrepancy. For iid observations from \(\mu\), their empirical law has \(\mathbb E\|T-\mu\|_2^2\le1/n\). Thus it is within TV \(\varepsilon\) of \(\mu\), and hence of \(\mathcal O\), except on an event of probability at most \(4s/(n\varepsilon^2)\). For an approximate fit, if \(T\) is within \(\varepsilon\) of \(\mathcal O\) and \(\|T-P_*\|_2\le\varepsilon/\sqrt s\), apply the same off-set bound on the corresponding translated \(A\). The distance of \(P_*\) to the orbit is at most \(2\varepsilon+\varepsilon+\varepsilon/2<4\varepsilon\). By (4) the latter histogram comparison fails with probability at most \(s/((n-1)\varepsilon^2)\). The empirical event is therefore a valid TV lower-bound test, of product mass near one and fitted mass bounded by (7) plus that error. In the large-\(M\) case use the direct bound in Section 2.

Take \(h\) to be the minimum of \(1/8,\gamma/64,\gamma/[64(e-1)(1+M_0)]\) and \(\sqrt{\gamma/(128\log(2+n))}\). Equation (6) is then at most \((n+2)^{-2}\). With \(\varepsilon=\alpha h/100\), the remaining error is bounded by (2) after adjusting the constants. All comparisons use uniform effective supports rather than the raw cardinalities of \(G_n\).

For the Gaussian application, the characteristic function of the integer law proportional to \(t^{j^2}\) is continuous, positive and bounded away from zero on the circle by the [Jacobi triple product](https://dlmf.nist.gov/20.5.E9). This gives a uniform \(\alpha_t>0\) after arbitrary modular wrapping. The integer-frequency coefficients of its logarithm are
\[
                  (-1)^{m+1} R_m,\qquad
       R_m=\frac{t^m}{m(1-t^{2m})},\qquad m=1,2,\ldots ,
\]
with equal coefficients at \(\pm m\). This follows by logarithm expansion of the normalized Jacobi product. The logarithm sampled on the \(q\)-grid aliases these coefficients. At the nonzero residue 2 and for even \(q\ge4\), all aliased terms are negative and one is \(-R_2\). For odd \(q\ge5\), write \(R_m=\int x^m\,d\eta(x)\) with the positive measure \(d\eta(x)=\sum_{j\ge0}\mathbf1_{0<x\le t^{2j+1}}\,dx/x\), supported in \(0<x\le t\). The aliased coefficient equals
\[
            \int \frac{-x^2+x^{q-2}}{1+x^q}\,d\eta(x)
                   \le -\frac{1-t}{2}R_2 ,
\]
using \(x^{q-2}\le x^3\) and \(1+x^q\le2\). Absolute convergence follows from \(t<1\). Thus (1) holds with \(\gamma_t=(1-t)R_2/2>0\). The integer Gaussian has tail outside a radius \(O_t(1+\sqrt{\log(1/u)})\) at most \(u\), by the elementary bound \(\sum_{j\ge B}t^{j^2}\le t^{B^2}/(1-t^{2B+1})\). Reduction modulo any integer cannot increase that tail outside the image of this support. Substituting in (2) proves (3).

For the **unwrapped** integer Gaussian, the sharp constant against arbitrary finite-rate compound Poisson laws on \(\mathbb Z^n\), even nonexchangeable laws and arbitrary deterministic translations, follows immediately by projecting modulo a fixed integer \(q\ge4\) and using the [arbitrary-rate fixed-alphabet theorem](arbitrary-poisson-product-gap.md), then the one-jump upper construction. The same argument covers arbitrary rates on \((\mathbb Z/q_n)^n\) if all \(q_n\) are multiples of a fixed \(q\ge4\). It does not cover arbitrary rates on growing prime moduli. The added result is the alphabet-uniform exchangeable estimate (2), not a new exact scalar embedding result.
