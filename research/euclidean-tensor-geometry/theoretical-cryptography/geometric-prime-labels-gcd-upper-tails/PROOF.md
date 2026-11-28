# Geometric prime labels in the upper tail of random polynomial gcds

## 1. Statement

Let \(F_i=(f_{i1},\ldots,f_{is_i})\) be finitely many nonempty lists of nonzero polynomials in \(\mathbb Z[x_1,\ldots,x_d]\), each with gcd a unit over \(\mathbb Q[\mathbf x]\). Fix positive integer weights \(w_i\). Let \(I_i=(F_i)\) over \(\mathbb Q\), and suppose \(I=\prod_i I_i^{w_i}\) is proper. At each prime \(p\) take independent Haar \(x_p\in\mathbb Z_p^d\), and set
\[
 k_p=\sum_iw_i\min_j v_p(f_{ij}(x_p)),\qquad X=\prod_p p^{k_p}.
\]
The common zero sets have measure zero. Good reductions of each \(V(I_i)\) have codimension at least two; hence \(\Pr(k_p>0)=O(p^{-2})\) off a finite set. In particular \(X\) is a positive integer almost surely. If \(I\) is the unit ideal instead, each \(I_i\) is the unit ideal; clearing denominators in a representation of 1 shows that the corresponding gcd always divides a fixed nonzero integer. That bounded case is excluded.

Choose a projective strict simple-normal-crossings principalization \(\pi:Y\to\mathbb A^d_{\mathbb Q}\), isomorphic outside \(V(I)\), with
\[
 I_i\mathcal O_Y=\mathcal O_Y(-\textstyle\sum_j N_{ij}E_j),\quad
 \pi^*(d\mathbf x)=\text{locally a unit times }\prod_j y_j^{a_j}\,d\mathbf y.
\]
Here \(E_j\) denotes an irreducible smooth divisor over \(\mathbb Q\), which may have several disjoint geometric components. We use the divisors of positive order \(m_j=\sum_i w_i N_{ij}\) and write \(\nu_j=a_j+1\). Each such divisor is exceptional, and \(a_j\ge1\). Put
\[
 \alpha=\min_j \frac{a_j}{m_j},\qquad J_*=\{j:a_j=\alpha m_j\},\qquad \delta=|J_*|.
\]
Use an integral model at every prime outside a fixed finite set \(S\), where the resolution, its divisors, and the stated identities have good reduction, and where the fields of constants below are unramified. For \(p\notin S\), label \(p\) by \(j\in J_*\) if the reduction of the lifted point is on \(E_j\) and on no other \(E_i\), and the order along \(E_j\) is exactly one. Give every other prime with \(k_p>0\) the residual label \(*\), including every such prime in \(S\). Primes with \(k_p=0\) have no label. Write \(C_j\) for the number of primes with label \(j\), \(B\) for the finite set with label \(*\), and \(R=|B|\). Thus \(\omega(X)=R+\sum_{j\in J_*}C_j\).

For a critical divisor \(E_j\), let \(K_j\) be the algebraic closure of \(\mathbb Q\) in its function field, a number field, and write \(\rho_j=\operatorname*{Res}_{s=1}\zeta_{K_j}(s)\). Use marks \(u=(u_*,(u_j)_{j\in J_*})\) and let \(u_{\ell(p)}=1\) when \(p\) is unlabelled. Define
\[
 M_p(s,u)=\mathbb E[p^{s k_p}u_{\ell(p)}],\quad
 \beta=\sum_{j\in J_*}u_j,\quad
 H(s,u)=\prod_p M_p(s,u)\prod_{j\in J_*}\zeta_{K_j,p}(\nu_j-m_js)^{-u_j},\quad
 A(u)=H(\alpha,u)\prod_{j\in J_*}(\rho_j/m_j)^{u_j}.
\]
In the product for \(H\), the inner factors over \(j\) are taken at the same \(p\). The local zeta factors are over rational primes; their powers are defined by the convergent local Euler logarithms.

