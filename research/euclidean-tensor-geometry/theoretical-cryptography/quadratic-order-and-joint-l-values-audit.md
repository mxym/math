# Quadratic orders at \(-4N\) and what joint \(L(1)\) estimates quantify

This note distinguishes the order from its maximal order, a joint analytic estimate from an independent model, and an average estimate from one at a specified discriminant. The new quantitative comparison is an unconditional coupled law for logarithms of \(L(1)\) for a fixed tuple of related quadratic twists. Its simple two-field example has strictly negative centered covariance. These statements are about orders and analytic distributions, not a recovery or factoring procedure and not a complexity bound for exact class numbers.

## 1. Fundamental discriminant, conductor, and two different class-group objects

For any positive integer \(N\), write \(N=m a^2\) with \(m\) positive squarefree. Let \(D=-4N\), and let \(\Delta\) be the field discriminant of \(\mathbb Q(\sqrt{-m})\). The integral bases of a quadratic field give
\[
(\Delta,f)=
\begin{cases}
(-m,2a),&m\equiv3\pmod4,\\
(-4m,a),&m\not\equiv3\pmod4,
\end{cases}
\qquad D=f^2\Delta .
\tag{1}
\]
In particular \(-4N\) is fundamental **if and only if \(N\) is squarefree and \(N\equiv1,2\bmod4\)**. This is a classification, not an assumption that a squarefree part or the conductor is already available as an input.

