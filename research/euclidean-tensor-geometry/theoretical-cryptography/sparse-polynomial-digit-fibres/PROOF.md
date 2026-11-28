# Lattice fibres of sparse polynomial digits

## 1. A local theorem for polynomial weights

Fix integers \(d,s,R\ge1\). For each \(r=1,\dots,R\) let \(\mathcal D_r\) be a nonempty finite digit set with a distinguished digit \(0_r\), and choose vectors \(v_{r,a,k}\in\mathbb Z^d\) for \(a\in\mathcal D_r\) and \(0\le k<s\), with \(v_{r,0_r,k}=0\). Put
\[
  W_{r,j}(a)=\sum_{k=0}^{s-1}\binom jk v_{r,a,k},\qquad
  \Lambda=\sum_{r,a,k}\mathbb Z v_{r,a,k}.
\]
Assume \(\Lambda\) has rank \(d\). At horizon \(n\) include \(N_r(n)=\lambda_r n+O(1)\) independent positions of type \(r\), indexed by a consecutive integer window starting at \(\mu_r n+O(1)\), where \(\lambda_r>0\). We also allow these endpoints to vary with \(n\) in compact ranges with all window lengths \(\lambda_r\) bounded below away from zero. The set of all sums of one \(W_{r,j}(a)\) per position is the exact observation set \(\mathcal S_n\). There are no restrictions on the digit choices between positions.

Let \(F^k\) be the rational span of all \(v_{r,a,\ell}\) with \(\ell\ge k\), and fix a rational basis \(S\) adapted to this descending filtration. Basis columns for grade \(k\) can be selected from the degree-\(k\) vectors independent modulo \(F^{k+1}\). Write \(d_k=\dim F^k/F^{k+1}\), \(q=\sum_k(k+1)d_k\). Let \(\Delta_t\) act by \(t^{k+1}\) on grade \(k\) and \(\Lambda_S=S^{-1}\Lambda\). Put \(\Theta_n=\sqrt n\,\Delta_{1/n}\).

**Local theorem.** Let the digits of these positions be independent, not necessarily identically distributed, every digit having probability at least \(\eta_n/|\mathcal D_r|\). Fix \(\kappa=1/(4(s+1))\) and suppose \(n^{-\kappa}\le\eta_n\le1\). Let \(Z_n=\sum W_{r,j}(a)\), and \(C_n\) be the covariance of \(\Theta_n S^{-1}Z_n\). If \(x=\mathbb E Z_n\in\Lambda\), then uniformly over all such distributions and lattice means,
\[
 \Pr(Z_n=x)
   =\frac{\operatorname{covol}(\Lambda_S)n^{-q+d/2}}
           {(2\pi)^{d/2}\sqrt{\det C_n}}\,(1+o(1)).              \tag{1}
\]
In particular if \(P_n=\operatorname{conv}(\mathcal S_n)\) and \(z_n\) is its sum of uniform digit means, then for all sufficiently large \(n\),
\[
  \Lambda\cap\big((1-n^{-\kappa})P_n+n^{-\kappa}z_n\big)
                      \ \subseteq\ \mathcal S_n
                      \ \subseteq\ \Lambda\cap P_n .            \tag{2}
\]
There is no rich-cube assumption. In particular a single binary digit at each position may generate a full moment lattice through its polynomial weights.

For clarity, the affine version allows arbitrary baseline polynomial vectors instead of zero for the distinguished digit: subtract the familiar sum of those baselines, then use (1)–(2) on the translated lattice. Formula (1) is a statement at an exact lattice mean, not a continuum density approximation used as a substitute for support.

## 2. Characteristic functions and the exact Fourier lattice

Every \(v_{r,a,k}\) is an integer combination of the values of that family at any \(s\) consecutive positions. In fact the shifted binomial basis obtained there from forward differences and the original basis are related by an integer unitriangular change of basis, even with a negative shift. Thus the lattice of all digit differences is exactly \(\Lambda\) for large \(n\). We use its dual \(\Lambda^\vee\) with the convention \(e^{2\pi i\langle \xi,w\rangle}\).