**Theorem.** The product defining \(H\) converges normally in a fixed open strip containing \(\Re s=\alpha\), locally uniformly in \(u\), after the finitely many factors at \(S\) are separated. The infinite good-prime product converges absolutely there. We have \(A(\mathbf1)>0\). Uniformly on a sufficiently small closed complex polydisc about \(\mathbf1\), as real \(T\to\infty\),
\[
 \mathbb E[u_*^R\textstyle\prod_j u_j^{C_j};X>T]
 =\frac{A(u)}{\alpha\,\Gamma(\beta)}\,T^{-\alpha}(\log T)^{\beta-1}
     (1+O(1/\log T)).                                            \tag{1}
\]
In particular the unmarked tail has exponent \(\alpha\) and logarithmic power \(\delta-1\). The conditional generating function is
\[
 \mathbb E[u_*^R\textstyle\prod_j u_j^{C_j}\mid X>T]
 =(\log T)^{\beta-\delta}\frac{A(u)\Gamma(\delta)}
          {A(\mathbf1)\Gamma(\beta)}(1+O(1/\log T)).              \tag{2}
\]
The exponent \(\alpha\) is the canonical threshold of \(I\) on \(\mathbb A^d\), not its log canonical threshold. The number \(\delta\) is the number of Galois orbits of exceptional geometric divisorial valuations attaining that threshold.

Define the local tilted probability \(\widetilde\mu_p(dx)=p^{\alpha k_p(x)}\mu_p(dx)/M_p(\alpha,\mathbf1)\), and \(r_p=\widetilde\mu_p(\ell(p)=*)\). Then \(\sum_p r_p<\infty\). Given \(X>T\), the entire residual set \(B\) converges in total variation on the countable space of finite prime sets to a random set with independent inclusion probabilities \(r_p\). For every fixed finite set of primes, the corresponding local points \(x_p\) converge in total variation to their independent tilted laws. With \(\lambda=\log\log T\), the vector \(((C_j-\lambda)/\sqrt{\lambda})_j\) and the overshoot \(\log(X/T)\) tend jointly to independent standard normals and an exponential of rate \(\alpha\). They are independent in the limit of the tilted local profile (in its product topology) and the associated residual set, whose own dependence is retained. The full local profile convergence is weak, not in total variation. The centering of \(\omega(X)\) is consequently \(\delta\lambda\), with scale \(\sqrt{\delta\lambda}\).

This is first a theorem for the profinite law. Its corresponding box interpretation takes the parameter box to infinity at each fixed \(T\) before letting \(T\) tend to infinity. It gives no error uniform in a growing box threshold.

## 2. Birational data and local integrals

Principalize the product of the ideals by smooth centers over its support. The individual factors become invertible as well: in a local domain with a nonzero product ideal generated by \(g\), a representation of \(g\) as a sum of products yields one summand whose quotient by \(g\) is a unit. Its factors generate the respective ideals locally, since replacing a factor with any other member still gives an element divisible by \(g\). This identifies the simultaneous orders used above. Principalization is an isomorphism off the support, which has codimension at least two. Positive-order divisors are exceptional over the smooth base, with positive discrepancies. At \(t=\alpha\), the \(\mathbb Q\)-divisor \(K_{Y/\mathbb A^d}-t\sum_jm_jE_j\) is effective. Any divisorial valuation over the base not represented by a divisor on this smooth \(Y_{\overline{\mathbb Q}}\) appears on a further smooth model with strictly positive discrepancy over \(Y_{\overline{\mathbb Q}}\); pulling back the effective divisor adds a nonnegative contribution. Therefore it cannot give equality at \(t=\alpha\). For \(t>\alpha\) a critical divisor already gives a negative coefficient on \(Y\). This proves the two intrinsic assertions. It does not assert that the chosen finite-prime marking convention is intrinsic.

For \(p\notin S\), extend the model and all identities over \(\mathbb Z_p\). Off null sets, the lift exists over \(\mathbb Z_p\) by projectivity and the isomorphism on the open locus. Write \(E_J^\circ\) for the locus on just the divisors indexed by \(J\). At each of its \(\mathbb F_p\)-points, étale coordinates on the residue ball put precisely those divisors on coordinate hyperplanes. A given vector \(n_j\ge1\) of transverse orders thus has original Haar mass
\[
 B_{J,p}\prod_{j\in J}p^{-\nu_j n_j},\qquad
 B_{J,p}=\#E_J^\circ(\mathbb F_p)\,p^{-(d-|J|)}(1-p^{-1})^{|J|}.  \tag{3}
\]
Indeed, each nontransverse coordinate contributes \(p^{-1}\), each transverse coordinate of order exactly \(n\) contributes \((1-p^{-1})p^{-n}\), and the Jacobian adds \(\prod p^{-a_j n_j}\). These residue-ball masses are summed over all reduction points. The weight is \(k_p=\sum_{j\in J}m_j n_j\). Within each normalized pulled-back list at least one polynomial is a unit, so this formula applies to the minimum of the original evaluations. Empty strata contribute zero and \(J=\varnothing\) gives \(k_p=0\).

