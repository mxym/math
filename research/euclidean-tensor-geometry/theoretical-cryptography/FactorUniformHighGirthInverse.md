# A sharp moment-only inverse boundary for uniformly weighted signed high-girth graphs

The [weighted positive inverse reduction](./FactorHighGirthBoundedInverse.md) uses high-girth cubic support, but its diagonal and magnitudes need not be uniform across vertices. Here a scalar diagonal and a common nonzero edge magnitude lead to a different conclusion. The proof gives a deterministic inverse-diagonal interval from girth and a spectral-gap bound alone, together with a sharp bulk-edge obstruction to improving that interval using only the available moments.

## 1. Deterministic estimate from the tree moments

Fix d≥3. Let H be the signed adjacency of a finite simple d-regular graph: the nonzero entries on edges are ±1 and H is symmetric. The unsigned case is included. Write b=2√(d−1). Suppose a rational or fixed-field algebraic shift z≥b and a known λ>0 obey
```
z I−H ≥ λ I.
```
Fix a marked vertex v. For any integer m≥1 with graph girth g>2m, the value G_v(z)=((zI−H)^(-1))_vv lies in an explicitly computable interval of width
```
1 / (λ K_m(z,z)),
```
where K_m is the Christoffel–Darboux kernel for the root measure of the infinite d-regular tree, on polynomials of degree at most m. Computation is polynomial in m and the input bit lengths, with **no neighbor or sign queries**. The case of a common edge magnitude different from one follows by rescaling the shift, λ and the inverse value.

To see the moment identity, the d-regular universal covering tree can be constructed from nonbacktracking paths starting at v. Each closed finite-graph walk of length j<g uses a forest of off-diagonal edges; successive reversal deletions reduce the walk to the empty walk. Its lift is therefore closed in the covering tree. Conversely every closed tree walk projects to such a walk, and lifts from the root are unique. Each underlying forest edge is traversed an even number of times, so the sign product is one. Thus the marked spectral measure μ_v of H and the tree root measure ν have identical moments up to degree g−1, for all sign choices, not merely on average.

Let p_j be the orthonormal polynomials for ν, and define
```
K_m(x,z) = Σ_(j=0)^m p_j(x) p_j(z),
R(x) = K_m(x,z)/K_m(z,z).
```
Then R(z)=1 and ∫R² dν=1/K_m(z,z). This is the minimum of the squared norm among polynomials of degree at most m with value 1 at z: expand in the orthonormal basis and apply Cauchy–Schwarz to evaluation at z. Form the polynomial
```
P(x) = [1−R(x)²]/(z−x),
```
of degree at most 2m−1. Both ∫P dμ_v and ∫R² dμ_v are equal to their known tree values, by moment matching. Since the spectrum seen by μ_v is bounded above by z−λ, the exact remainder satisfies
```
0 ≤ G_v(z) − ∫P dν
  = ∫ R(x)²/(z−x) dμ_v
  ≤ 1/(λ K_m(z,z)).
```
Thus the advertised interval is one-sided and explicit. This squared residual matters: taking a Cauchy–Schwarz bound directly on an unsquared residual would only give K_m^(-1/2).

For bit complexity, use the monic tree polynomials with degree-j squared norms d(d−1)^(j−1) for j≥1, norm 1 at j=0. Their recurrence has integer coefficients (given below), so K_m has a rational formula in rational z, and a fixed quadratic field suffices to evaluate it exactly at b. The tree moments are counts of closed walks on the radial chain and can be computed by a length-O(m) dynamic program on distances ≤2m, where outgoing counts are d at the root and 1,d−1 elsewhere. Coefficients, denominators and moment bit lengths are polynomial in m and the input bit lengths. No exponentially large graph is constructed.

## 2. The actual girth and gap scales

Put r=d−1. In the normalized radial basis at the tree root, the Jacobi matrix J has zero diagonal, first off-diagonal √d, and subsequent off-diagonal √r. This follows by counting the size d r^(j−1) of each nonempty distance shell. Its norm is at most b: in the positive weighted row bound take weights √(r/d) at index 0 and 1 thereafter, for which every weighted row sum is at most 2√r. Equivalently one can apply the symmetric Schur test. The monic recurrence is P₀=1, P₁=x, P₂=x²−d, and P_(j+1)=xP_j−rP_(j−1) for j≥2. Orthonormalizing by the shell sizes gives
```
p_j(x) = √(r/d) [ U_j(x/b) − r^(−1) U_(j−2)(x/b) ],   j≥1,
p₀(x)=1,    U_(-1)=0 ,
```
where U_j are Chebyshev polynomials of the second kind. In particular
```
K_m(b,b)
   = 1 + Σ_(j=1)^m [ (d−2)j + d ]²/[d(d−1)]
   = Θ_d((m+1)^3).
```
For z=b cosh θ≥b, each p_j(z) is at least p_j(b) (the difference expression is a sum of nonnegative multiples of powers grouped as coshes), and also at least (d−2)/√(d(d−1)) times exp(jθ). For the latter use U_j≥U_(j−2)≥0 and U_j(cosh θ)=exp(jθ)+exp((j−2)θ)+…+exp(−jθ). Thus the interval width is at most
```
C_d / [λ max((m+1)^3, exp(2mθ))].
```
For the first inequality, the same expansion shows that U_j−r^(-1)U_(j−2) consists of its two outer terms and interior terms with positive coefficient 1−r^(-1), each paired into coshes. The j=1 formula holds directly.