For a frequency \(\xi\), write the nonnegative modular deviation sum
\[
 E_n(\xi)=\sum_{r,a}\sum_{j\text{ in its window}}
                     \|\langle\xi,W_{r,j}(a)\rangle\|_{\mathbb R/\mathbb Z}^2 .
\]
There is a constant \(c>0\) independent of the allowed digit probabilities such that
\[
               \big|\mathbb E e^{2\pi i\langle\xi,Z_n\rangle}\big|
                                      \le e^{-c\eta_n E_n(\xi)}.             \tag{3}
\]
For one position the difference of 1 and the squared modulus is a sum of \(2p_a p_b(1-\cos(2\pi\langle\xi,W(a)-W(b)\rangle))\) over unordered digit pairs. A most-probable digit has \(p_b\ge1/|\mathcal D_r|\). Keep just pairs incident to that digit to get a lower bound of order \(\eta_n\) times the sum of squared modular distances from its phase. The modular triangle inequality compares the sum of squares from the distinguished zero phase to this latter sum, with constant depending only on \(|\mathcal D_r|\). Use \(1-\cos(2\pi t)\gg\|t\|_{\mathbb R/\mathbb Z}^2\) and multiply the position bounds. This proves the single power of \(\eta_n\) in (3).

We next prove that \(E_n(\xi)\le A\eta_n^{-1}\log n\), for any fixed \(A>0\), forces a unique small neighborhood of the dual lattice. For each fixed pair \(r,a\), set \(p(j)=\langle \xi,W_{r,j}(a)\rangle\), a real polynomial of degree \(<s\), and abbreviate \(E=E_n(\xi)\). There are at most \(O(E)\) indices with modular distance at least \(2^{-s-2}\). The remaining consecutive runs contain one of length \(L\gg n/(1+E)\), since \(N_r(n)\asymp n\) and \(E=o(n)\). On this run the nearest integers \(m_j\) satisfy \(\Delta^s m_j=0\): the corresponding difference of \(p\) is zero, and the magnitudes of the modular errors give a strict bound less than one, while the difference is an integer. Hence \(m_j\) on the whole run agree with a polynomial \(q_{r,a}(j)\) of degree \(<s\) with integer binomial-basis coefficients. For example take its integer forward differences at the beginning of the run; the shifted binomial polynomials have integer-coefficient expansions in the original binomial basis. This integer-valued polynomial is defined at all integer indices.

Write the error polynomial \(p-q_{r,a}\) in monomials of the run-scaled coordinate \((j-j_0)/L\). The discrete Gram matrix of these finitely many monomials, normalized by \(L\), converges to their invertible integral Gram matrix on \([0,1]\). Thus the norm of its coefficient vector is \(O(\sqrt{E/L})\), since the error is the nearest-integer difference on the run. For all \(j\) in its window the resulting absolute error is
\[
     O\big(\sqrt{E/L}(1+n/L)^{s-1}\big)
                      =O\big((1+E)^s/\sqrt n\big)=o(1).
\]
The last equality is uniform when \(E\le A n^\kappa\log n\). Hence \(q_{r,a}(j)\) is in fact the nearest integer everywhere on this position range, not just on the original run. Applying the same polynomial norm argument on the full range, now with basis \(n^{-k}\binom jk\) whose Gram limit on \([\mu_r,\mu_r+\lambda_r]\) is again invertible, proves that the binomial coefficients obey
\[
       |\langle\xi,v_{r,a,k}\rangle-b_{r,a,k}|
                  \le C n^{-k-1/2}\sqrt E ,
                 \qquad b_{r,a,k}\in\mathbb Z.                 \tag{4}
\]

These integer vectors of coefficients must glue to one dual lattice character. Enumerate the finitely many generator vectors of \(\Lambda\); the kernel of the map from their free integer group to \(\Lambda\) is a finitely generated integer module. For each fixed generator of these relations, its pairing with the \(b_{r,a,k}\) is an integer of magnitude \(o(1)\) by (4), since the true real pairings satisfy the relation. It is therefore zero. The \(b_{r,a,k}\) define an integer linear functional on \(\Lambda\), represented by some \(\xi_0\in\Lambda^\vee\). Every column of an adapted basis in grade \(k\) is a fixed rational combination of coefficient vectors of degrees at least \(k\). Thus (4) gives
\[
 \big\|\Theta_n^{-1}S^\top(\xi-\xi_0)\big\|
                             \le C\sqrt E
                             \le C_A\eta_n^{-1/2}\sqrt{\log n}.              \tag{5}
\]
Here the equality of the grading exponent on a basis column of degree \(k\) is crucial. The neighborhood shrinks to zero in ordinary frequency coordinates, so distinct dual lattice translates are disjoint for all sufficiently large \(n\).

