# Column types, entropy, and the limiting ambiguity of monomial observations

## 1. Statements

Let \(A\) be a fixed integer \(m\times k\) matrix, with columns \(a_i\). For independent uniform positive integers \(U_i\le H_i\), observe the vector \(Y\) of positive rational numbers
\[
                           Y_j=\prod_i U_i^{A_{ji}} .
\]
Negative entries are allowed. The dimensions and \(A\) are fixed when taking limits. The fibre size \(R(Y)\) counts the ordered tuples in the same rectangle giving the observed vector, including the sampled tuple. All logarithms and entropies are natural.

Delete the zero columns, and partition the remaining columns into classes \(\mathcal C\) of equal columns. Put \(P_C=\prod_{i\in C}U_i\) and \(P=(P_C)_C\). For every rectangle and every \(A\), there is a constant depending only on \(k\) such that
\[
                             H(P\mid Y)\le C_k .              \tag{1}
\]
In particular the conditional uncertainty in the input is, up to a uniformly bounded term, the sum of the within-class product equivocations and the entropies of the zero-column variables. The same decomposition holds for the *random* log fibre sizes, with a nonnegative error of bounded \(L^1\), not just for their expectations.

For the following trichotomy, let each \(H_i\to\infty\), with no restriction on their relative rates:
* With all columns nonzero and distinct, \(R(Y)\) converges in total variation to a finite integer-valued law \(R_\infty(A)\). Also \(H(U\mid Y)\to\mathbb E\log R_\infty(A)\), which is finite and independent of the rates of the \(H_i\). A finite-prime approximation to this law and to the entropy is given below. If \(A\) has column rank \(k\), every fibre is singleton. If the distinct nonzero columns are dependent, then both \(\Pr(R_\infty=1)>0\) and \(\Pr(R_\infty>1)>0\); in particular the entropy limit is strictly positive.
* A zero column or a repeated nonzero column instead implies \(R(Y)\to\infty\) in probability. No fixed power relation between the side lengths is needed for this divergence.

These are statements about the law at the observation of a **sampled tuple**, not about a uniform selection from the distinct observations. They do not supply a procedure for finding an alternate representation from an observed value.

## 2. Rare prime profiles carry bounded total entropy

First ignore the zero-column coordinates; every use of a valuation profile in this section refers to the remaining coordinates. Put
\(e_p=(v_p(U_i))_i\) and \(|e_p|=\sum_i(e_p)_i\).
The exceptional profile \(E_p\) reports the entire vector \(e_p\) when \(|e_p|\ge2\), and otherwise reports a single null label. For each possible vector \(e\) of sum \(s\ge2\),
\[
              \Pr(E_p=e)\le p^{-s}.
\]
Indeed its event implies all the corresponding divisibilities, and their probabilities multiply and are bounded by the reciprocals because the \(U_i\) are independent uniforms. The function \(-x\log x\) increases on \([0,e^{-1}]\), and \(p^{-s}\le1/4\). There are at most \(\binom{s+k-1}{k-1}\) such vectors of sum \(s\). The entropy contribution from the null label is at most the remaining probability, using \(-(1-z)\log(1-z)\le z\). These facts give
\[
       H(E_p)
            \le C_k(\log p)\sum_{s\ge2}\binom{s+k-1}{k-1}s p^{-s}
            \le C'_k \frac{\log p}{p^2}.                     \tag{2}
\]
The constants are uniform also at \(p=2\), for instance by bounding \(p^{-(s-2)}\le2^{-(s-2)}\). Consequently the complete exceptional record has bounded entropy by subadditivity. For \(x\ge2\), the sub-record \(E_{>x}=(E_p)_{p>x}\) satisfies
\[
                  H(E_{>x})\le C_k\tau(x),\qquad
                  \tau(x)=\sum_{p>x}\frac{\log p}{p^2}
                         =O\left(\frac{\log x}{x}\right).    \tag{3}
\]
For a fixed rectangle only finitely many entries are nonconstant. The displayed bound on the tail follows even if one sums over all integers instead of primes.

The prime exponent vector of the rational observation is \(Ae_p\). If the record at \(p\) is non-null, \(e_p\) is known in the conditioned information. If it is null, either \(e_p=0\), giving \(Ae_p=0\), or \(e_p\) is a single standard basis vector, giving the nonzero corresponding column. Thus \(Ae_p\) identifies the column class of the unique occurrence in the latter case. A zero output exponent vector does not hide an unexceptional occurrence because all retained columns are nonzero. In every case, \(Y\) together with the record determines the exponent sum within each column class, hence determines \(P\). This proves (1) by \(H(P\mid Y)\le H(E\mid Y)\le H(E)\); no distributional independence of the primes was needed.