As a consequence, for a logarithmic girth guarantee on graphs of order N, z separated above b by a fixed positive amount, and λ≥1/poly(log N), the marked inverse is computable deterministically to any requested inverse-polynomial-in-log-N error in polynomial time. Even at z=b one obtains a vanishing error O_d(1/[λ (log N)^3]), hence constant-additive tractability for λ≥(log N)^(−3+ε) with fixed ε>0 as N grows. The estimate uses the stated upper spectral support bound, not a claim that all signed graphs have that bound.

## 3. Sharpness of the bulk-edge exponent for moment information

The exponent 3 cannot be improved at z=b using only the tree moments and the spectral-gap bound. Precisely, for m≥2 and 0<λ≤b/[64(m+1)^2], there are two probability measures on [−b,b−λ] whose moments agree with the tree through degree 2m−1, yet whose inverse integrals at b differ by at least
```
4 / [9 λ (m+2)^3].
```
These are finite spectral measures of explicit small real Jacobi matrices, not asserted to be marked measures of simple signed regular graphs. This is sharpness of the information bound and does not rule out using additional graph structure.

Let u=b−λ=b cos θ. The gap hypothesis implies θ≤1/[2(m+1)], using 1−cos θ≥2θ²/π². For all 1≤j≤m the p_j(u) are positive and increasing with j, including the comparison with p₀. For j≥2, use
```
U_j(cos θ) − U_(j−1)(cos θ)
  = cos((j+1/2)θ)/cos(θ/2).
```
In the difference of successive p_j the first term has cosine numerator at least cos(1/2)>1/r, while the earlier term being subtracted has numerator at most 1 and coefficient 1/r. The check for j=1 follows from p₁(u)=u/√d>1. Also p_m(u)/p_m(b)≥2/3: use U_m(cos θ)≥(5/6)(m+1) from the sine formula, U_(m−2)(cos θ)≤m−1, and (m+1)−(m−1)/r≥(m+1)/2.

Let J_m be the m×m initial Jacobi compression of J to indices 0,…,m−1. The determinants of its corresponding leading blocks of uI−J_m are positive multiples of p_j(u), so uI−J_m is positive definite. Write β_m=√r for the next off-diagonal bond (m≥2), and append a site with that bond and last diagonal
```
α = u − β_m² ((uI−J_m)^(-1))_(m−1,m−1)
  = u − β_m p_(m−1)(u)/p_m(u) ≥ 0 .
```
The equality follows by the leading-minor ratio or the polynomial recurrence; the inequality uses p_m≥p_(m−1) and u>√r. Call this enlarged matrix J̃. Its upper spectral bound is u by the Schur complement, with a zero Schur complement in uI−J̃. Its lower spectral bound is −b since J̃ is the original (m+1)×(m+1) compression plus the nonnegative last diagonal. The eigenvalue u is simple, with eigenvector proportional to (p₀(u),…,p_m(u)), by the recurrence and irreducible tridiagonal form. Thus its mass at the first coordinate is
```
w = 1/K_m(u,u) ≥ 1/(m+2)^3,
```
using 0<p_j(u)≤j+1 in the displayed trigonometric range. Both J_m and J̃ have root moments equal to the tree through degree 2m−1 (a walk from index 0 to index m and back first takes 2m steps; using the changed last diagonal takes 2m+1).

Now take the squared residual constructed instead from R₀(x)=p_m(x)/p_m(b). The polynomial (1−R₀²)/(b−x) has degree at most 2m−1, so contributes the same integral to the two measures. On the J_m measure the residual is exactly zero, since its support is the roots of p_m. On the J̃ measure the residual is nonnegative everywhere and its contribution just at u is ≥ w [p_m(u)/p_m(b)]²/λ, giving the lower bound. Applying Section 1 with residual degree m−1 (or just its polynomial argument) gives the matching upper order for any measures on the same interval with these moments. In particular the change at λ on the order of m^(-3) is forced at the level of this information model. No assertion about computational hardness of the spectral measure construction is made.

## Relation to previous work

Golub and Meurant's [matrix function bounds by quadrature](https://gerard-meurant.fr/mmq_1993.pdf) use the positive Stieltjes integral and the closely related Gauss–Radau machinery; the radial nonbacktracking polynomials and the Kesten–McKay root measure are standard (see [Abért, Glasner and Virág](https://arxiv.org/abs/1111.2080)). The scope here is a deterministic **pointwise** graph estimate from exact local tree moments despite signed edges and possible spectral outliers, together with the matching moment-only bulk-edge scale under a **strict positive gap below the evaluation point**. Neither quadrature nor the tree moment identities are claimed as new in themselves. The weighted varying-diagonal hard family in the linked preceding note does not satisfy the scalar-shift uniform-magnitude restriction.

Run `python3 verify_factor_uniform_high_girth_inverse.py` in normal mode for exact finite checks of the interval, gap-preserving finite-Jacobi comparison, and signed graph examples.