## 3. Gaussian inversion and exact support

For \(t\) in a bounded interval, the grade-\(k\) leading term of \(n\Delta_{1/n}S^{-1}W_{r,j}(a)\), with \(t=j/n\), is the projection of \(v_{r,a,k}\) to grade \(k\) times \(t^k/k!\). All the earlier terms on that grade are \(O(1/n)\) uniformly. Denote the combined vector polynomial by \(\varphi_{r,a}(t)\). Its difference from the finite normalized vector is \(O(1/n)\).

These projections give a strictly positive definite integrated Gram matrix:
\[
    \sum_{r,a}\int_{\mu_r}^{\mu_r+\lambda_r}
                 \langle\theta,\varphi_{r,a}(t)\rangle^2\,dt>0
                           \quad\text{if }\theta\ne0.
\]
If the integral were zero, each polynomial in \(t\) would vanish; its degree-\(k\) coefficients would make \(\theta\) orthogonal to all the spanning grade-\(k\) projections, for all \(k\). Uniform Riemann-sum convergence then gives uniform lower and upper bounds for the corresponding finite Gram matrices. The Gram bounds are uniform for the specified compact endpoint ranges, because their integral matrices are continuous and strictly positive definite throughout. The same most-probable-digit pair argument as for (3), now for ordinary real squares of linear functionals, gives
\[
                            c\eta_n I_d\ \preceq C_n\ \preceq C I_d .        \tag{6}
\]
The upper bound follows directly from the uniform boundedness of the normalized per-step terms.

Integrate on one fundamental dual torus, centered so the only sufficiently small representative of the dual lattice is zero. Near zero use coordinates \(u=\Theta_n^{-1}S^\top\xi\), so that \(\xi^\top(Z_n-x)=u^\top\Theta_n S^{-1}(Z_n-x)\). On a ball \(\|u\|\le C_A\eta_n^{-1/2}\sqrt{\log n}\) the individual centered scaled summands have norm \(O(n^{-1/2})\). Taylor expansion of their logarithmic characteristic functions, summing \(O(n)\) third-order errors, gives
\[
 \mathbb E e^{2\pi i\langle \xi,Z_n-x\rangle}
        =e^{-2\pi^2u^\top C_n u}
          \big(1+O(n^{-1/2}\eta_n^{-3/2}(\log n)^{3/2})\big) .             \tag{7}
\]
Here \(x\) is the exact mean, cancelling the linear part throughout; the error factor is complex but uniformly \(o(1)\). The log expansion is taken at the branch near 1 using the vanishing size of every scaled summand in this ball. Coordinates and the displayed estimate are also valid if we enlarge \(C_A\) by another fixed constant.

