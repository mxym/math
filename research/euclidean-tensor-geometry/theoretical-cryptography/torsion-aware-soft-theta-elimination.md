# Torsion-aware Gaussian elimination with local charge interfaces

## 1. Statement

Consider a fully supplied centered form
\[
        Q(x)=\sum_{j=1}^m a_j\ell_j(x)^2\succ0,\qquad x\in\mathbb R^n,
\]
with rational \(a_j\ge0\) and integer linear forms \(\ell_j\). The target is the known forward normalizer \(Z=\sum_{x\in\mathbb Z^n}e^{-Q(x)}\) to relative error \(2^{-P}\). A tree decomposition of the primal graph of the row scopes is supplied, of fixed width \(w\). Nothing here estimates an unknown parameter or concerns input samples.

Choose a supplied threshold \(K\ge1\). Let \(M\) have the \(s\) strong rows whose weights are at least \(1/K\), and let \(Q_w\) be the precision of the remaining rows. Write \(W=\operatorname{im}_{\mathbb R}M\), \(r=\dim W\), and \(L=M\mathbb Z^n\). The following quantities describe a feasible chart.

1. There is a supplied integer basis \(U\) of \(\ker M\cap\mathbb Z^n\) such that
   \[
              U^{\mathsf T}Q_w U\preceq [128(P+n+20)]^{-1} I .
   \]
   This condition is vacuous for a zero-dimensional kernel.
2. The form \(f(y)=\min_{Mx=y}x^{\mathsf T}Q_wx\) on \(W\) obeys \(f(y)\le A\|y\|^2\), with supplied \(A\ge1\).
3. A supplied full-row-rank integer normal matrix \(F\) with \(\ker_{\mathbb R}F=W\) has every row of norm at most \(B\), for \(B\ge1\). The empty matrix is allowed for \(W=\mathbb R^s\).

We will use one more arithmetic parameter, the size of a **local charge interface**, not the total torsion. Compute (or accept and verify supplied) Smith form with multipliers \(D=S M T\), \(D_{ii}=d_i>0\) for \(i\le r\), and define
\[
       G=\prod_{i=1}^r\mathbb Z/d_i,\qquad
       q(y)=((Sy)_i\bmod d_i)_{1\le i\le r}.
 \tag{1}
\]
Attach one residual leaf for each strong row to a bag containing its primal scope. For the arithmetic-width statement take a supplied degree-three refinement of the resulting decomposition (duplicated bags are allowed), and root it by subdividing an edge when needed; the residual leaves remain marked. In a general non-full real image the charge extension and its width may depend on the chosen Smith multipliers. For an edge separating residual indices \(E,E^c\), put
\[
    J_E=\langle q(e_j):j\in E\rangle\subseteq G,\qquad
    \Gamma=\max\left(1,\ \max_{\text{edges}}|J_E\cap J_{E^c}|\right).
 \tag{2}
\]

**Theorem.** Under the three chart conditions, \(Z\) is computable by a deterministic algorithm in bit time polynomial in the original/supplied binary data, \(P\), and the **numerical** values \(K,A,B,\Gamma\), with the exponent depending on \(w\). The algorithm does not enumerate \(G\) or the saturated residual lattice. All chart hypotheses and the arithmetic-width certificate can be checked using rational matrix operations and integer normal forms.

**Consequence (bounded minors).** If the integer row matrix of all \(\ell_j\) has every absolute square subdeterminant at most a supplied \(\Delta\ge1\), \(Z\) is computable in time polynomial in the binary input, \(P,\Delta\), with exponent depending on \(w\), at arbitrary positive binary scales of the weights. This is a promise on minors; no algorithm for finding the maximum subdeterminant is claimed. It strictly includes non-saturated images, and specializes to the previous TU theorem. The chart theorem also gives examples with exponentially large total torsion and small local charge interfaces.

## 2. Integer fibers and why the Smith charge is exact

