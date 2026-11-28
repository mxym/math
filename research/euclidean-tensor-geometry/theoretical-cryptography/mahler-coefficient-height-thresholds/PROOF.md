# A Mahler lower bound for integer coefficient height

For a polynomial with integer coefficients, how small can the largest coefficient of a nonzero integer multiple be? The classical upper bound is the integer part of the Mahler measure. This note gives a lower bound controlled by the smaller of the strict inside and strict outside root counts, rather than by the (unrestricted) degree of the multiple.

## 1. Height and radial lower bound

Write \(H(F)=\max_j|[X^j]F|\), and, for \(0\ne Q\in\mathbb Z[X]\), put
\[
 \mu_\infty(Q)=\min_{0\ne A\in\mathbb Z[X]} H(QA).
\]
The minimum exists: the set is nonempty and consists of positive integers. For \(F=a\prod_j(X-\alpha_j)\ne0\) put
\[
 M(F)=|a|\prod_j\max(1,|\alpha_j|).
\]
This is the multiplicative, not logarithmic, Mahler measure. Remove any power of \(X\) from \(Q\), which changes neither invariant. In the rest of the note, \(Q\) denotes this normalized polynomial; thus \(Q(0)\ne0\). Define \(Q^*(X)=X^{\deg Q}Q(1/X)\). Let \(s_-\) and \(s_+\) be the numbers of roots of normalized \(Q\) of modulus strictly less than or strictly greater than one, with multiplicity, and set \(s=\min(s_-,s_+)\). Unit-circle roots are not counted in either number. Constants are allowed, with both counts zero.

**Theorem.** Define \(\gamma_0=1\), and
\(\gamma_t=(t^t/(t+1)^{t+1})^{1/2}\) for \(t\ge1\). Then
\[
 M(Q)\gamma_s
 \ \le\
 \sup_{0<r<1}(1-r^2)^{1/2}
          \max\{M(Q(rX)),\,M(Q^*(rX))\}
 \ \le\ \mu_\infty(Q)
 \ \le\ \lfloor M(Q)\rfloor .
 \tag{1}
\]
The last inequality is classical (Pathiaux and Mignotte; see UPSTREAM). No degree bound on \(A\) is imposed.

**Proof of the lower bounds.** Fix any nonzero \(A\in\mathbb Z[X]\). Removing its initial power of \(X\) leaves \(H(QA)\) unchanged, so take \(A(0)\ne0\) and put \(F=QA\). For \(0<r<1\), Jensen's formula and the geometric-to-quadratic mean inequality give \(M(F(rX))\le\|F(rX)\|_2\), where the right hand side is the coefficient Euclidean norm by Parseval. In detail, the geometric mean of \(|F(re^{i\theta})|\) is \(M(F(rX))\) and its quadratic mean is \((\sum_j |[X^j]F|^2 r^{2j})^{1/2}\); the finitely many possible zeros on the circle cause only integrable logarithmic singularities. Hence
\[
 |A(0)|\,M(Q(rX))
   \le M(A(rX))M(Q(rX))
   =M(F(rX))
   \le H(F)(1-r^2)^{-1/2}.
 \tag{2}
\]
Here the first inequality is the constant-term bound for Mahler measure; \(|A(0)|\ge1\) is where integer multipliers matter. The same inequality for \(Q^*A^*\) supplies the reversed estimate, since \(F^*=Q^*A^*\) and \(H(F^*)=H(F)\). Reversal permutes the normalized root moduli by inversion and \(M(Q^*)=M(Q)\); this also follows from their equal absolute values on the unit circle.

Writing \(q_0=Q(0)\), the root formula gives
\[
 M(Q(rX))=|q_0|\prod_j\max(1,r/|\alpha_j|)
              \ \ge\ r^{s_-}M(Q).
 \tag{3}
\]
Indeed each strict interior root contributes at least \(r/|\alpha_j|\), while every other root contributes one. The reversed estimate gives \(r^{s_+}M(Q)\) in the same way. The maximum over the two directions is therefore at least \(r^s M(Q)\). For \(s>0\) the optimum of \((1-r^2)r^{2s}\) occurs at \(r^2=s/(s+1)\); for \(s=0\) the supremum is the limit as \(r\downarrow0\). Now take the minimum over \(A\). This proves the two lower inequalities in (1).