Let \(H(D)\) denote the proper primitive form class group, or equivalently the invertible ideal class group of the order \(\mathcal O_f=\mathbb Z+f\mathcal O_K\). Write \(h(D)=|H(D)|\) and \(w_D=|\mathcal O_f^\times|\). The [Gauss order class-number formula and exact sequence, Cox Theorem 7.24 and (7.25)](https://www.math.utoronto.ca/~ila/Cox-Primes_of_the_form_x2%2Bny2.pdf) give
\[
h(D)=h(\Delta)\frac{f}{[\mathcal O_K^\times:\mathcal O_f^\times]}
          \prod_{p\mid f}\left(1-\frac{\chi_\Delta(p)}p\right),
\qquad H(D)\twoheadrightarrow H(\Delta).
\tag{2}
\]
The unit index is 1 except for proper suborders of the fields of discriminant \(-3,-4\); there it is 3, respectively 2. At conductor primes already ramified in \(K\), the displayed Euler factor is one. The quadratic Kronecker character \(\chi_D\) is induced from \(\chi_\Delta\), and is zero at any additional conductor prime, so
\[
L(s,\chi_D)=L(s,\chi_\Delta)
       \prod_{p\mid f}(1-\chi_\Delta(p)p^{-s}).
\tag{3}
\]
This follows first for \(\Re(s)>1\) from the Euler factors and extends to \(s=1\). Together with the primitive Dirichlet class-number formula, (2)–(3) give \(h(D)=w_D\sqrt{|D|}L(1,\chi_D)/(2\pi)\). Thus for several orders with a single primitive \(\Delta\), the normalized \(L\)-values after their finite Euler corrections are exactly equal; even their log approximation errors are exactly the same if transferred from one common primitive approximation using exact corrections.

For the precise two-torsion count, let \(r=\omega_{\rm odd}(N)\). The genus group is \(H(D)/H(D)^2\), where the square denotes the subgroup of squares. Its size equals \(|H(D)[2]|\) by the square homomorphism on a finite group, but the two constructions are not the same functor. Substituting \(D=-4N\) in the arbitrary-discriminant genus formula stated by [Kaplan–Williams, (1)–(2)](https://www.impan.pl/shop/en/publication/transaction/download/product/82538) gives
\[
\dim_{\mathbf F_2} H(-4N)[2]=
\begin{cases}
r-1,&N\equiv3\pmod4,\\
r+1,&8\mid N,\\
r,&\text{otherwise}.
\end{cases}
\tag{4}
\]
Here \(N\equiv3\bmod4\) makes \(D\equiv4\bmod16\); \(8\mid N\) makes \(D\equiv0\bmod32\). The other cases include \(v_2(N)=1,2\). All primes dividing \(D\) enter the genus formula, not just the primes in the primitive discriminant. This is an exact rank, not a statement that the full two-primary class group has exponent two.

There is a small example in which all three distinctions are needed. With \(D=-80\) and \(\Delta=-20\) the conductor is 2, the units are unchanged, and \(\chi_\Delta(2)=0\). The Kronecker characters are equal at every integer, and all their \(L\)-values are equal. The reduced primitive forms for \(-20\) are \((1,0,5),(2,2,3)\). Hence (2) gives class numbers 4 and 2, and (4) gives rank one in both. The order-to-field map is consequently a surjection \(\mathbb Z/4\to\mathbb Z/2\); it is an isomorphism on the quotients by squares but zero when restricted to elements annihilated by 2. In particular an order-to-field surjection does not imply surjective lifting on two-torsion. In the same fixed-field family \(D=-20\cdot4^j\) the \(L\)-function stays unchanged, \(h(D)=2^{j+1}\), and (4) gives rank one for \(j=0,1\), but rank two for \(j\ge2\). The previously recorded [full-class-number divisibility audit](https://github.com/mxym/math/blob/3d1ac64/research/euclidean-tensor-geometry/theoretical-cryptography/schnorr-lenstra-full-class-number-genus-cap.md) only used a rank lower bound; this example concerns the different maps, not that divisibility premise.

## 2. The correct shared-prime law for a fixed tuple of primitive twists

Fix any finite list \(s_1,\ldots,s_j\) of positive squarefree integers, independent of \(X\). Let \(M=8\prod_{p\ {\rm odd},\,p\mid \prod_i s_i}p^2\). Choose \(n\) uniformly among positive squarefree \(n\le X\) with \(n\equiv1\bmod M\), and let \(\Delta_i(n)\) be the fundamental discriminant of \(\mathbb Q(\sqrt{-s_i n})\). By construction \(n\) is coprime to every \(s_i\), and \(\Delta_i(n)=-c_i s_i n\), where \(c_i=1\) for \(s_i\equiv3\bmod4\) and \(c_i=4\) otherwise. At every \(p\mid M\), \(\eta_{i,p}=\chi_{\Delta_i(n)}(p)\) is constant in the family. For \(p\nmid M\) set \(\varepsilon_{i,p}=\left(\frac{-s_i}{p}\right)\).

Let \(U_p\), for \(p\nmid M\), be independent **across primes** with law
\[
\Pr(U_p=0)=\frac1{p+1},\qquad
\Pr(U_p=1)=\Pr(U_p=-1)=\frac p{2(p+1)}.
\]
Define the limiting vector by components
\[
S_i=\sum_{p\mid M}-\log(1-\eta_{i,p}/p)
           +\sum_{p\nmid M}-\log(1-\varepsilon_{i,p}U_p/p).
\tag{5}
\]
The last series converges almost surely and in \(L^2\): the linear terms are independent centered bounded variables with summable variance, and the remaining terms are absolutely summable. Write \(Z_X=(\log L(1,\chi_{\Delta_i(n)}))_{i=1}^j\). Then the laws satisfy
\[
W_2\bigl(\mathcal L(Z_X),\mathcal L((S_i)_{i=1}^j)\bigr)
       =O_{s_1,\ldots,s_j}((\log X)^{-1/2}).
\tag{6}
\]
Here \(W_2\) is the infimum, over couplings, of the root mean square Euclidean distance. The same \(U_p\) occurs in **every** component in (5), including the common zero on multiples of \(p\). It is not correct to put independent copies in different components.

**Proof.** First, for any \(Q\) divisible by \(M\), squarefree averaging of a \(Q\)-periodic function \(g\) with \(|g|\le1\) gives
\[
\sum_{n\le X}\mu^2(n)g(n)
 =X\sum_{d=1}^{\infty}\frac{\mu(d)}{d^2}
          \frac1Q\sum_{b\bmod Q}g(d^2b)+O(Q\sqrt X).
\tag{7}
\]
Indeed expand \(\mu^2(n)=\sum_{d^2\mid n}\mu(d)\), estimate the incomplete period for \(d\le\sqrt X\) by \(Q\), and bound the \(d\)-series tail by \(O(\sqrt X)\) after multiplication by \(X\). Apply this to \(g\) restricted to \(n\equiv1\bmod M\). For \(Q=M\prod_{p\in J}p^2\) with \(J\) disjoint from the primes of \(M\), the normalized main term is the uniform independent product on residues \(n\bmod p^2\) other than 0 for the primes in \(J\). To see it at a prime \(p\in J\), the local \(d\)-factor without \(p\) is uniform on all \(p^2\) residues. The term with \(p\) contributes \(-p^{-2}\) supported at the residue 0, removing exactly that residue. The other local factors come from CRT; outside \(Q\) they are the convergent factors \(1-p^{-2}\), and the progression factor is positive. The denominator counting the progression is \(c_M X+O_M(\sqrt X)\) with \(c_M>0\). Therefore the projected probability law on \(J\) has total variation error \(O_M(Q/\sqrt X)\). The Legendre symbol \((n/p)\) on these nonzero residues modulo \(p^2\) is 0 at the \(p-1\) nonzero multiples of \(p\), and has the two signs equally often otherwise. This is precisely the law of \(U_p\).

Second, take \(Q_0=C_sX\) for a fixed constant bounding all \(|\Delta_i(n)|\), and \(z=(\log Q_0)^{180}\). [Granville–Soundararajan, Proposition 2.2, (2.1), and their proof of Theorem 3](https://arxiv.org/pdf/math/0206031v1) with \(A=4\) bound the exceptional set by \(Q_0^{1/2}\) primitive characters and outside it approximate \(L(1,\chi)\) by its Euler product up to \(z\) with relative error \(O((\log Q_0)^{-10})\). On this family each map \(n\mapsto\Delta_i(n)\) is injective, so at most \(O_s(\sqrt X)\) values of \(n\) are exceptional for any of the \(j\) components. The real log error has the same bound outside the exceptions. On the exceptional set it is \(O_s(\log X)\): the analytic class-number formula gives \(L(1,\chi_\Delta)\gg |\Delta|^{-1/2}\) since \(h(\Delta)\ge1\) and \(w_\Delta\le6\); summing to the character period and using partial summation gives \(L(1,\chi_\Delta)\ll \log(2|\Delta|)\). The short product has log bounded in absolute value by \(O(\log z)\). Thus the exceptions have a negligible contribution to the mean-square log error, even though none are assigned a small pointwise error.

Third, put \(Y=(\log X)/32\). For the primes \(Y<p\le z\), all coprime to \(M\) once \(X\) is large, the log tail equals its linear term plus a deterministic \(O(\sum_{p>Y} p^{-2})\). For distinct \(p,q\) in this range, (7) with period \(Mp^2q^2\) shows that \(\mathbb E[(n/p)(n/q)]=O_M(z^4/\sqrt X)\); the product-model expectation is zero. The diagonal terms in the linear tail have total second moment at most \(\sum_{p>Y}p^{-2}=O(1/Y)\). In particular
\[
\mathbb E\left|\sum_{Y<p\le z}\frac{\chi_{\Delta_i(n)}(p)}{p}\right|^2
     \ll \frac1Y+\frac{z^4}{\sqrt X}(\log z)^2 .
\]
For the model in (5), the \(p>Y\) tail similarly has mean-square norm \(O_s(1/Y)\) by independence across primes. Finally (7) couples the finite residue arrays up to \(Y\) with the independent model. By the prime number theorem \(M\prod_{p\le Y,p\nmid M}p^2\le M\exp(3Y)\) for large \(X\); thus the probability of a coupling mismatch is \(O_M(X^{-3/8})\) or smaller. The finite log vector has norm \(O_s(\log Y)\) in either array. Its mean-square coupling error is negligible relative to \(1/Y\). The triangle inequality in \(L^2\) now gives (6). No independence of the different twists was invoked. \(\square\)

## 3. A strictly negative centered covariance for two primitive discriminants

Take \(s_1=1,\ s_2=2\), so that \(M=8\) and the two discriminants are \(-4n,-8n\) for squarefree \(n\equiv1\bmod8\). At odd \(p\), the two signs differ by \(\epsilon_p=(2/p)\). Let \(a_p=\operatorname{arctanh}(1/p)\) and \(m_p=-\tfrac12\log(1-p^{-2})\). The elementary identity
\[
-\log(1-v/p)=a_p v+m_p v^2\quad(v\in\{0,1,-1\})
\]
shows that the contribution at \(p\) to the centered covariance in the limiting law is
\[
\epsilon_p\frac p{p+1}a_p^2+\frac p{(p+1)^2}m_p^2 .
\tag{8}
\]
The first term comes from the common sign; the second comes from the common event \(U_p=0\). The sign-factor values at 3 and 5 are both \(-1\). Since \(a_p\ge1/p\), their negative contributions total at most \(-1/12-1/30\). The two positive \(m_p\)-terms there are at most \(1/1024+1/9216\), from \(m_p\le1/(2(p^2-1))\) and \({p}/{(p+1)^2}\le1/4\). For \(p\ge7\) the absolute value of the summand is at most
\[
a_p^2+m_p^2 \le \frac{p^2+1/4}{(p^2-1)^2}
             \le \frac{11}{10p^2}.
\]
The odd-integer comparison \(\sum_{k\ge3}(2k+1)^{-2}\le 1/49+1/14=9/98\) gives an upper bound \(99/980\) for the tail. Thus the limiting covariance is at most \(-16439/1128960<-0.01\). By the mean-square coupling in (6), the actual centered covariance tends to this limiting covariance, so the two logs are not asymptotically independent. No claim about the uncentered product, or about the sign for all pairs of twists, is being made.

The established paired-field literature should not be confused with a product of independent marginal laws: [Kable–Yukie I](https://doi.org/10.2748/tmj/1113247648), [II](https://doi.org/10.2969/jmsj/1191419001), and [III](https://www.sciencedirect.com/science/article/pii/S0022314X02000586) give mean products of \(h_FR_F\) and \(h_{F^*}R_{F^*}\) for companion fields in a fixed biquadratic setting, and [Taniguchi, Definition 11.1 and Theorem 11.2](https://www.numdam.org/item/10.5802/aif.2363.pdf) study a normalized **uncentered** mixed moment. This is genuine prior work about paired quadratic fields. These particular statements are not the centered log covariance or fixed-tuple law (6); no global priority claim is intended.

## 4. Fixed-input quantifiers and precision

The unconditional approximation used in (6) is simultaneous on the complement of a counted exceptional set in a growing family. It is not a guarantee at an arbitrarily specified \(N\), nor a distribution theorem uniform in a growing list or moving \(s_i\). For comparison, the zero-free-region form of [Granville–Soundararajan, Lemma 2.1](https://arxiv.org/pdf/math/0206031v1) under GRH does give a genuinely pointwise statement for primitive conductors \(q\le Q_0\). For \(y=(\log Q_0)^{24}\), use \(\sigma=1,\ \sigma_0=1/2\) and \(t=0\) in the lemma. The logarithmic error is \(O(\log Q_0\,(\log y)^2y^{-1/2})\). Extending the prime-power sum to all powers of the primes up to \(y\) costs \(O(y^{-1/2})\): split the primes at \(\sqrt y\) and use a geometric tail for each smaller prime. This gives a uniform log error \(O((\log Q_0)^{-10})\), conditional on the relevant GRH, so the bound holds simultaneously for any specified fixed tuple satisfying that hypothesis. Formula (3) can transfer it to orders with the finite Euler factors accounted for. Neither the exceptional-set argument nor this uniform conditional estimate supplies the much finer absolute precision needed to round a generic class-number formula. For example an absolute \(L(1,\chi_D)\) error strictly below \(\pi/(w_D\sqrt{|D|})\) is the usual bound-based sufficient condition for unique nearest-integer rounding in that formula; a power saving in \(\log|D|\) is not this certificate. This is a precision and quantifier comparison, not a lower bound for some other exact method.