\(\ker M\cap\mathbb Z^n\) is a primitive lattice in its real span. The given kernel basis can be checked by a rank/equation test and the Smith invariant-factor test for primitivity. The positivity of \(U^{\mathsf T}Q_wU\) on this kernel follows from positivity of \(Q\). The form \(f\) is quadratic: for \(y\) parameterized by any independent column chart \(M_J u\), use the coordinate lift \(x_J=u\) and minimize over the real span of \(U\). The resulting symmetric matrix is a rational Schur complement, and the asserted bound is a rational PSD comparison with \(A\,M_J^{\mathsf T}M_J\). This checks condition 2 without an orthonormal basis for \(W\).

For \(y\in W\cap\mathbb Z^s\), the Smith rows \(r+1,\ldots,s\) of \(Sy\) vanish. The other coordinates are unconstrained integers on the saturated lattice, and on \(L\) they must be multiples of the corresponding \(d_i\). Hence
\[
                1_L(y)=1_{\{q(y)=0\}}\quad(y\in W\cap\mathbb Z^s).
 \tag{3}
\]
One can compute \(q(y)\) on **all integer** \(y\) by (1); outside \(W\) it need not be a feasibility test on its own. Its point is the additive representation \(q(y)=\sum_j y_j q(e_j)\) with one local contribution per row.

For each \(y\in L\), use any integer lift \(x_0\) and write the fiber \(x_0+U\mathbb Z^{n-r}\). Completing the square gives \(f(y)\) plus a shifted theta in kernel coordinates with precision \(Q_0=U^{\mathsf T}Q_wU\). By Poisson summation, uniformly in the shift the latter is within relative \(2^{-P-24}\) of
\[
       C_0=\pi^{(n-r)/2}/\sqrt{\det Q_0}
\]
(\(C_0=1\) for empty kernel). Indeed the relative error is bounded by the product one-dimensional Gaussian sum at parameter \(\pi^2\,128(P+n+20)\) in dimension \(n-r\), minus 1; elementary geometric tails give the claimed bound. Thus \(Z/C_0\) is, within that relative error, the countable sum of \(e^{-\sum_{\mathrm{strong}}a_j y_j^2-f(y)}\) over \(y\in L\). This sum is at least one. Truncate to \(\|y\|_\infty\le R\), choosing integer \(R\) polynomial in \(K,s,P\): the tail is bounded by \(e^{-R^2/(2K)}(1+\sqrt{2\pi K})^s\), so can be made less than \(2^{-P-24}\).

Finally, if \(y\in\mathbb Z^s\setminus W\), an integer component of \(Fy\) has absolute value at least one, so \(\operatorname{dist}(y,W)\ge1/B\). This part of the argument is separate from the finite torsion constraint (3).

## 3. Soft nodes with a finite-state charge constraint

For rational \(b>0\), define
\[
 f_b(y)=\min_{x\in\mathbb R^n}\{x^{\mathsf T}Q_w x+b\|Mx-y\|^2\}.
\]
The required soft node, using the fixed residual box, is
\[
 H_b=\sum_{y:\|y\|_\infty\le R,\ q(y)=0}
                    e^{-\sum_j a_j y_j^2-f_b(y)} .
 \tag{4}
\]
The weights in \(y\) refer to the strong rows. The normalization of the Gaussian integral with
\(Q_b=Q_w+bM^{\mathsf T}M\succ0\) is independent of \(y\). In the hypergraph for this integral the \(j\)-th strong row contributes a Gaussian term \(e^{-b\ell_j(x)^2}\), a finite weight \(e^{-(a_j+b)y_j^2}\), and the cross exponential \(e^{2b y_j\ell_j(x)}\). The residual variable \(y_j\) lies in the attached leaf bag together with the scope of \(\ell_j\), adding at most one to the width. The common Gaussian parts of all messages depend only on continuous variables, not on discrete states or on charges.