At bad primes the pulled-back integrability still holds. The preimage of the compact \(\mathbb Z_p^d\) in \(Y(\mathbb Q_p)\) is compact (use a projective embedding over the base). Cover by finitely many sufficiently small analytic coordinate polydiscs with the divisors passing through their centers cut out by coordinate equations. Nonvanishing factors of the Jacobian and of the norm of each generator list have constant valuation after shrinking. Pullback over the open isomorphism and absolute integration reduce to finitely many bounds by constants times products of geometric series of ratio \(p^{-(\nu_j-m_j\Re s)}\). In particular all the local expectations are holomorphic and bounded uniformly in \(\Im s\) for \(\Re s\) in a fixed neighborhood of \(\alpha\). All marks at a bad prime are bounded scalars, used only when \(k_p>0\). This argument also works with an arbitrary bounded measurable local multiplier, at a good or bad prime.

Choose \(\epsilon>0\) small enough that at \(\Re s\le\alpha+\epsilon\) the exponents \(\nu_j-m_j\Re s\) all exceed \(7/8\), and those for noncritical \(j\) exceed \(1\) by a fixed positive margin. All \(B_{J,p}\) are \(O(1)\) by finite-type point-count bounds in dimension \(d-|J|\). Multistratum terms and single-stratum orders \(\ge2\) in (3) contribute \(O(p^{-7/4})\) after tilting by \(p^{\Re s\, k_p}\). Single-stratum first orders at noncritical \(j\) contribute \(O(p^{-1-\eta})\) for some \(\eta>0\). In the mass at \(k_p=0\) one can replace \(\Pr(k_p=0)\) by 1 with error \(O(p^{-2})\).

The geometric components of \(E_j\) are permuted transitively by Galois; their stabilizer field is \(K_j\). In good reduction, the number \(n_j(p)\) of components fixed by Frobenius equals the number of degree-one primes over \(p\) in \(K_j\). The components are disjoint, and the removed intersections with other divisors have lower dimension. The Lang–Weil estimate and the lower-dimensional bound give
\[
 B_{\{j\},p}=n_j(p)+O(p^{-1/2}).
\]
Consequently, for bounded complex marks and uniformly in \(\Im s\),
\[
 M_p(s,u)=1+\sum_{j\in J_*}u_j n_j(p)p^{-\nu_j+m_js}+O(p^{-1-\eta}) .      \tag{4}
\]
Here and below \(\eta\) may be reduced. The contribution of the residual event itself is \(O(p^{-1-\eta})\) at \(s=\alpha\), not just after subtracting any other term. This proves \(\sum_p r_p<\infty\) since \(M_p(\alpha,\mathbf1)\ge1\).

## 3. Euler cancellation and passage from a summatory law to a tail

For fixed \(\Re s<\alpha\), independence gives
\[
 M(s,u)=\mathbb E[X^s u_*^R\textstyle\prod_j u_j^{C_j}]=\prod_p M_p(s,u).
\]
For justification with complex marks, dominate their moduli by one fixed real number \(U\ge1\) and use (3)–(4) at that real mark. The expected product of the local increments in absolute value converges: for each good \(p\) the mean of \(\left|p^{s k_p}u_{\ell(p)}-1\right|\) is bounded by the sum of the tilted nonzero-event mass times \(U\) and the original nonzero-event mass, summable at each fixed \(\Re s<\alpha\). This gives \(L^1\) convergence of the partial products, for example by telescoping and independence.