For example, if \(s=0\), (1) gives \(\mu_\infty(Q)=M(Q)\) exactly. In fact \(M(Q)\) is then either the absolute leading or the absolute constant coefficient, as seen directly from the root formula. Thus the exact case includes all products of a nonzero integer, a monomial and cyclotomic factors, and more generally all polynomials with the nonzero roots on just one closed side of the unit circle.

The radial bound can improve the root-count bound. For
\[
 Q=(10X-1)(X-10)(100X-99)(99X-100)
\]
one has \(M(Q)=10^6\), \(s=2\), and \(Q^*=Q\). At \(r=1/\sqrt2\) only the root \(1/10\) contributes to the root product in (3), giving the radial bound \(495000\), strictly above \(10^6\sqrt{4/27}\). For rational-split input the square of the optimal radial bound can be computed exactly from the root moduli: in \(z=r^2\) it is a continuous piecewise function \(c(1-z)z^k\) with rational \(c\), with breakpoints at the squared interior moduli and with only the possible critical point \(z=k/(k+1)\) on each interval. This is a computation of the bound, not of the integer minimum.

## 2. Powers and sharp order of the universal loss

For any integer \(n\ge1\), \(M(Q^n)=M(Q)^n\) and \(s(Q^n)=ns\) by multiplicativity and root counting. Since \((t/(t+1))^t\ge e^{-1}\) for \(t\ge1\), (1) implies
\[
 \frac{M(Q)^n}{\sqrt{e(ns+1)}}\le \mu_\infty(Q^n)\le M(Q)^n .
\]
Consequently
\[
 \lim_{n\to\infty}\mu_\infty(Q^n)^{1/n}=M(Q),\qquad
 0\le\log M(Q)-\frac{\log\mu_\infty(Q^n)}n
       \le\frac{1+\log(ns+1)}{2n}.
 \tag{4}
\]
For \(s=0\) the two logarithms are equal already at every \(n\). For fixed \(Q\) with \(s>0\), this is an exponential-rate statement, not an asymptotic equivalent for \(\mu_\infty(Q^n)\).

The loss of order \(1/\sqrt{s+1}\) in a bound uniform in \(Q\) cannot be replaced by a larger order as \(s\to\infty\). For a witness use the Rudin–Shapiro polynomials, defined by \(P_0=R_0=1\) and
\[
 P_{k+1}=P_k+X^{2^k}R_k,\qquad
 R_{k+1}=P_k-X^{2^k}R_k .
\]
For \(d=2^k-1\) these have degree \(d\) and all coefficients in \(\{-1,1\}\), by disjoint supports in the recurrence. In particular \(\mu_\infty(P_k)=1\). Erdélyi's theorem gives \(M(P_k)\sim\sqrt{2(d+1)/e}\). Write \(s_k=s(P_k)\). Our lower bound gives \(s_k+1\ge M(P_k)^2/e\), and also \(s_k\le d/2\) by definition. Thus \(s_k+1\asymp d+1\) and
\[
 \frac{\mu_\infty(P_k)}{M(P_k)}\asymp(s_k+1)^{-1/2}.
\]
In particular no function of \(s\) growing without bound relative to \((s+1)^{-1/2}\) as \(s\to\infty\) can replace the factor in a bound for every \(Q\). This does not identify the best constant or show sharpness of the correction in (4) for powers of any single fixed \(Q\).

## 3. Representation consequence and limits

Let integer coefficient vectors of arbitrary finite degree be observed by their residue modulo \(Q\), meaning that two polynomials have the same observation precisely when their difference is an integer polynomial multiple of \(Q\). On digit alphabets \(\{0,\dots,H\}\) coefficient-wise, \(H<\mu_\infty(Q)\) is sufficient for injectivity. It is also necessary for this full unrestricted-degree class: split any minimum-height multiple into its positive and negative coefficient parts, both admissible for \(H\ge\mu_\infty(Q)\). The new lower estimate therefore certifies uniqueness whenever the difference height is strictly below the radial lower bound. In particular observing modulo \(Q^n\) has an exact height threshold whose exponential growth rate is \(M(Q)\). Additional structural constraints or a degree cap can rule out the minimum-height witness, so this necessity does not apply to arbitrary subclasses.

There is no claim of an efficient procedure to compute \(\mu_\infty\), find an attaining multiple, invert an observation, or solve an unrelated arithmetic problem. The arguments apply equally to repeated roots, roots on the unit circle, nonprimitive polynomials and constants. The zero polynomial is excluded.