Use the shared formal parameter on all cross exponentials as in [strong-component elimination, §§3–4](multiscale-sparse-gaussian-elimination.md) and [the TU soft-node proof, §3](unimodular-soft-theta-extrapolation.md). At one fixed \(y\), after normalizing and integrating the full continuous variables, the resulting entire factor is \(e^{t^2 u_b(y)}\), with
\[
    u_b(y)=b^2y^{\mathsf T}M Q_b^{-1}M^{\mathsf T}y
            =b\|y\|^2-f_b(y)\in[0,b s R^2].
 \tag{5}
\]
A common Taylor cutoff in the formal degree \(\operatorname{poly}(b,s,R,L_0)\) suffices for absolute error \(2^{-L_0}\) at each soft node; here \(b,R\) count as numerical bounds. The finite factors are rounded to dyadics with polynomially many bits. After integration every full original term is at most one and the finite factors have magnitude at most one. A uniform polynomial precision bound for their rounding follows just as without a charge constraint, since each assignment's integrated Taylor polynomial is nonnegative and bounded by \(e^{b sR^2}\); there are at most \((2R+1)^s\) assignments. Intermediate coefficients are rational Gaussian moments and polynomial factors tabulated on live finite variables, with polynomial degree and bit lengths as in the cited mixed elimination.

Here is the additional exact state rule. Every partial subtree message with residual leaves \(E\) also records their total charge
\(\sum_{j\in E} y_j q(e_j)\). Only states in \(J_E\cap J_{E^c}\) need be stored because final charge must be zero. The same feasible-state argument as in [finite abelian ternary interfaces, §2](finite-abelian-ternary-interfaces.md) applies: if a parent charge is feasible, a child term contributing to it is feasible in its own cut group, because the other child and a representative of the outside subgroup can realize the required negative charge. A residual leaf inserts its one charge before eliminating \(y_j\). A binary join adds the subgroup states of its children and sums over at most \(\Gamma^2\) child state pairs, pruning to the allowed parent states. On continuous variable elimination the extra state is only a table index: the Gaussian Schur operator and its scalar factor are identical at each state. The same holds at joins. Thus the mixed polynomial algorithm remains valid with the charge index. At the root use charge zero. This argument operates on the exact truncated polynomial and uses distributivity, not a statistical independence assumption among residual coordinates.
 
The groups \(J_E\) and their intersections have polynomial-bit presentations by Smith and Hermite computations in the known invariant factors of \(G\). Only the intersections, of size at most \(\Gamma\), are enumerated. Each may be listed by cyclic coordinates and mapped to the common \(G\) coordinates using the normal-form data. Standard bag duplication gives a binary traversal without increasing primal width; the arithmetic-width assertion is relative to the actual trivalent tree in (2), not to arbitrary regroupings of leaves after its certification. This proves the desired soft-node evaluation in bit time polynomial in the data, \(L_0,b,R,\Gamma\).

A simpler alternative when the full group \(G\) is small is to use
\(1_{\{q(y)=0\}}=|G|^{-1}\sum_{\chi\in\widehat G}\prod_j\chi(y_jq(e_j))\),
so each character contributes only local finite weights. The charge-state approach avoids the \(|G|\) cost. In particular, in (4) a dense, arbitrarily chosen matrix describing \(q\) does not induce new edges between all primal variables.

## 4. Real feasibility and high-precision extrapolation

Write \(f(y)=\langle y,H_W y\rangle\) on \(W\), with \(0\preceq H_W\preceq A I\). For \(y\in W\), completion of the square on \(W\) gives
\[
                 f_b(y)=\langle y,H_W(I+H_W/b)^{-1}y\rangle .
\]
For \(y\notin W\), \(f_b(y)\ge b/B^2\) simply by the real distance bound, whether or not it passes the torsion test. Therefore the discrepancy between (4) and its sum restricted to integer \(y\in L\) is at most \((2R+1)^s e^{-b/B^2}\).

