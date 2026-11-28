# Sharp local stability for sums of independent two-point increments

A factor can share its entire complex zero set with longer factors. Nonetheless the exact local conditioning of positive two-point convolution depends only on repeated identical factors, not on harmonic coincidences. This is proved by separating mixed moments using finitely many odd harmonics at each of finitely many real projections.

## 1. Model and results

A configuration \(\Theta\) in \(\mathbb R^d\) consists of a deterministic vector \(c\) and \(k\ge1\) pairs \((a_j,p_j)\) with \(a_j\ne0\) and \(0<p_j<1\). The observed law is the law \(\mu_\Theta\) of
\[
             X=c+\sum_{j=1}^{k} a_j B_j,
       \qquad B_j\ \text{independent},\quad \Pr(B_j=1)=p_j .
\]
One may replace \((a_j,p_j)\) by \((-a_j,1-p_j)\) and shift \(c\) by \(a_j\), without changing the law. Fix any reference \(\Theta_*\), and orient all its steps by one real vector \(b\) so that \(\langle b,a_j\rangle>0\). A sufficiently small neighborhood is represented by oriented steps in the same open halfspace. Factors are unordered; the deterministic vector in this oriented chart is well defined. Write
\[
 \operatorname{dist}(\Theta,\Theta')
   =\|c-c'\|+
     \min_{\pi\in S_k}\max_j
            \left(\|a_j-a'_{\pi(j)}\|+|p_j-p'_{\pi(j)}|\right).
\]
Let \(m\) be the maximum multiplicity of an identical pair \((a,p)\) at \(\Theta_*\); it is computed after orientation. All neighborhoods and constants below may depend on \(\Theta_*\).

**Theorem.** There is a neighborhood and a constant \(C\) such that every two configurations in that neighborhood satisfy
\[
 \operatorname{dist}(\Theta,\Theta')
          \le C W_1(\mu_\Theta,\mu_{\Theta'})^{1/m}.            \tag{1}
\]
The exponent is the largest possible for an estimate simultaneously comparing every two nearby configurations. If the comparison is instead always with the fixed reference \(\Theta_*\), the largest uniform exponent is \(1\) when \(m=1\) and \(1/2\) when \(m\ge2\).

The same statements hold if the right-hand error is the maximum difference of the ordinary joint moments of orders \(0\) through \(2^{k+1}-1\), instead of \(W_1\). In particular infinitesimal changes near the repeated-factor diagonal have a different sharp exponent from the stability of arbitrary pairs straddling that diagonal. There is no generic-position assumption on different steps; their subset sums may collide, they may be in the same direction and, at the reference, the roots of one entire factor may all be roots of another.

Here the neighborhood is in the oriented parameter chart, with fixed number of factors. There is no assertion of constants independent of the reference, a sample algorithm, a polynomial dependence on \(k\), or stability on a boundary where a step becomes zero or a probability tends to zero or one.

## 2. Fixed contours give Lipschitz root moments

Use \(r_j=\log((1-p_j)/p_j)\) in place of \(p_j\). On a small compact neighborhood these two coordinates are bi-Lipschitz. Fix a real projection \(u\) in an open neighborhood of \(b\), so all projections \(s_j=\langle u,a_j\rangle\) are positive in the chart. The complex Laplace transform of the projected law is
\[
  M_u(z)=\mathbb E e^{z\langle u,X\rangle}
        =e^{z\langle u,c\rangle}\prod_{j=1}^{k}(1-p_j+p_j e^{s_jz}).
\]
The \(j\)-th factor has simple zeros
\[
               R_j+\mathrm i\ell I_j,\qquad
          R_j=r_j/s_j,\quad I_j=\pi/s_j,\quad \ell\ {\rm odd}.   \tag{2}
\]
The integer \(\ell\) ranges over all positive and negative odd numbers. Each product zero has its full multiplicity.

A fixed circle disjoint from the reference zeros remains disjoint from zeros of all nearby configurations. For any nonnegative integer \(h\), the sum of the \(h\)-th powers of all zeros inside it, with multiplicities, is
\[
       \frac{1}{2\pi i}\int_{\rm circle} z^h\frac{M'_u(z)}{M_u(z)}\,dz .
                                                                    \tag{3}
\]
This is the argument principle. On a finite set of such circles, \(M_u\) has a uniform positive lower bound in modulus for a small enough neighborhood. On each circle both \(M_u\) and \(M'_u\) differ between two configurations by at most \(C W_1\). To see this, all laws are supported in a single bounded ball and the functions \(x\mapsto e^{z\langle u,x\rangle}\) and \(x\mapsto\langle u,x\rangle e^{z\langle u,x\rangle}\) have uniformly bounded Lipschitz constants there. Integrate the differences against any coupling and take the infimum. Thus the quantities (3) are Lipschitz functions of the observed law on these circles. This avoids moving between individual nearby roots of a multiple zero, an operation which would not be Lipschitz.

For the finite moment version let \(D=2^{k+1}\) and \(m_n=\int y^n\,d(\mu_\Theta^u-\mu_{\Theta'}^u)(y)\), where superscript \(u\) denotes projection. The union of the two projected supports contains \(N\le D\) distinct numbers \(y_j\) in a fixed bounded interval. The monic polynomial \(\prod_{j=1}^N (Y-y_j)\) shows that the sequence \(m_n\) satisfies a recurrence of order \(N\), with coefficients bounded uniformly in the neighborhood. All \(m_n\) with \(0\le n\le N-1\) are bounded by a constant times the moment error in the statement (by the multinomial formula). Induction in the recurrence gives \(|m_n|\le C_0 C_1^n\) times that error, with fixed \(C_0,C_1\) valid for all \(N\le D\); choose \(C_1\ge1\) larger than the maximum sum of absolute recurrence coefficients. The exponential series for \(M_u\) and its derivative then give the same Lipschitz bound in (3) on each bounded disk. This uses no lower bound on differences between support points. In the rest of the proof \(\varepsilon\) denotes either of these observation errors.

## 3. Unmixing superposed harmonic groups

Group the reference by its identical pairs \((a,r)\), and label the groups \(1,\ldots,g\). Let \(n_i\) be the size of group \(i\), so \(\max_i n_i=m\). Choose a projection \(u\) in the open orienting neighborhood that avoids the finitely many hyperplanes \(\langle u,a_i^*-a_j^*\rangle=0\) for different reference step vectors. Superscript \(*\) refers to the common reference parameter of a group. If two groups have the same projected reference step \(s_i^*=s_j^*\), they therefore have the same step vector and different \(R_i^*=r_i^*/s_i^*\). Such groups do not share zeros in (2) at the reference.

For a group \(i\), consider the positive reference zero \(R_i^*+\mathrm i\ell I_i^*\) with \(\ell>0\) odd. A zero from group \(j\) at the reference can coincide with it precisely if \(R_j^*=R_i^*\) and \(\ell\,s_j^*/s_i^*\) is an odd integer. Take sufficiently many distinct positive odd integers \(\ell\) such that the only such ratios are themselves positive odd integers. This is possible simultaneously for all groups: for each nonintegral rational ratio in lowest terms take its denominator; let \(Q\) be their product (or 1 if none), and choose \(\ell=1+2Qv\) for nonnegative integers \(v\). Then no nonintegral rational with those denominators gives an integer after multiplying by \(\ell\); an irrational ratio never gives one; even integral ratios never give odd integers. In particular every group \(j\ne i\) sharing these chosen zeros satisfies \(s_j^*>s_i^*\). This is true even if all of group \(i\)'s roots are obscured by longer factors.

Use a small circle centered at each selected reference zero, excluding other reference zeros and for all nearby configurations containing exactly the roots continuing the specified reference zeros. To justify this simultaneously, the selected circles form a finite set and (2) moves every bounded-index zero continuously; all other indices stay outside a common large bounded disk because the step projections have compact positive bounds in the chart. Different groups can share the same circle when their reference centers coincide; this does not affect the argument. Let \(J_i\) be the sharing groups (including \(i\)). Write \(q_{ji}=s_j^*/s_i^*\) for \(j\in J_i\), an odd integer. Then the quantity (3) for group \(i\)'s circle and index \(\ell\) is exactly
\[
 Z_{i,h}(\ell)=\sum_{j\in J_i}\ \sum_{a\ \text{in group }j}
                      (R_a+\mathrm i\ell q_{ji} I_a)^h .                \tag{4}
\]
Membership of factors in each group is unambiguous in a small enough chart because the distinct reference pairs have positive separation. The integers specifying the harmonic of each nearby factor in (4) are the reference integers \(q_{ji}\ell\), not ratios of its perturbed steps.

Equation (4) is a polynomial in \(\ell\) of degree at most \(h\). Taking \(H+1\) distinct chosen harmonics, for a fixed maximum order \(H\), gives all coefficients for every \(h\le H\) by a fixed Vandermonde inverse. Each coefficient difference between the two laws is \(O(\varepsilon)\), by (3). Dividing by the fixed nonzero scalar \(\mathrm i^\beta\binom{h}{\beta}\), the coefficient of \(\ell^\beta\) yields precisely
\[
             \sum_{j\in J_i} q_{ji}^{\,\beta}
                  \sum_{a\ \text{in group }j}R_a^{\,h-\beta}I_a^\beta .
                                                                    \tag{5}
\]
Processing in decreasing \(s_i^*\), subtract the already known longer groups' moments in (5). The coefficient for \(j=i\) is 1. Thus for every group and every \(\alpha+\beta\le H\), differences in
\[
                     \sum_{a\ \text{in group }i}R_a^\alpha I_a^\beta
                                                                    \tag{6}
\]
are \(O(\varepsilon)\), not a successive power of \(\varepsilon\). Tied values of \(s_i^*\) do not share a selected zero, so their order is immaterial. Harmonic interpolation and this triangular subtraction are the steps that remove the extra root multiplicity of unrelated factors.

## 4. Stable group moments in the physical coordinates

Take \(H=2k\). For each group the polynomial of its \(n_i\) numbers \(I_a\) has coefficients obtained from their power sums by Newton identities. Its constant term is bounded away from zero, because all \(I_a\) are positive and bounded below. In the quotient by that monic polynomial, \(I^{-1}\) is represented by a polynomial of degree at most \(n_i-1\) with coefficients rational in the original coefficients, and denominator a power of the nonzero constant term. This follows by solving the monic relation for the constant term after multiplying by \(I^{-1}\). Powers \(I^{-q}\) for \(q\le k\) are likewise represented after repeated multiplication and monic reduction, with coefficient differences \(O(\varepsilon)\). The coefficients and moment sums remain bounded in our fixed chart.

Since \(s_a=\pi/I_a\) and \(r_a=\pi R_a/I_a\), for \(\alpha+\beta\le k\) the sum of \(r_a^\alpha s_a^\beta\) is computed using \(R_a^\alpha I_a^{-(\alpha+\beta)}\), whose reduction uses (6) only through order \(\alpha+n_i-1\le2k-1\). All such sums therefore have differences \(O(\varepsilon)\).

Next take finitely many projections \(u\) of the above type, all in the same open orienting set. For each \(\beta\le k\) they can be chosen so that the evaluations at these projections determine every homogeneous polynomial of degree \(\beta\) in \(u\). Indeed a real polynomial vanishing on a nonempty open set is zero, so point evaluations on that set span the dual of this finite dimensional polynomial space; take finitely many and unite the choices for the degrees \(\beta\le k\). Deleting the prohibited hyperplanes still leaves an open set. Shrink the parameter neighborhood to work for this finite collection of projections and circles.

For a fixed group and \(\alpha+\beta\le k\), the sums \(\sum_a r_a^\alpha\langle u,a\rangle^\beta\) are evaluations of exactly such a polynomial. Its coefficients are the mixed moments in the real vector \(y_a=(r_a,a)\), up to fixed positive multinomial coefficients. Hence all group power sums of monomials in \(y_a\) through total degree \(k\), in the original coordinates, have differences \(O(\varepsilon)\). This simultaneous group separation does not require matching individual close roots between different projections.

## 5. From group moments to paired configurations

For any bounded list of \(n\) real vectors in dimension \(d+1\), the projection power sums through degree \(n\) give the elementary coefficients of the scalar polynomial of projected entries. If two lists in our bounded chart have mixed moment differences \(O(\varepsilon)\), the corresponding monic polynomials of all projections in any fixed finite set have coefficient differences \(O(\varepsilon)\), by Newton identities.

Here is a uniform way to pass back to vectors without assuming a separation among entries. Fix finitely many normalized moment-curve directions proportional to \((1,t,\ldots,t^d)\) for distinct real \(t\), with more than \(d\binom{2k}{2}\) choices. For any union of two lists of length at most \(k\), some direction has scalar product with each nonzero difference at least \(c_0\) times its norm in absolute value, where \(c_0>0\) is uniform. For existence each nonzero normalized difference rules out at most \(d\) exact zero evaluations. For uniformity, use compactness on tuples of at most \(\binom{2k}{2}\) unit vectors and the positive continuous function given by the maximum over directions of the minimum of the absolute evaluations. Padding a nonempty tuple if necessary is harmless; if there are no nonzero differences there is nothing to prove.

The elementary monic root matching estimate pairs the real roots of each projected pair of polynomials within \(O(\varepsilon^{1/n})\), including multiplicity. For completeness, work in a fixed bounded disk and take the union of radius \(r=C\varepsilon^{1/n}\) disks around the first roots. On its boundary their product has modulus at least \(r^n\), larger than the coefficient-error bound for the polynomials, if \(C\) is suitably large. Choose the radius within a factor of two if needed to avoid tangencies. By the argument principle each connected component contains the same number of roots of the two polynomials; its diameter is at most \(2nr\). These components include all roots of the second polynomial by that count. This proves the matching bound and also handles \(\varepsilon=0\) by coefficient equality. Constants for errors outside a fixed sufficiently small interval can be increased using the bounded chart.

Choose the direction with the guarantee in the preceding paragraph for each group. That scalar matching therefore gives a vector matching with maximum error \(O(\varepsilon^{1/n_i})\) in group \(i\). Combining the matches gives the \(O(\varepsilon^{1/m})\) bound in all factors, in \(r\) and hence in \(p\). The first moment of the observed law controls the deterministic translate: \(\mathbb E X=c+\sum p_j a_j\), and its difference is at most \(W_1\), or a constant times the joint moment error. Thus (1) follows.

If one configuration is the reference, every group is a repeated copy of its same \(y_i^*\). In a group of size at least two, the first and second mixed moment estimates give
\[
                    0\le\sum_{a\ \text{in group }i}\|y_a-y_i^*\|^2
                                      \le C\varepsilon .
\]
This yields the stronger \(O(\sqrt{\varepsilon})\) reference estimate for repeated groups; singleton groups have the \(O(\varepsilon)\) first-moment bound. The same deterministic translate argument applies, proving the asserted reference estimates.

## 6. Sharpness of the two different exponents

Take a group of maximum multiplicity \(m\) at the reference, hold its step \(a\) fixed, hold all other groups and \(c\) fixed, and vary just this group's probabilities. There exist two unequal real multisets \(t_1,\ldots,t_m\) and \(t'_1,\ldots,t'_m\) of bounded numbers whose first \(m-1\) elementary symmetric polynomials agree. For example start with any monic polynomial having \(m\) distinct real roots in \((-1,1)\). Add a small nonzero constant; each root still has a separate sign-change interval and hence all \(m\) roots remain real and distinct. Only the constant coefficient changes. This also works when \(m=1\).

Use \(p_j=p_*+\delta t_j\) and \(p'_j=p_*+\delta t'_j\), for \(\delta\downarrow0\). Their elementary symmetric polynomials up to degree \(m-1\) still agree by the affine substitution of the monic root polynomial; the last one differs by a nonzero constant times \(\delta^m\). The probability polynomial of the group, with one unit representing \(a\), is \(\prod_j(1+p_j(Y-1))\). Its difference between the lists is exactly a nonzero constant times \(\delta^m(Y-1)^m\). Consequently the group laws differ in total variation by \(O(\delta^m)\). Convolving the same other factors contracts total variation, and all laws are supported in a bounded common set, so \(W_1=O(\delta^m)\) as well and all the finitely many joint moments differ by \(O(\delta^m)\). The configuration distance is at least a fixed multiple of \(\delta\): the varied group lists are unequal with positive bottleneck matching distance before scaling, and matching across distinct reference groups cannot be optimal for small \(\delta\) since they have fixed positive separation. Hence no exponent greater than \(1/m\) works on the two-point modulus in any neighborhood.

For a fixed-reference comparison at \(m\ge2\), replace two copies of \(p_*\) by \(p_*+\delta,p_*-\delta\), leaving all else unchanged. The corresponding two-factor polynomial differs from the reference by \(-\delta^2(Y-1)^2\), so its observed error, including after convolution, is \(O(\delta^2)\) while the parameter change is \(\delta\). If \(m=1\), vary one probability by \(\delta\) to obtain error \(O(\delta)\) and parameter distance \(\delta\). Thus the reference exponents are also sharp. All sharpness arguments are within positive finite convolutions and remain valid even when the reference has coincident support sums.
