# Full small-gap inverse scaling on the signed cubic cap family

Use the explicit signed cubic bipartite graphs \(H\) constructed in [the local cap result](FactorCubicLocalInverseCap.md), with the same two marks \(o,v\), depth \(R\), and largest eigenvalue \(\rho=z_R=2\sqrt2-\Theta(R^{-3})\). There are absolute constants \(c,C>0\) such that for every sufficiently large member of the family:

* the top eigenvalue is separated from every other eigenvalue by at least \(c R^{-3}\);
* for every \(0<\lambda\le c R^{-3}\), at the same shift \(z=\rho+\lambda\) for both marks,
  \[
       \frac{c}{\lambda R^3}
       \ \le\ ((zI-H)^{-1})_{oo}-((zI-H)^{-1})_{vv}
       \ \le\ \frac{C}{\lambda R^3}.
  \]
  Both corresponding inverse diagonal contributions from the non-top spectrum are bounded by a constant uniformly in this interval.

The two marks still have identical signed tree balls of radius \(\Theta(R)=\Theta(\log|H|)\). This augments the fixed shift \(z=2\sqrt2\) constant-gap example by giving the full \(1/(\lambda R^3)\) scale at arbitrarily smaller gaps. The shifts in the new interval are **just below** \(2\sqrt2\), not a change to the previous estimate's specified \(z\ge2\sqrt2\) regime. The global girth is still four. This is strictly about marked local information, not a general lower bound for graph algorithms or a complexity separation.

## 1. Control the entire non-Perron spectrum

Set \(b=2\sqrt2\). As in the previous construction, the two symmetric copy sectors have a tree core with endpoint diagonals \(\sigma=\pm1\) at the former leaf pair and at the end of its attached unit path. One may analyze them in the **expanded** tree with two original leaves per pair, a separate identical unit path attached to each leaf, and the same scalar diagonals. The actual copy-sector representation is a restriction of this expanded matrix: restrict to equal values on each pair of sibling leaves and their matching path descendants. This restriction agrees on all main internal vertices, since each parent has equal input to its two children. The expanded matrix has no larger complication for the following spectrum bound.

Besides the full root-radial chain, the expanded matrix splits into angular chains. At an internal vertex take a linear combination of its child subtrees with coefficients summing to zero, whose restriction to each child is radial, with that coefficient. Such a combination is invariant under the adjacency and has zero output to the parent vertex. Each such chain has \(k\le R\) core sites, all core bonds \(\sqrt2\), and the same endpoint and unit tail as before. These spaces decompose the radial complement: recursively separate the child-radial spaces into the common radial direction and the orthogonal child-difference directions, and apply the same decomposition inside every child. The level counts account for all path slots as well as core slots. For fixed \(\sigma\) the longest angular chain is at least as large at its upper edge as every shorter one, since the shorter chain is a terminal principal submatrix of the longer one. The copy-even sector bounds the corresponding odd chains by diagonal order. We need only the longest **even** angular chain of core length \(R\), and the odd full radial chain.

For \(z\) in a neighborhood \([b-c_0/(R+1)^2,b]\) with small fixed \(c_0>0\), both the main leading \(R\)-site chain \(J_R\) (first bond \(\sqrt3\)) and the uniform \((R-1)\)-site chain \(P_{R-1}^{\sqrt2}\) are strictly below \(z\). Positivity follows from the same Chebyshev leading minors as in the original result; the uniform chain has polynomials proportional to \(U_k(z/b)\) and the corresponding ratios are comparable to \((k+1)/R\). Let \(A=zI-P_{R-1}^{\sqrt2}\) on indices \(1,\ldots,R-1\). Eliminating the original root from \(zI-J_R\) leaves \(A-(3/z)e_1e_1^*\). Therefore the critical endpoint scalars for the angular and full radial chains satisfy the exact identity
\[
 q_{\rm ang}(R,z)-q_{\rm rad}(R,z)
    =\frac{2(3/z)| (A^{-1})_{1,R-1}|^2}
                 {1-(3/z)(A^{-1})_{11}} .
\tag{1}
\]
The denominator is strictly positive by the preceding positivity, and at most one. The endpoint-to-endpoint inverse of the uniform chain is \(1/(\sqrt2\, U_{R-1}(z/b))\), by the tridiagonal determinant and the product of the off-diagonals. It is bounded below by a positive constant times \(1/R\). Thus (1) is at least \(c_1/R^2\) throughout that interval.