Outside that ball (5) implies \(E_n(\xi)>A\eta_n^{-1}\log n\). Equation (3) bounds the raw-frequency contribution there by \(O(n^{-cA})\) times a fixed-domain measure. Choose \(A\) so this is \(o(n^{-q+d/2})\). By (6), choose the radius constant also large enough that the Gaussian tail outside the scaled ball is \(o(1)\) relative to the full Gaussian integral, uniformly in \(C_n\). For instance the rescaling by \(C_n^{1/2}\) takes this tail inside the tail of a fixed standard Gaussian beyond a radius \(c'\sqrt{\log n}\). Thus the integral in (7), including its small relative error, has the full Gaussian value. Fourier inversion of a probability on \(\Lambda\) uses a multiplier \(\operatorname{covol}\Lambda\) with Lebesgue measure on a dual cell; the change \(\xi=S^{-\top}\Theta_n u\) gives the multiplier \(\operatorname{covol}(\Lambda_S)n^{-q+d/2}\). The Gaussian integral is \((2\pi)^{-d/2}/\sqrt{\det C_n}\). This proves (1). The formula is unchanged if there are repeated weight vectors among different digits, because their marked digit probabilities still sum correctly.

For (2), every point of \(P_n\) is a sum of individual digit-convex-hull points: convex hull commutes with a finite Minkowski sum. Choose independent digit distributions with this prescribed mean. Then mix the uniform digit distribution in at every position with probability \(n^{-\kappa}\). Any chosen lattice point of the inner copy is now the exact mean, and (1) makes its point probability positive for all sufficiently large \(n\), uniformly. This proves genuine lattice attainment, without additional assumptions about suitable bounded corrections at individual positions.

## 4. Sizes of exact fibres in the interior

The same result gives a uniform count rather than only support when the mean stays in a fixed bulk. In the normalized coordinates \(\widehat x=\Delta_{1/n}S^{-1}x\), define
\[
 b_{r,j,a}=n\Delta_{1/n}S^{-1}W_{r,j}(a),\qquad
 {\cal F}_n(\theta)=\frac1n\sum_{r,j}
                    \log\!\left(\sum_{a\in\mathcal D_r}
                                   e^{\langle\theta,b_{r,j,a}\rangle}\right).
\]
The sum here counts all digit labels, including possible equal-vector labels. For any fixed \(0<\varepsilon<1\), let \(x\in\Lambda\cap((1-\varepsilon)P_n+\varepsilon z_n)\). There is a unique \(\theta=\theta_n(\widehat x)\) satisfying \(\nabla{\cal F}_n(\theta)=\widehat x\) and these \(\theta\)'s have a uniform norm bound. The exact number \(N_n(x)\) of digit words observing \(x\) is
\[
 N_n(x)=
 \frac{\operatorname{covol}(\Lambda_S)n^{-q+d/2}}
                {(2\pi)^{d/2}\sqrt{\det\nabla^2{\cal F}_n(\theta)}}
 e^{\,n({\cal F}_n(\theta)-\langle\theta,\widehat x\rangle)}
       (1+o(1)),                                                \tag{8}
\]
uniformly in the stated fixed bulk.

To prove the assertions, the support of the normalized convex body \(\Delta_{1/n}S^{-1}P_n\) is the Riemann sum of the supports of the sets spanned by \(\varphi_{r,a}(t)\). It converges with \(O(1/n)\) uniform error in unit directions to the sum of their support integrals; this follows from the uniform expansions and from bounded piecewise-polynomial, hence Lipschitz, support integrands. Its normalized uniform mean is likewise within \(O(1/n)\) of the integrated uniform mean. For any unit direction, the support gap from the limiting mean is the integral of nonnegative functions (maximum of the digit values minus their mean). If that gap is zero, all digit values in that direction agree for every time in each interval. They are then all zero by the distinguished digit, contradicting the positive Gram matrix in Section 3. By continuity, the support gap is uniformly positive. These statements are uniform in the compact endpoints allowed earlier; in particular the finite normalized uniform means have a uniformly positive support gap.

It follows that \({\cal F}_n(\theta)-\langle\theta,\widehat x\rangle\) is at least \(c\varepsilon\|\theta\|\): log-sum-exp is at least the maximum, and the bulk contraction gives the support gap on every ray. Its value at \(\theta=0\) is uniformly bounded. Thus it has a minimizer on a uniformly bounded ball. Strict convexity follows because the Hessian is a sum of positive-probability digit covariances, positive definite by the full lattice span. The minimizer is unique and solves the stated gradient equation. Assign digit probabilities at each position proportional to \(e^{\langle\theta,b_{r,j,a}\rangle}\); they are uniformly bounded below because the per-step vectors and \(\theta\) are bounded. The exact mean is \(x\), and the covariance \(C_n\) of Section 3 is \(\nabla^2{\cal F}_n(\theta)\). Every word with that mean has probability \(e^{n(\langle\theta,\widehat x\rangle-{\cal F}_n(\theta))}\). Apply (1) to get (8). This step uses the usual product exponential tilt; the polynomial-weight part of the argument is the arithmetic localization of all contributing frequencies.

## 5. Exact split memory for one quasi-unipotent matrix and thin digits

Let \(A\in\mathrm{GL}_D(\mathbb Z)\) be fixed, with every eigenvalue a root of unity, and let \(\mathcal D\subset\mathbb Z^D\) be any fixed nonempty finite digit alphabet. A word acts from zero by the deterministic update \(x\mapsto A x+a\), \(a\in\mathcal D\). Accept at the end if a fixed rational \(Lx=0\). Put
\[
 \Lambda_A=\sum_{j\ge0} A^j\operatorname{span}_{\mathbb Z}(\mathcal D-\mathcal D),
 \qquad
 c_t=\sum_{j=0}^{t-1} A^j a_0,\quad a_0\in\mathcal D .
\]
Assume \(\Lambda_A\) has full rank in \(\mathbb Q^D\); the initial digit differences themselves need not have full rank. Cayley–Hamilton over integers and unimodularity show \(\Lambda_A\) is \(A\)-invariant and \(A^{-1}\)-invariant, with powers \(0,\ldots,D-1\) already generating. So this lattice and each membership condition below can be computed by elementary integer linear algebra.

Fix \(\nu\) such that \(B=A^\nu=I+N\) is unipotent, and let \(N^s=0\). In the observed rational space \({\cal V}=L(\mathbb Q^D)\) set
\[
 {\cal F}_L^k=L(N^k\mathbb Q^D),\qquad
 \Lambda_L=L\Lambda_A,\qquad
 q_L=\sum_k(k+1)\dim({\cal F}_L^k/{\cal F}_L^{k+1}).
\]
Assume \(L\ne0\), since \(L=0\) gives only one state. Choose any rational coordinates \(S_L\) adapted to the observed filtration and the corresponding dilations \(\Delta_t^L\); the notation \(S_L^{-1}\) means the inverse on the image space. The plotted bodies below are in these adapted output coordinates. For \(0\le r<\nu\) and \(a\in\mathcal D\), let the grade-\(k\) coordinate of the vector polynomial \(\varphi^L_{r,a}(t)\) be
\[
   \frac{t^k}{k!}\cdot
            \big(\text{grade-}k\text{ coordinate of }
                       S_L^{-1}L N^k A^r a\big).
\]
For \(0\le u<v\) let \({\cal K}_{u,v}\) be the compact convex body with support function
\[
              h_{{\cal K}_{u,v}}(\xi)
                =\sum_{r=0}^{\nu-1}\int_{u/\nu}^{v/\nu}
                      \max_{a\in\mathcal D}
                         \langle\xi,\varphi^L_{r,a}(t)\rangle\,dt .
\]
Equivalently this body is the convex endpoint set from choosing a point of the digit convex hull at each time and each residue; the support function definition avoids any continuity requirement on those choices.

Let \(M_{n,m}(L)\) count the number of distinct length-\(m\) acceptance functions after a prefix of length \(n\). If \(Lc_{n+m}\notin\Lambda_L\), then
\[
                                M_{n,m}(L)=1                 \tag{9}
\]
exactly, all prefixes rejecting. If \(Lc_{n+m}\in\Lambda_L\), and \(\tau=m/n\) lies in a fixed compact subset of \((0,\infty)\), then
\[
  M_{n,m}(L)=
     \frac{n^{q_L}}{\operatorname{covol}(S_L^{-1}\Lambda_L)}
        \operatorname{vol}\!\left({\cal K}_{\tau,\tau+1}
                                      \cap(-{\cal K}_{0,\tau})\right)
       +O(n^{q_L-\kappa}),                                    \tag{10}
\]
where \(\kappa=1/(4(s+1))\). The volume can be zero, for instance for some one-sided digit alphabets; we do not assume otherwise. The norm, lattice and covolume in (10) use the chosen coordinates, and their ratio is coordinate invariant. The exact compatibility in (9) is periodic in \(n+m\), since it is a condition on the orbit of zero under the permutation \(x\mapsto Ax+a_0\) of the finite group \(\mathbb Z^D/\Lambda_A\). It is a phase coming from the digit lattice, not the graph or eigenvalue order alone.

To prove this, put \(P_n^A=\sum_{j<n}A^j\mathcal D\). A prefix state \(x\in P_n^A\) followed by a word of length \(m\) yields \(A^m x+b\) for some \(b\in P_m^A\). Its quotient value \(L A^m x\) determines acceptance on every suffix. Distinct quotient values with a legal completion have disjoint accepted suffix sets; all values with no completion share one rejecting function. Consequently the count differs by at most one from the cardinality of
\[
        L\sum_{j=m}^{m+n-1} A^j\mathcal D
                  \ \cap\
           \left(-L\sum_{j=0}^{m-1}A^j\mathcal D\right).         \tag{11}
\]
Their affine lattice cosets are \(LA^m c_n+\Lambda_L\) and \(-Lc_m+\Lambda_L\), equal if and only if \(Lc_{n+m}\in\Lambda_L\), because \(A^m c_n+c_m=c_{n+m}\). This proves (9).

Split each of the two index intervals in (11) into residue classes modulo \(\nu\). At index \(j=\nu h+r\), the weight \(LA^j(a-a_0)\) is
\(\sum_k\binom hk L N^k A^r(a-a_0)\). Thus each window of comparable length is exactly the model of Sections 1–3 after subtracting its baseline. The generated coefficient lattice is \(\Lambda_L\): binomial differences identify its generators with the original orbit lattice under \(L\). Likewise the space of coefficient degrees at least \(k\) is \({\cal F}_L^k\), since the original digit orbit spans all of \(\mathbb Q^D\) and \(N\) commutes with \(A\); applying \(N^k\) to that span gives the assertion before projecting by \(L\). The arguments of Sections 1–3 apply equally to rational coefficients in the observed space, either directly with its fixed rational lattice or by clearing a fixed denominator and identifying the resulting copy of \(\mathbb Q^{\dim\mathcal V}\).

In the \(n\)-scaled observed coordinates the exact convex hulls of these windows approximate \({\cal K}_{\tau,\tau+1}\) and \(-{\cal K}_{0,\tau}\) within \(O(1/n)\) Hausdorff error uniformly for comparable horizons, by the support Riemann sums. Their contracted convex hulls in (2), restoring baselines first, differ from the same limiting bodies by \(O(n^{-\kappa})\) Hausdorff. Each of those convex bodies separately contains a ball of uniformly positive radius around its normalized uniform digit mean, by the argument of Section 4. This does not require either ball to be at the origin or the two bodies to intersect.

When the cosets agree, (2) gives lower and upper bounds on (11) by intersecting the corresponding convex hull lattice panels on that same coset. A Hausdorff perturbation of size \(\epsilon\) between two convex bodies can change memberships only in the \(\epsilon\)-neighborhood of the original boundary: this follows from support inequalities and from a separating support hyperplane for a point missing from the perturbed body. For bounded convex bodies with a fixed inner-ball radius \(c>0\), this boundary neighborhood has volume \(O(\epsilon)\), by expanding and contracting about the ball center with relative factors \(1\pm\epsilon/c\). The symmetric difference for intersections is contained in the union of such neighborhoods of the two separate bodies. Thus this comparison remains valid even for a zero-volume intersection. Finally the fundamental cells of the normalized affine lattice have diameter \(O(1/n)\) and volume \(n^{-q_L}\operatorname{covol}(S_L^{-1}\Lambda_L)\). Anchoring cells on lattice points of the intersection and using the same boundary-neighborhood estimate gives (10), with uniform errors. It is precisely the common affine lattice and exact support from (2) that allow the lattice count; a Hausdorff approximation by itself would not suffice.

### A binary example with an exact compatibility period

Take \(A=I+J_D\), where \(J_D\) has ones on the upper superdiagonal and zeros otherwise, and let \(\mathcal D=\{-e_D,e_D\}\). Then \(\Lambda_A=2\mathbb Z^D\), even though the two digits live on a line. With \(a_0=-e_D\), the coordinates of \(c_t\) are the negatives of \(\binom t1,\ldots,\binom tD\) in reverse order, by summing binomial coefficients. All are even if and only if the smallest set bit of \(t>0\) is larger than \(D\) in value: modulo 2, \((1+z)^t\) is the product of \(1+z^{2^k}\) for its set bits \(k\), and the least positive exponent in that product is the smallest set bit. For full observation on this model, (9) therefore has exact period the least power of 2 strictly larger than \(D\). On compatible large horizons the overlap has positive volume: the symmetric binary moment bodies contain centered balls. For \(D=2\) and \(m=n\), the main term is \(n^3(4\sqrt2-5)/12\) when \(n\) is even, and exactly one state when \(n\) is odd. To compute the constant, in forward and reverse carry coordinates the support intervals at vertical value \(y\in[-1,1]\) have centers \(\pm y/2\) and half-width \((1-y^2)/4\) (maximize the first moment by placing the largest digits at the largest times). Overlap integration yields \((4\sqrt2-5)/3\); divide by covolume 4. The suffix comparison in (11) gives the same volume because the limiting homogeneous shear between the two descriptions has determinant one. The matrix has no finite rotation and there is one graph vertex; the exact period comes solely from the thin digit lattice.

Scope: these are fixed polynomial-digit supports and fibres, and full or partial terminal equality for a single fixed quasi-unipotent matrix. We do not assert a sparse-alphabet saturation theorem for freely switched matrices, general graph schedules, varying-order families, or expanding spectra.