Define the analytic feasible-only sum
\[
 \mathcal F(h)=\sum_{\substack{y\in L\\\|y\|_\infty\le R}}
           \exp\{-\sum_j a_j y_j^2-\langle y,H_W(I+hH_W)^{-1}y\rangle\}.
\]
On \(|h|\le \rho=1/(2(A+1))\) the resolvent norm bound gives \(|\mathcal F(h)|\le2^Q\), for example with \(Q=\lceil s\log_2(2R+1)\rceil+\lceil4AsR^2\rceil\). The sum we need is \(\mathcal F(0)\). Choose \(D=Q+P+24\) (when needed use \(D\ge1\)), and
\[
 \eta=\min\!\left\{\rho/16,\,[64B^2(Q+P+4D+24)]^{-1}\right\},
       \qquad h_j=\eta(1+j/D)\quad(0\le j\le D).
\]
These are positive rational nodes. Their reciprocals \(b_j=1/h_j\) are polynomial numerically in the stated parameters. Replace \(\mathcal F(h_j)\) by the corresponding soft node at \(b_j\), evaluated to \(2^{-(P+4D+24)}\) absolute error. The discarded off-\(W\) error has the same bound by the choice of \(\eta\). The sum of absolute Lagrange coefficients at zero is at most \((4e)^D<2^{4D}\), from the equal-spaced formula; the analytic remainder on the circle \(|h|=\rho\) is at most \(2^Q(2\eta/(\rho-2\eta))^{D+1}<2^{-P-24}\). The resulting relative error is well within \(2^{-P}\) when combined with the truncation, Poisson and \(C_0\) rounding errors, since the true finite sum includes the zero term. There is no precision-sized numerical penalty. This completes the chart theorem.

## 5. Bounded minors yield a chart, including non-saturated images

Let \(M_0\) be the full row matrix, and assume every absolute square minor is at most \(\Delta\). Choose
\[
 K=128(m+1)(n+1)^5(\Delta+1)^4(P+n+20).
\]
Remove zero-weight or zero rows. One has \(\|Q_w\|_{\rm op}\le mn\Delta^2/K\), by the entry bound on each weak row. Take any invertible pivot \(r\times r\) minor \(C=M_{I,J}\), and put \(c=|\det C|\le\Delta\). For \(r=0\) take \(U=I\), with no strong coordinates; the estimates below have their empty conventions.

On the free coordinates \(z\) outside \(J\), the integer kernel is exactly the lift of the integer lattice
\[
             \{z\in\mathbb Z^{n-r}: C^{-1}M_{I,J^c}z\in\mathbb Z^r\}.
\]
This lattice contains \(c\mathbb Z^{n-r}\). Its column HNF basis has entries bounded by \(c\): the pivot in each row divides \(c\) (consider \(c e_i\) with trailing coefficients zero in the upper triangular basis), and the residues are smaller than those pivots. Lift it as a basis \(U\) by the pivot solve. By Cramer's rule \(|(C^{-1}M_{I,J^c})_{ij}|\le \Delta/c\), so every lifted entry is bounded by \(n\Delta\), and \(\|U\|_{\rm op}\le n^2\Delta\). The kernel covariance condition follows from the displayed \(K\). The real coordinate lift \(x_J=C^{-1}y_I\), others zero, has norm at most \(n\Delta\|y\|\) by inverse cofactors and \(c\ge1\). Hence \(A=1\) is a sufficient bound for \(f\). Each dependent row gives the real constraint \(c y_j-c M_{j,J}C^{-1}y_I=0\) with integer coefficients of magnitude at most \(\Delta\) by replaced-row minors. These rows give \(F\) and \(B=(n+1)\Delta\). All are computable with rational and integer normal forms.

Projection onto \(I\) is injective on \(W\); the projected image lattice of \(M\) contains \(C\mathbb Z^r\), of index \(c\) in \(\mathbb Z^r\). Thus the index of the image in its saturation is at most \(c\). By Smith form this index is \(|G|\), and \(\Gamma\le|G|\le\Delta\) on any chosen refined tree. The promised polynomial complexity follows. For example \(x+y\) and \(x-y\) together have primitive individual rows but give an index-two residual image; omitting (3) would already give a wrong sum in that example.