Conversely \(Y\) is a deterministic function of \(P\). The fibre size of the class-product vector itself is
\[
                    r_P(P)=\prod_{a_i=0}H_i\prod_{C\in\mathcal C}
                                         r_C(P_C),
\]
where \(r_C\) counts the ordered factorizations restricted to its own coordinates. Uniformity on the full rectangle gives
\[
                      \Pr(P\mid Y)=r_P(P)/R(Y)
\]
at the sampled pair \((P,Y)\). Therefore
\[
 \log R(Y)=\sum_{a_i=0}\log H_i+\sum_{C\in\mathcal C}\log r_C(P_C)
                                     +D,\qquad
                   D=-\log\Pr(P\mid Y)\ge0,\quad
                   \mathbb E D\le C_k .                      \tag{4}
\]
Taking expectations proves the entropy decomposition. When all columns are nonzero and distinct, \(P\) is just the tuple itself, and in particular \(\mathbb E\log R\le C_k\) in this case. Column dependences of any sign do not affect (2)–(4).

## 3. The finite limiting law for distinct nonzero columns

Assume now all columns are nonzero and distinct. For every fixed \(x\ge2\), reveal only \(E_{>x}\). At primes \(p>x\) the same argument as in Section 2 identifies the *individual* exponents, not just class totals. For primes \(p\le x\) no exceptional profile is prescribed. Thus the fibre of \((Y,E_{>x})\) at the actual tuple is exactly the collection in which the high-prime parts of every coordinate are fixed, while the small-prime exponent vectors can vary subject to giving the same observed valuation vectors and respecting the rectangle. Let its cardinality be \(r_x(U)\). This statement applies even when the high-prime record is nonempty, and includes high prime profiles which cancel out of all components of the rational observation. By the chain rule and (3),
\[
       0\le\mathbb E\log R(Y)-\mathbb E\log r_x(U)
                     = H(E_{>x}\mid Y)\le C_k\tau(x).         \tag{5}
\]
For any fixed tuple \(r_x(U)\) is nondecreasing in \(x\).