At \(z=\rho\) the full radial even endpoint margin \(q_{\rm rad}(R,\rho)-q_+(\rho)\) is zero by calibration. The angular even margin is at least \(c_1/R^2\) there. Both derivatives of the critical endpoint scalars are \(O(R)\) in the displayed neighborhood: the inverse-column norm formula for \(q_{\rm rad}'\) was proved in the original result, and for \(q_{\rm ang}'\) the same recurrence uses \(U_j/U_{R-1}\). The attached unit-path derivatives are \(O(1)\) since their norms are \(\le2\). It follows that the angular margin stays positive at \(z=\rho-c_2/R^3\) for a small absolute \(c_2>0\). At that point its leading blocks are still positive, so every angular chain is below the point. The odd full radial margin exceeds the even radial one by \(q_+(z)-q_-(z)\ge2\), since the tunnel matrix with terminal \(+1\) is a positive diagonal perturbation of that with terminal \(-1\), and their inverses are evaluated strictly above both. This dominates the \(O(R^{-2})\) change of the even radial margin below \(\rho\), so the odd full radial chain is also below the point. The antisymmetric paired-tunnel sectors were bounded by \(b-\Omega((L+2)^{-2})\), with \(L=\Theta(\log R)\).

Finally, the copy-even **full radial** chain itself has at most one eigenvalue at or above \(\rho-c_2/R^3\): deleting the interface site's row and column leaves the direct sum \(J_R\oplus C_L^+\), both strictly below that point. Eigenvalue interlacing gives the claim. Combining all parts, the top is simple and every other eigenvalue is at most \(\rho-c_2/R^3\). Restricting the expanded symmetric matrices back to their actual invariant subspaces cannot add eigenvalues.

## 2. A local moment estimate with the top atom removed

Let \(a\) be either mark, and let \(\mu_a\) be its signed adjacency spectral measure. Write \(w_a=\mu_a(\{\rho\})\), and let \(\mu_a^-=\mu_a-w_a\delta_\rho\), a nonnegative subprobability. We claim that
\[
      0\le \int\frac{d\mu_a^-(x)}{z-x}\le C_0
\tag{2}
\]
uniformly for \(\rho\le z\le \rho+c_3/R^3\), for a sufficiently small absolute \(c_3>0\), chosen so the interval lies below \(b\). This does not apply a moment equality directly to the submeasure.