Total torsion is not the required bound. With \(N\) disjoint strong pairs \(x_i+y_i,\ x_i-y_i\), the image has index \(2^N\), and in the natural Smith quotient each pair's two residuals carry the same one-bit charge in the \(i\)-th factor. Arrange the two residual leaves of each pair in one attached two-leaf branch off a chain, so a cut splits at most one bit pair; then \(\Gamma\le2\). The groups of different pairs are independent. Weak rows can couple adjacent pairs without changing the torsion system and while retaining bounded primal width. Here the strong matrix is invertible, so the broad-kernel condition is vacuous; \(B=1\) is vacuous and \(\|M^{-1}\|=1/\sqrt2\), so the real-fiber bound holds whenever the weak operator norm is, say, at most 1. This yields genuine non-TU examples at arbitrary strong scales without paying for the global index.

Small charge width alone does not rescue the high-precision hardness class. One can even arrange \(\Gamma=1\) for the entire positive-weight input in the [constant-width hardness construction](constant-width-theta-precision-hardness.md). Replace its weak part by
\[
      (2n+1)z^2+\sum_i\bigl[(2x_i-z)^2+x_i^2+(x_i-z)^2\bigr],
\]
and use \(H=4n+1\), \(K_{\rm pen}=H+1\) in its shell proof (where \(K_{\rm pen}\) is the strong penalty weight, not the chart threshold). For \(z=0\) the energy is even after enforcing all penalty rows; for \(z=\pm1\) each item contributes at least two with equality precisely at \(x_i\in\{0,z\}\). Larger \(|z|\) are excluded. The width, coefficient bound and exact two-to-one shell reduction are unchanged. The rows now include \(z\) and each \(x_i\), together with the triangular recurrence rows having diagonal 1 on the auxiliary variables; those rows form a unit full-column minor. With chart threshold \(K=1\) all positive rows are strong, the Smith torsion is trivial, the real kernel is zero, and \(f=0\).

There is a concrete obstruction in the remaining chart condition for this family: any integer relation among the residual-coordinate rows with nonzero coefficient on the final row \(s_n-r_{\ell_T}\) has a coefficient of absolute value at least \(2^{\ell_i-1}\) for each item's first digit row. In fact the coefficients on the prefix-sum rows propagate backward with the same absolute value as that final coefficient. Cancelling \(u_{i,\ell_i}\) passes this value to the last item-digit row; cancellation of each earlier digit variable then doubles it, since it only occurs in its own digit row and the next one. A full family of normals must contain such a relation, since there is a unit full-column minor among the other rows. Thus the bound \(B\) can be exponentially large in the digit length even when the charge interface is trivial. This separates the real normal certificate from the finite-carry condition without a complexity hypothesis.

## 6. Attribution and exact checks

This extends the [TU extrapolation method](unimodular-soft-theta-extrapolation.md) and combines it with the interface idea in [finite abelian ternary interfaces](finite-abelian-ternary-interfaces.md). The mixed Taylor machinery and analytic bias removal are reused, not counted as new ingredients. The extra step is to retain non-saturated arithmetic exactly using the charge constraint while conditioning on broad real fibers and small separation parameters, with only the local charge interface paid for. [Barvinok, *Computing the Theta Series*, §5](https://www.theoryofcomputing.org/articles/v022a009/) also uses a soft Gaussian penalty on a subspace in different spectral/approximation regimes. [Düzlü–Gargava–Tairi](https://opencryptology.org/2026/2180) relate image index and kernel smoothing in theta-integral estimates; the present statement instead conditions on a given deterministic form and gives a finite-state numerical evaluation method. Smith/Hermite computation with transformations is [Kannan–Bachem](https://doi.org/10.1137/0208040).

Run the companion Python 3 verifier with SymPy for exact generated Smith/chart checks, independent polynomial charge-message checks, and the pair example with total index \(2^{40}\). No real parameter inference, sampler or system-specific claim is made.
