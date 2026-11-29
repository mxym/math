# Convex recognition of spectral decompositions for supplied lattice Gaussian sums

A partition-function approximation based on a diagonal Gaussian reference is more useful if one does not have to guess the diagonal reference. The relevant scalar cost is strictly convex in the unary precision. This gives convex recognition, a dual nonexistence certificate, and a bit-polynomial way to run the forward approximation even when a suitable decomposition is only promised, including its boundary. The statement concerns wholly specified quadratic forms and translates.

## 1. Statements

For \(a>0\) let \(s(a)\) be the variance of the law on \(\mathbb Z+1/2\) proportional to \(e^{-a x^2/2}\), and put
\[
                         \phi(a)=a-\frac1{s(a)} .
\tag{1}
\]
Then \(\phi\) is strictly convex, strictly positive, and \(0<\phi'(a)<1\) on \((0,\infty)\). Equivalently \(1/s(a)\) is strictly concave. The assertion is global over precisions, not a tail approximation.

For a given symmetric matrix \(Q\) and a box \([\ell,u]^n\), \(0<\ell<u\), let \({\cal D}(Q)\) be the set of \(a\) in that box for which \(D=\operatorname{diag}(a_i)\) gives the diagonal-reference decomposition
\[
 K=D-Q\succeq0,\qquad
       \|S^{1/2}KS^{1/2}\|_{\rm op}\le1,\qquad
 S=\operatorname{diag}(s(a_i)).
\tag{2}
\]
Then \({\cal D}(Q)\) is convex. Its exact least feasibility defect can be written either as
\[
 \tau(Q)=\min_{a\in[\ell,u]^n}
       \max\{\lambda_{\max}(Q-\operatorname{diag}a),
              \lambda_{\max}(\operatorname{diag}\phi(a)-Q)\},
\tag{3}
\]
or as the dual
\[
 \tau(Q)=
 \max_{\substack{X,Y\succeq0\\\operatorname{tr}(X+Y)=1}}
 \left\{\langle Q,X-Y\rangle+
        \sum_{i=1}^n\min_{\ell\le a\le u}
                        \big[Y_{ii}\phi(a)-X_{ii}a\big]\right\}.
\tag{4}
\]
Here functions of a vector act coordinatewise and \(\langle A,B\rangle=\operatorname{tr}(AB)\) for symmetric matrices. The feasibility condition is \(\tau(Q)\le0\); any dual pair with positive value certifies nonexistence in the box.

**Promise algorithm.** Fix the positive rational endpoints \(\ell,u\). On input a positive definite rational \(Q\) and a rational translate \(\theta\), if \({\cal D}(Q)\) is nonempty, there is an FPRAS for
\[
                 \sum_{x\in\theta+\mathbb Z^n} e^{-x^{\mathsf T}Qx/2}
\tag{5}
\]
from these data alone, without a supplied decomposition or any slack in (2). The cost is polynomial in the input bit length, \(1/\varepsilon\), and \(\log(1/\zeta)\) for an \(e^{\pm\varepsilon}\) approximation with failure probability at most \(\zeta\). This is a promise about an exact representation; the algorithm does not decide a transcendental boundary exactly. The result builds on [the spectral convex-volume approximation theorem](https://github.com/mxym/math/blob/98cd75d2c3134de4b7573755e81a91b90a2c61ca/research/euclidean-tensor-geometry/theoretical-cryptography/spectral-gaussian-volume-approximation.md), which took \(D,K\) as input.

**Transitive case.** If \(Q\) is invariant under conjugation by a signed permutation group acting transitively on coordinates, there is an especially simple exact criterion. Put \(a_0=\max(\ell,\lambda_{\max}Q)\). Then
\[
             {\cal D}(Q)\ne\varnothing
       \quad\Longleftrightarrow\quad
             a_0\le u\ \text{ and }\ \lambda_{\min}Q\ge\phi(a_0).
\tag{6}
\]
In particular for a supplied positive definite real symmetric negacyclic matrix \(Q\), i.e. one commuting with the orthogonal signed cyclic shift, nonconstant diagonal references cannot widen this convexity guarantee in that basis. This is a statement about the supplied form, and not about general algorithm hardness, unobserved matrices, or a scheme.

## 2. Strict scalar convexity

The Gaussian-periodization identity and Jacobi triple product from the cited spectral note give the following exact positive expansion. Set \(b=2\pi^2\), \(t=b/a\), and
\[
   F(t)=4\sum_{j,k\ge1} k\,e^{-(2j-1)k t}.
\]
Then
\[
       s(a)=\frac{1+tF(t)}a,\qquad
       \phi(a)=b\, w(t),\qquad w(t)=\frac{F(t)}{1+tF(t)}.
\tag{7}
\]
All required derivatives converge normally on every compact subset of \(t>0\). In particular \(s(a)>1/a\). For the law of \(Y=X^2\) when \(X\) has the symmetric half-shift law, write \(m=s(a)\), \(v=\operatorname{Var}Y\), and \(j=\mathbb E(Y-m)^3\). Ordinary differentiation of this scalar exponential family gives \(s'=-v/2\) and \(s''=j/4\). Hence
\[
  \phi'=1-\frac{v}{2s^2}
       =-\frac{\mathbb E X^4-3s^2}{2s^2},\qquad
  \phi''=\frac{s j-2v^2}{4s^3}.
\tag{8}
\]
The fourth cumulant is strictly negative: in the shifted log-theta product the \(h\)-dependent factors after completing the square are
\(\log(1+c_j(1-\cos(2\pi h/a)))\), \(c_j>0\); the fourth Taylor coefficient of each factor is strictly negative. Thus \(0<\phi'<1\) by (8) and the nonzero variance of \(Y\).

For \(a\le3\) one has \(t>6\). Differentiating (7) twice gives
\(\phi''(a)=(t^4/b)(w''+2w'/t)\), and a direct expansion gives
\[
\begin{split}
 (1+tF)^3(w''+2w'/t)
       &=(1+tF)F''+\frac{2F'}{t}-2FF'-2t(F')^2-\frac{2F^2}{t}\\
       &\ge(1-tF-2/t)F'' .
\tag{9}
\end{split}
\]
Indeed \((F')^2\le F F''\) by Cauchy–Schwarz for the positive exponential sum, \(F''\ge -F'\ge F\) because every rate is at least one, and \(-2FF'-2F^2/t\ge0\) for \(t\ge1\). Also
\[
    t F(t)\le
       \frac{4t e^{-t}}{(1-e^{-t})^2(1-e^{-2t})}<\frac1{15}
               \qquad (t\ge6).
\]
For example \(t e^{-t}\le6e^{-6}\), \(e^6>400\), and substitution of \(1/400\) in the other denominators gives the strict bound. Thus the right side of (9) is positive.

For \(a\ge3\), put \(V=Y-1/4\), so its values are \(j_0(j_0+1)\), \(j_0=0,1,\ldots\), with weights proportional to \(z^{j_0(j_0+1)/2}\), where \(z=e^{-a}<1/20\). If \(m_i=\mathbb E V^i\), dropping the normalizer only enlarges its nonnegative moment sums. The first nonzero terms for \(m_1,m_2\) are \(2z,4z\); the first tails at \(j_0=2\) are \(6z^3,36z^3\). In the tails the successive-term ratios are at most \(2z^3\) and \(4z^3\), respectively. Therefore
\[
             m_1<102/1000,\qquad m_2<206/1000.
\]
Since every positive \(V\) is at least \(2\), the centered third moment \(j=m_3-3m_2m_1+2m_1^3\ge m_2(2-3m_1)>0\), whereas \(v^2\le m_2^2\) and \(s\ge1/4\). Consequently
\[
         s j-2v^2 \ \ge\
         m_2\big((2-3m_1)/4-2m_2\big)>0.
\]
Indeed the first bracket term is greater than \(0.4235\), the second less than \(0.412\). This covers \(a\ge3\) and proves the global strict convexity. The two estimates are a check of the entire continuum, not a sampled convexity assertion.

## 3. Geometry, duality and a rational approximate reference

When \(K=D-Q\succeq0\), the norm bound in (2) is equivalent to \(K\preceq S^{-1}\). Thus the defining inequalities for the reference are exactly
\[
                   \operatorname{diag}(a)-Q\succeq0,\qquad
                   Q-\operatorname{diag}(\phi(a))\succeq0 .
\tag{10}
\]
Convexity of \(\phi\) proves convexity of the second matrix constraint in the Löwner inequality sense (subtracting a diagonal of a convex function is matrix-concave). The first constraint and the box are convex. For (4), write the maximum of the two \(\lambda_{\max}\)'s as the maximum of the sum of their pairings with nonnegative-trace PSD blocks \(X,Y\) whose total trace is one. The resulting function is continuous, convex in \(a\), and affine in the pair. [Sion's minimax theorem](https://projecteuclid.org/journals/pacific-journal-of-mathematics/volume-8/issue-1/On-general-minimax-theorems/pjm/1103040253.full) exchanges the minimum and maximum on the compact convex domains. Minimizing coordinate by coordinate gives (4). In the transitive case conjugation permutes feasible diagonals. Averaging over the action makes the diagonal scalar without leaving \({\cal D}(Q)\). For a scalar one needs \(a\ge\lambda_{\max}Q\) and \(\lambda_{\min}Q\ge \phi(a)\); increase of \(\phi\) proves (6).

To find a rational *approximate* reference, take tolerance \(t>0\) less than fixed small constants \(\ell/4,u/2\) (this tolerance is unrelated to the argument \(t\) of (7)). On the expanded interval \([\ell/2,2u]\), form a piecewise linear convex rational \(\widetilde\phi\) with uniform error at most \(t/8\). For instance take the maximum of approximate tangents on a rational mesh of gap at most \(t/64\). Exact tangents are lower bounds, and the error to the closest exact tangent is at most twice the distance since \(0<\phi'<1\). Approximate function values and slopes so every line changes by less than \(t/32\) throughout this fixed interval. Values and slopes are computable by the rapidly truncated half-shift unary moments in (8), with a fixed positive denominator bound, in time polynomial in the needed number of bits. There are polynomially many lines in \(1/t\).

On the expanded box impose the two relaxed constraints
\[
    \operatorname{diag}(a)+tI-Q\succeq0,\qquad
       Q+tI-\operatorname{diag}(\widetilde\phi(a))\succeq0 .
\tag{11}
\]
The exact promise makes this convex set contain the ordinary Euclidean ball of radius \(t/4\) about any solution of (10) in the original box: the diagonal entries move by at most \(t/4\), \(\phi\) is 1-Lipschitz, and the mesh error is at most \(t/8\). The expanded box is in a ball of known polynomial radius. For a rational query outside (11), a rational vector with a negative quadratic value in the violated constraint can be computed by exact rational symmetric elimination. For example eliminate positive diagonal pivots using Schur complements; a negative remaining diagonal is itself a negative direction, and if all remaining diagonals are zero but a cross entry is nonzero, the sum or difference of two coordinate vectors gives a negative direction. Pull the direction back through the eliminated positive blocks. Fraction-free elimination gives polynomial bit lengths. If the violated constraint is the second one, take an active line \(p_i\) from the piecewise linear maximum at each \(a_i\); for the negative direction \(v\) the exact separating cut is
\[
                    \sum_i v_i^2 p_i(a_i)\le v^{\mathsf T}(Q+tI)v .
\]
It is valid because \(p_i\le\widetilde\phi\) throughout the interval. The first constraint and box are separated the same way with linear cuts. The standard rational ellipsoid theorem for a convex set with supplied outer and inner radius bounds and a rational separation oracle (e.g. [Grötschel–Lovász–Schrijver, Section 4](https://link.springer.com/book/10.1007/978-3-642-78240-4)) now produces a feasible rational vector for (11) in time polynomial in the input length and \(1/t\). This is not a feasibility test for the exact boundary.

Put \(a_i'=a_i+t\), \(D'=\operatorname{diag}a'\), \(K'=D'-Q\). Then \(K'\) is exactly PSD. The piecewise approximation and 1-Lipschitz inequality give
\[
                  Q-\operatorname{diag}(\phi(a'))\succeq-3tI ,
 \qquad a_i'\in[\ell/2,3u].
\tag{12}
\]
Thus \(K'\preceq(S')^{-1}+3tI\) for \(S'=\operatorname{diag}(s(a_i'))\). No exact spectral decision or square root is needed.

## 4. Absorbing the inexact reference into the approximation

It remains to show that the slight error in (12) does not cost any new dependence on a hidden feasibility margin. Under the exact promise some \(a_*\in[\ell,u]^n\) satisfies (10), so \(Q\succeq\phi(\ell) I\) regardless of which approximate reference is found. A fixed positive rational lower bound for \(\phi(\ell)\) is available from (7). Therefore \(Q\succeq\alpha D'\) for a computable fixed \(\alpha>0\), using \(D'\preceq3uI\). This is the uniform quadratic tail condition in the Gaussian integral of the spectral theorem. In its notation choose \(K'=B W^{-1}B^{\mathsf T}\) with \(I\preceq W\preceq4I\), and let \(\Phi(g)\) denote the auxiliary potential. Then:
- The exact baseline coefficient \(W-B^{\mathsf T}(D')^{-1}B\succeq\alpha W\) gives (9) of that proof with the lower quadratic constant \(\alpha/2\) and with theta-difference constants depending only on \([\ell/2,3u]\). Thus a single polynomial radius \(R\) can be selected before seeing \(a'\), using dimension \(n\) to bound the tail constant and the required error.
- On the expanded precision band, let a fixed rational \(C\) bound the \(s(a_i')\) from above. By (12),
\[
       W-B^{\mathsf T}S'B\succeq -3t C W\succeq -12t C I .
\]
Indeed the eigenvalue comparison follows by moving from \( (S')^{1/2}K'(S')^{1/2}\preceq I+3t S'\) to its auxiliary-space Gram product. Take \(\eta=\varepsilon/100\) and \(t\le\eta/[100 C(1+R^2)]\). The additional correction \(12t C I\) makes the quadratic convex at a log-integrand cost of at most \(6t C R^2<\eta/10\) on the truncated ball. The rational unary-variance enclosure correction from the spectral theorem is added unchanged; both corrections together are still \(O(\eta)\).
- Apply the rational unary tangent envelope and exact convex-body volume reduction to this corrected potential over \(\|g\|\le R\). Every multiplicative error estimate survives: (5) itself is unchanged by the choice of \(D',K'\) with \(D'-K'=Q\), and the extra convexification is paid only inside the truncated integral. If the rank is zero the unary product suffices.

For clarity, the radius in the first bullet can be chosen uniformly in \(r=\operatorname{rank}K'\in[1,n]\) by using the worst among the \(n\) explicit formulas from the spectral proof, or by their crude polynomial upper bound. Thus \(1/t\) is polynomial before running the separation routine, and there is no circular precision choice. The bit costs are those of rational ellipsoid separation, unary evaluation and the convex volume theorem, all polynomial in the parameters stated for (5). This proves the given-form algorithm even when the exact feasible set \({\cal D}(Q)\) has empty interior.

## Prior context and scope

Adding a diagonal for the Hubbard–Stratonovich representation is classical for finite spins; among many examples, [Koehler–Lee–Risteski](https://proceedings.mlr.press/v178/koehler22a.html) use diagonal spectral freedom on the hypercube. There the diagonal term is constant on configurations. It is not constant for integer spins; the new scalar \(\phi(a)\) records the change in the reference distribution. This note proves its global convexity and uses it to remove the supplied decomposition in the earlier spectral result. Convex matrix feasibility, minimax and the ellipsoid procedure are standard. The claim is not an optimal diagonal condition-number preconditioner, an exact test of transcendental inequalities, a general lattice point algorithm, or any hardness or cryptographic conclusion.

The accompanying checker uses exact rational comparisons for the two analytic regime bounds and grid/dual fixtures, with separate floating checks of the scalar Hessian against unary moments. Numerical checks are illustrative, not substitutes for the continuum arguments.