In the strip through \(\alpha\), the degree-one term in each local Dedekind Euler factor matches the corresponding summand of (4). Every other Euler term (residue degree at least two or a higher power) is \(O(p^{-7/4})\) there. Thus \(H\) has factors \(1+O(p^{-1-\eta})\) away from \(S\); the bounds are uniform on bounded sets of marks and in vertical strips with real part in this neighborhood. Local logs of the zeta factors exist because their arguments have positive real part and their local factors are products of \((1-p^{-fs})^{-1}\). Local \(M_p\)'s need not be nonzero for complex parameters; the Euler correction is a product, not a global logarithm of those \(M_p\)'s. At \(s=\alpha,u=\mathbf 1\) all factors are positive, so \(A(\mathbf 1)>0\). On the original half-plane we have
\[
 M(s,u)=H(s,u)\prod_{j\in J_*}\zeta_{K_j}(\nu_j-m_js)^{u_j}.              \tag{5}
\]

Set \(b_n(u)=n^{\alpha+1}\mathbb E[u_*^R\prod_j u_j^{C_j};X=n]\). For \(\Re z>1\) its Dirichlet series is \(M(\alpha+1-z,u)\), and
\[
 M(\alpha+1-z,u)=\zeta(z)^\beta G(z,u),\qquad
 G(z,u)=H(\alpha+1-z,u)
 \prod_{j\in J_*}\left(\frac{\zeta_{K_j}(1+m_j(z-1))}{\zeta(z)}\right)^{u_j}.
                                                                    \tag{6}
\]
The ratio in each factor has a removable singularity at \(z=1\), with value \(\rho_j/m_j\), so \(G(1,u)=A(u)\).