Choose \(m=\lfloor R/5\rfloor\), so both marks' tree moments are exact through degree \(2m\) for large \(R\). Let \(\nu\) be the infinite cubic tree root measure, \(p_j\) its orthonormal polynomials, and \(K_m\) its reproducing kernel. Use
\[
 R_z(x)=K_m(x,z)/K_m(z,z),\qquad
 P_z(x)=\frac{1-R_z(x)^2}{z-x}.
\]
These are polynomials, of degrees at most \(m\) and \(2m-1\). Since \(z=b-O(R^{-3})\), the earlier near-edge Chebyshev bounds give \(K_m(z,z)=\Theta(R^3)\). Every \(p_j\) for \(j\le m\) is nonnegative and increasing at real arguments \(\ge\rho\): its roots are the eigenvalues of the truncated tree chain \(J_j\), whose upper edge is at most \(b-c'/R^2<\rho\). Beyond all roots a real polynomial with positive leading coefficient has positive value and nonnegative derivative, by its linear factorization. Thus for \(z>\rho\) one has \(0\le R_z(\rho)\le1\), and \(P_z(\rho)\ge0\); at equality take the polynomial evaluation by the continuous limit. In particular
\(\int P_z\,d\mu_a^- \le \int P_z\,d\mu_a=\int P_z\,d\nu\).

For the last integral, use the spectral measure of the truncated \(m\)-site main chain \(J_m\), which has the same moments as the tree up to degree \(2m-1\). Since that spectrum is \(\le b-c'/R^2<z\) and \(R_z^2\) is nonnegative there,
\[
 \int P_z\,d\nu
     \le\langle0|(zI-J_m)^{-1}|0\rangle
     \le 2\langle0|(bI-J_m)^{-1}|0\rangle=O(1).
\]
For the second inequality, \(bI-J_m\succeq c' R^{-2}I\) and \(b-z=O(R^{-3})\); subtracting \(b-z\) times the identity changes this positive matrix by at most half of it in Loewner order for sufficiently large \(R\).

The nonnegative remainder is at most
\[
  \int\frac{R_z(x)^2}{z-x}\,d\mu_a^-(x)
       \le \frac{R^3}{c_2}\int R_z(x)^2\,d\mu_a(x)
       =\frac{R^3}{c_2K_m(z,z)}=O(1),
\]
because of the proven separation to the non-top spectrum and the full measure's moments through degree \(2m\). The identity \(1/(z-x)=P_z(x)+R_z(x)^2/(z-x)\) on the non-top support proves (2). No division by the small evaluation gap \(\lambda\) occurred for that support.

## 3. Different top-atom weights give the precision dependence

The top eigenvector is copy-even radial. Its repeated main shell coordinates are proportional to \(p_j(\rho)\), so for \(v\) at level \(j=\lfloor R/2\rfloor\),
\[
           w_v=w_o\,\frac{p_j(\rho)^2}{3\,2^{j-1}},
            \qquad
            w_o=\Theta(R^{-3}),\quad
            w_v/w_o=O(R^2\,2^{-R/2}).
\]
At any \(z=\rho+\lambda\) in the given interval the marked diagonal is its top pole \(w_a/\lambda\) plus the bounded nonnegative term (2). For small enough fixed \(c_3\), \(w_o/\lambda\) is larger than \(4C_0\); the ratio \(w_v/w_o\) goes to zero. The lower and upper estimates for the difference follow. Together with the previous fixed-\(b\) statement, this distinguishes the constant-gap bulk example from the variable-precision near-edge scale.

If a rational scalar shift is desired, the compact radial Jacobi matrix of order \(R+L+1\) specifies \(\rho\) exactly as its largest algebraic root. Its squared tridiagonal bonds are integers and its diagonals integers, so the characteristic polynomial can be computed exactly by leading-minor recurrence. The top can be isolated to a chosen dyadic precision by Sturm bisection in bit time polynomial in \(R+L\) and the precision bits. Choose a rational shift with gap between, for example, \(\lambda\) and \(2\lambda\) by isolating \(\rho\) to error less than \(\lambda/4\). This changes only the absolute constants of the bounds (shrink the allowed \(\lambda\) by two where necessary). The proof does not assume access to a full graph eigenvalue oracle.

## Context

The high-girth tree-polynomial quadrature benchmark is [the previous moment-only theorem](FactorUniformHighGirthInverse.md), using the standard Gauss–Radau or Christoffel polynomial idea. The new ingredients are the root-elimination comparison isolating all competing angular eigenvalues in this **actual signed regular graph**, and using the full local moments with a controlled positive deletion of the top atom. Neither this family nor the fixed-shift cap claims a global high-girth realization, an oracle-to-unrelativized implication, or a solution of \(\mathsf P\) versus \(\mathsf{BQP}\).


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_cubic_cap_full_small_gap.py
~~~

The checker uses exact quadratic-field arithmetic and scaled-integer continuants. It checks three calibrated top isolations and their competing-sector positivity, twelve root/angle rank-one identities, and six direct variable-gap root/interior comparisons at two graph depths (with exact kernel checks also at the third depth). The uniform constants follow from the proof, not from a numerical fit.