Here is the exact limiting experiment for each finite \(x\). Take independent geometric \(e_{ip}\) at each \(p\le x\) with
\(\Pr(e_{ip}=j)=(1-1/p)p^{-j}\) and independent mean-one exponential slacks \(S_i\), also independent of the valuations. Let \(R_x\) be the number of choices of nonnegative integer vectors \(e'_p\), for \(p\le x\), satisfying
\[
        A e'_p=A e_p\ \ (p\le x),\qquad
        \sum_{p\le x}(e'_{ip}-e_{ip})\log p\le S_i
                                                    \ \ (1\le i\le k).   \tag{6}
\]
This is a finite count, because each sum of nonnegative new exponents times \(\log p\) is bounded above by \(S_i+\sum_{p\le x}e_{ip}\log p\). It is at least one. This is a probabilistic limit formula, not a claim about finding an element in a fibre of a supplied product.

To see convergence to (6), for an actual tuple the slack is \(S_{i,H}=-\log(U_i/H_i)\). After holding its high-prime part fixed, (6) with the actual valuations and this slack describes its exact \(r_x(U)\). For any fixed finite list of exact valuations, their event is a union of residue classes modulo \(\prod_{p\le x}p^{e_p+1}\) in each coordinate. Counting those classes in an interval of the form \([1,t H_i]\) shows that \(U_i/H_i\) converges jointly with that finite valuation vector to an independent uniform \([0,1]\) variable and the product geometric vector. The tail of each fixed valuation family is uniformly negligible, by \(\Pr(v_p(U_i)\ge s)\le p^{-s}\), and the coordinates \(i\) are independent. Applying \(-\log\) to the uniform ratios gives the exponential slacks.

For fixed bounded valuations and bounded slacks, only finitely many new assignments in (6) can occur. Their cutoff inequalities have boundary at finitely many exact real slack values, each of probability zero in the model. Truncating the slacks and valuations, and then using the joint convergence just shown, proves convergence of the distribution of \(r_x(U)\) to \(R_x\). The limit is integer-valued, so pointwise convergence of mass functions and total mass one give convergence in total variation. Its log expectations also converge. Indeed,
\[
             0\le\log r_x(U),\ \log R_x
                    \le \sum_i\left(S_i+\sum_{p\le x}e_{ip}\log p\right)
\]
with the corresponding real-sample or limiting coordinates. The bound counts possible positive integers for each new small-prime part, ignoring further constraints. The right side has bounded second moment uniformly in the rectangle for fixed \(x\): the valuation tails just cited apply, and
\(\Pr(-\log(U_i/H_i)\ge t)=\lfloor H_i e^{-t}\rfloor/H_i\le e^{-t}\) for \(t\ge0\). Thus the required uniform integrability holds.

Use one common family of independent slacks and all independent geometric prime valuations to couple \(R_x\) for all cutoffs. Extending an admissible assignment by leaving the new primes unchanged shows \(R_x\) is nondecreasing in \(x\). Its log expectation is uniformly bounded by (5) and the finite-rectangle bound of Section 2. Hence \(R_\infty=\lim_{x\to\infty}R_x\) is almost surely finite, and the integer sequence eventually stabilizes almost surely. More precisely, for \(x'\ge x\) the bound (5) applies to \(\mathbb E\log r_{x'}-\mathbb E\log r_x\); take the rectangle limit at fixed \(x,x'\), then monotone convergence as \(x'\to\infty\). This gives
\[
                  0\le \mathbb E\log(R_\infty/R_x)
                                      \le C_k\tau(x).         \tag{7}
\]
Together with (5) and fixed-\(x\) convergence, (7) proves the entropy convergence in Section 1.

For total variation of the whole fibre size, couple \(R(Y)\) and \(r_x(U)\) using the same tuple. For any fixed integer \(M\ge2\), if these distinct integers are at most \(M\), their ratio is at least \(1+1/M\). By (5) and the uniform bound on \(\mathbb E\log R\),
\[
    \Pr(R(Y)\ne r_x(U))
      \le \frac{C_k\tau(x)}{\log(1+1/M)}+\frac{C_k}{\log M}.
\]
The same estimate follows from (7) for \(R_\infty,R_x\). First choose \(M\) large, then \(x\) large, and finally pass to the rectangle limit for that fixed \(x\). The triangle inequality in total variation proves the asserted convergence. This proof does not confuse a log expectation approximation with an approximation of the unbounded integer law.

## 4. Singleton and non-singleton mass

If the columns have full rank, equality of the observations forces equality of their exponent vectors at each prime by injectivity of the rational linear map \(A\); this gives the exact singleton assertion for every rectangle. Conversely if the columns are dependent, let \(w\ne0\) be an integral kernel vector. Write \(w=w^+-w^-\) with nonnegative, disjoint parts. At \(p=2\) the model event \(e_2=w^+\) has positive probability. The alternative \(e'_2=w^-\) gives the same vector \(Ae_2\), and it obeys all slack bounds with positive probability, since every slack is independent and has an unbounded exponential law. Thus \(R_2\ge2\) with positive probability, and \(\Pr(R_\infty>1)>0\).

For every matrix in the distinct nonzero case, there is also positive singleton mass. In the infinite model take the event that all exponents at \(p\le x\) are zero, and all \(S_i<\log2\). Its probability is
\[
                        2^{-k}\prod_{p\le x}(1-1/p)^k
                                 \asymp_k (\log x)^{-k}
\]
by Mertens's prime sum (expanding the log, the square terms are summable). On this event \(R_x=1\): any nonzero new small-prime exponent would increase at least one coordinate by a factor of at least 2, incompatible with its slack. This does not assume that \(A\) has no nonnegative kernel. On this same event, \(R_\infty>1\) would imply \(\log(R_\infty/R_x)\ge\log2\). The probability of that intersection is at most \(C_k\tau(x)/\log2\) by (7), which is smaller than the event probability for all sufficiently large \(x\). Hence \(\Pr(R_\infty=1)>0\). Both conclusions together give a strictly nontrivial finite law in the dependent case and the stated strict positivity of its log expectation.

## 5. Repeated columns force divergence at arbitrary heights

It suffices to prove that for \(s\ge2\) independent uniforms \(V_i\le H_i\), with every \(H_i\to\infty\), the representation count of their sampled product inside the same \(s\)-rectangle diverges in probability. Then a repeated nonzero column class can vary all its within-class representations while holding the other factors fixed, and equation (4) also counts the zero columns directly.

Fix \(\eta>0\), and restrict \(V_i\) to \([1,\lfloor e^{-\eta}H_i\rfloor]\). Under the original sample this event has limiting probability \(e^{-s\eta}\). Within the restricted rectangle take \(H_*\) to be the minimum side and choose \(y\to\infty\) so that \(\log H_*/\log y\to\infty\), for instance \(\log y=(\log H_*)/(\log\log H_*)^2\). The full small-prime geometric approximation holds in total variation \(o(1)\) independently for each coordinate, by the cited Kubilius estimate. The hypothesis of arbitrary relative rates causes no problem because the minimum side controls all its parameters.

In that independent model, pool the valuations at each \(p\le y\). Conditional on the pooled totals \(M_p\), all allocations are equally likely, for the same elementary geometric-probability reason as in Section 3's model. There are
\(D=\prod_{p\le y}\binom{M_p+s-1}{s-1}\) assignments. Separate them by the first \(s-1\) small-factor logarithms in half-open bins of length \(\eta/(s-1)\). As in (6), all allocations in the same bins move each factor's logarithm by at most \(\eta\), so they give valid product representations at the original bounds with the large-prime parts held fixed. If \(T=\sum_{p\le y}M_p\log p\), the number of bins used is at most \((1+(s-1)T/\eta)^{s-1}\).

The independent prime contributions to \(\log D\) have total mean \(s\log s\log\log y+O_s(1)\) and variance \(O_s(\log\log y)\). To check this, at prime \(p\) the event \(M_p=1\) has probability \(s/p+O_s(p^{-2})\), and its contribution is \(\log s\). For \(M_p\ge2\) the contribution is bounded by \(M_p\log s\) and that part of its first moment is \(O_s(p^{-2})\); its whole second moment is \(O_s(p^{-1})\). These follow directly from summing the geometric tail for a fixed number of variables. Therefore for any fixed \(\epsilon>0\), with probability tending to one the pool has \(D\ge(\log y)^{s\log s-\epsilon}\). Also \(\mathbb E T=O_s(\log y)\) by the prime logarithm sum, so \(T\le(\log y)^{1+\epsilon}\) with probability tending to one. On this event the number of bins is at most \(C_{\eta,s}(\log y)^{(s-1)(1+\epsilon)}\).

For any fixed integer \(B\), given the pool the probability of landing in a bin of size at most \(B\) is at most \(B\) times the number of bins divided by \(D\). Choose \(\epsilon\) small, using \(s\log s-(s-1)>0\) for every \(s\ge2\). This conditional bound tends to zero on the high-probability pool event. The probability conclusion transfers to the actual valuations by total variation, with no entropy moment estimates needed here. On the restricted rectangle, the number of valid original representations therefore exceeds \(B\) with probability tending to one. In the original rectangle the limiting upper bound for the contrary event is at most \(1-e^{-s\eta}\); let \(\eta\downarrow0\). This proves divergence in probability, and completes the trichotomy.

## 6. A signed-column example with an explicit limiting law

For \(A=(1,-1)\), the observation is the rational ratio \(U_1/U_2\). Put \(G_H=\gcd(U_1,U_2)\) and \(W_{i,H}=U_i/H_i\). Ordered tuples on the same rational line are positive integer multiples of the primitive pair, so its fibre has size
\[
                  R(Y)=\left\lfloor
                      G_H/\max(W_{1,H},W_{2,H})\right\rfloor.
\]
In the limit the ratios become two independent uniforms and are independent of \(G\) with law \(\Pr(G=d)=1/(\zeta(2)d^2)\). This follows by the finite-prime argument of Section 3: each prime exponent in the gcd is the minimum of two independent geometrics, while a common prime above \(x\) has probability at most \(\sum_{p>x}p^{-2}\) uniformly in the rectangle. The continuous ratios assign zero mass to floor boundaries. For integers \(j\ge1\) the limiting tail is therefore
\[
 \Pr(R_\infty\ge j)=\frac1{\zeta(2)}
       \left(\sum_{d\ge j}\frac1{d^2}+\frac{j-1}{j^2}\right).
\]
Indeed for \(d\ge j\) the tail is automatic, and for \(d<j\) it occurs with conditional probability \((d/j)^2\). Subtracting consecutive tails gives
\[
       \Pr(R_\infty=j)=\frac{2j+1}{\zeta(2)\,j(j+1)^2}.
\]
In particular its singleton probability is \(3/(4\zeta(2))\). This illustration shows real finite ambiguity for distinct dependent columns, even though the exact output is a ratio and the heights can grow at unrelated rates.