We give the analytic hypotheses for the general-sequence Selberg–Delange theorem explicitly. The fixed-field classical zero-free regions, with a smaller constant excluding any exceptional real zero, imply that every ratio in (6) is holomorphic and zero-free on a simply connected open region containing
\[
 \Re z\ge1-\frac{c_0}{1+\log^+|\Im z|}.
\]
Choose \(c_0\) small enough for all the affine arguments in (6) and the Euler correction. The logarithms of the ratios are the analytic continuations of their logarithms from real \(z>1\). On this region \(G(z,u)\ll (1+|\Im z|)^{1/2}\) uniformly in any one fixed bounded polydisc of marks. Here is a standard way to check the bound for complex powers. Each fixed-field zeta function has \(\log \zeta_K(\sigma+it)=o(\log|t|)\) on a sufficiently thin such region at large \(|t|\), using its Euler branch. To see this, in a classical zero-free region of width \(c/\log |t|\) use a disc of radius \(c/(4\log |t|)\) about \(1+c/(16\log |t|)+it\). Its logarithm at the center is bounded by \(\log\zeta_K(1+c/(16\log|t|))=O(\log\log|t|)\) in modulus, using absolute convergence. The real part of the log on the larger disc is at most \(\varepsilon\log|t|+O_\varepsilon(1)\) for every fixed \(\varepsilon>0\), by fixed-field convexity there (apply the functional equation and the convexity principle on a fixed strip straddling 1 with boundary at \(1+\varepsilon'\) and \( -\varepsilon'\), then take \(\varepsilon'\) small). Borel–Carathéodory on the concentric half-radius disc gives the stated \(o(\log|t|)\) on a thinner region up to the center abscissa. To its right the absolute Euler bound works directly. The same holds for \(\zeta(z)\), and hence for the ratio logarithms, with \(\Im(1+m_j(z-1))=m_j\Im z\). On bounded heights use holomorphy of the ratios near \(z=1\), compactness on a bounded horizontal interval and absolute Euler bounds further right. The correction \(H\) is bounded by (4) and the local integral bounds, also arbitrarily far to the right in \(z\) where \(\Re(\alpha+1-z)\) decreases. This proves the required bound.

Although the coefficients need not be multiplicative or nonnegative, \(|b_n(u)|\le b_n(U,\ldots,U)\) with \(U>1\) fixed bounding the marks. This is an admissible nonnegative majorant: the reasoning for (6) applies to it, with exponent \(\delta U\) and the same kind of region and growth. Tenenbaum's general-sequence Selberg–Delange theorem (type \(\mathcal T(\beta,\delta U;c_0,\epsilon_0,M)\), take \(\epsilon_0=1/2\)) therefore gives
\[
 S_u(x):=\sum_{n\le x}b_n(u)
 =x(\log x)^{\beta-1}
       \left(\frac{A(u)}{\Gamma(\beta)}+O(1/\log x)\right).             \tag{7}
\]
The constants are uniform on a fixed small polydisc of marks, because the exponents, analytic region, bound and majorant are uniform. We use the leading coefficient \(G(1,u)/\Gamma(\beta)\) of this theorem, not a formula requiring multiplicativity. In particular it permits the possibility of primes forced by all local values, so that \(b_1(\mathbf1)=0\).

Partial summation gives the exact tail as
\[
 -T^{-\alpha-1} S_u(T)+(\alpha+1)\int_T^\infty S_u(x)x^{-\alpha-2}\,dx.
\]
The boundary term at infinity vanishes since \(\alpha>0\). In the main integral substitute \(x=Te^y\): uniformly for \(\beta\) in the stated compact set,
\[
 \int_T^\infty x^{-\alpha-1}(\log x)^{\beta-1}dx
 =T^{-\alpha}(\log T)^{\beta-1}
       \bigl(\alpha^{-1}+O(1/\log T)\bigr).
\]
For this estimate, bound the variation of \((1+y/\log T)^{\beta-1}\) using its derivative and a fixed polynomial in \(y\) against \(e^{-\alpha y}\). The remainder integral in (7) is bounded in the same way using \(\Re\beta\). The resulting main coefficient is \(((\alpha+1)/\alpha-1)A(u)/\Gamma(\beta)\). Shrink the polydisc so that \(A(u)/\Gamma(\beta)\ne0\) to get the relative error in (1). Dividing by its unmarked case gives (2).

## 4. Conditional local laws, residual primes, and overshoot

There are two useful variations of the proof. First fix a finite set \(P\) of primes and insert a multiplier \(g(x_P)\) of modulus at most 1, not necessarily continuous or factorizable. Replace the product of local \(M_p\)'s at \(P\) by the integral with multiplier \(g\) and weight \(\prod_{p\in P}p^{s k_p}u_{\ell(p)}\). The holomorphy and bounds remain uniform in all such \(g\), by absolute domination, and the same coefficient majorant works. Equations (6)–(7) and partial summation give the main term with the modified \(A_g(u)\) and an **absolute** error \(O(T^{-\alpha}(\log T)^{\Re\beta-2})\), without requiring that \(A_g\) be nonzero. At all marks equal to 1,
\[
 \frac{A_g(\mathbf1)}{A(\mathbf1)}
       =\int g\,d\bigotimes_{p\in P}\widetilde\mu_p.                   \tag{8}
\]
The uniformity in \(g\) gives the asserted total variation local convergence. It also shows that any fixed cylinder may be carried along in the limiting normal law.

Second, give the residual mark only to \(p>P_0\), for a fixed cutoff \(P_0\), keeping the critical marks unchanged. This has the same proof because (4) is unchanged except for its absolutely summable error. When all critical marks are one, the limit generating function for this residual count is \(\prod_{p>P_0}(1+(u_*-1)r_p)\): the zeta normalizations and gamma factor cancel, and each local numerator differs from the denominator precisely by the residual term. This product converges normally near \(u_*=1\). By local uniformity and a Cauchy derivative, the conditional expected count of residual primes beyond \(P_0\) tends to \(\sum_{p>P_0}r_p\). This tends to zero with \(P_0\), hence the residual set can be truncated with arbitrarily small conditional error in probability. The limiting independent tilted product also has finite residual set almost surely. Combining (8) for truncations with this control proves total variation convergence of the whole residual set, and its stated Bernoulli representation.

For clarity, in (2) put \(u_j=\exp(it_j/\sqrt{\lambda})\), \(u_*=1\), and multiply by \(\exp(-i\sqrt{\lambda}\sum_jt_j)\). Expanding \((\beta-\delta)\lambda\) gives \(-\sum_jt_j^2/2\) in the limit after this centering. With the multiplier \(g\), the same limit acquires the factor (8), by continuity of its coefficient at \(\mathbf1\). Replacing the tail threshold in the numerator by \(Te^y\) for fixed \(y\ge0\), but keeping the conditioning denominator at \(T\), multiplies this limit by \(e^{-\alpha y}\); \(\log\log(Te^y)-\lambda=o(1)\). These joint characteristic functions with overshoot half-line tests identify the joint independent Gaussian and exponential limits and their independence of each fixed cylinder. Tightness follows from the corresponding marginal limits. The tail control of the residual set lets one combine these tests with any residual-set event by finite truncation. Equivalently the full local profile can carry its product topology: it is compact and fixed finite cylinders determine weak limits there. In fact the whole-profile measures are mutually singular for every \(T\): by (4) and the local normalization, \(\widetilde\mu_p(\ell=j)=n_j(p)/p+O(p^{-1-\eta})\). For each \(j\), \(\sum_p n_j(p)/p=\infty\), since \(\log\zeta_{K_j}(z)=\sum_p n_j(p)p^{-z}+O(1)\) as real \(z\downarrow1\). The second Borel–Cantelli lemma gives infinitely many primes of each critical label under the tilted product, whereas under the original law conditioned on any \(X>T\) there are only finitely many. The residual set is that of the tilted profile, not an independent copy of it. Finally \(R\) is tight, proving the claim for \(\omega(X)\).

For an integer box \([1,H]^d\), a finite set of local points converges in law to product Haar by the Chinese remainder theorem. Its valuations and labels are locally constant outside the common zero set: there the lifted point is continuous by the open isomorphism, and reduction and finite orders are locally constant. For each group one can find two coprime nonzero integral linear combinations of its polynomials: start from any nonconstant member and choose the second combination to avoid the finitely many proper coefficient subspaces where it is divisible by one of the first member's irreducible factors; a constant member is easier. Poonen's large-prime lemma applies to each pair, bounding the iterated \(\lim_{P_0\to\infty}\limsup_{H\to\infty}\) probability of any missing prime, and the Haar truncation has the same vanishing limit by \(O(p^{-2})\). Thus the distribution of the discrete data \((X,(C_j),B)\) in boxes tends to the profinite law, with the same finite local cylinder interpretation for continuity sets. The exceptional integer tuples where a group vanishes identically have density zero. For fixed \(T\) of positive limiting tail probability the conditioning commutes with this convergence, and only then is \(T\) sent to infinity. This gives a statement about sequential probability laws, not convergence of unbounded box moments.

## 5. Two explicit panels

**Unequal orders with two equally critical labels.** Take the gcds of two and of three separate coordinates, with weights \(1,2\). Write \(X=A B^2\), where \(A,B\) are the respective gcds (the symbol \(B\) is local to this panel). The blow-ups of the two coordinate centers in their separate factors give \((a_j,m_j)=(1,1),(2,2)\). Direct local calculation:
\[
 M_p(s,\mathbf1)=\frac{(1-p^{-2})(1-p^{-3})}
                    {(1-p^{s-2})(1-p^{2s-3})}.
\]
In (1) \(\alpha=1,\delta=2\) and \(A(\mathbf1)=1/(2\zeta(2)\zeta(3))\); the factor of \(1/2\) is the second divisor's \(1/m_j\). Indeed the exact mass at \(n\) is \(\sum_{b^2\mid n}b/(\zeta(2)\zeta(3)n^2)\), and its numerator has summatory law \(\sum_{b\le\sqrt{x}}b\lfloor x/b^2\rfloor=\tfrac12x\log x+O(x)\). Under the local tilt, the two transverse orders are independent geometrics with parameter \(t=1/p\) (mass \((1-t)t^a\) for \(a\ge0\)). The labels are \((1,0),(0,1)\) in order space, and hence \(r_p=3t^2-2t^3\).

**One nonsplit critical divisor.** Take \(X=\gcd(y,x^2+1)\). The center given by \(y=x^2+1=0\) is smooth over \(\mathbb Q\); blow it up to get \(\alpha=1,\delta=1,K_j=\mathbb Q(i)\). Mark 2 bad. For odd split primes, the probability of order at least \(a\ge1\) is \(2p^{-2a}\); for inert primes it is zero. At 2 the order is exactly 1 with probability \(1/4\), and otherwise 0. The correction factors at \((s,u)=(1,\mathbf1)\) are, with \(t=1/p\),
\[
 H_p(1,\mathbf1)=
 \begin{cases}
  1-3t^2+2t^3& p\equiv1\bmod4,\\
  1-t^2& p\equiv3\bmod4,\\
  5/8& p=2.
 \end{cases}
\]
Here the residue \(\rho_j=\pi/4\) comes from \(\zeta_{\mathbb Q(i)}(s)=\zeta(s)L(s,\chi_{-4})\). The residual probabilities are \(2t^2(1+t)/(1+2t)\), 0, and \(2/5\), respectively. This illustrates why the number of rational-orbit labels, not the number of geometric components, determines the logarithmic power.
