# Multigraded growth of rectangular digit observations

Independent index lengths can interact through commuting nilpotents. They give a mixed polynomial correction, even though the exponential rates still separate by index coordinate. We give the polynomial explicitly as the volume of a finite weighted generator list, and prove its validity uniformly over unrestricted aspect ratios.

## 1. Statement

Fix a nonzero finite-dimensional commutative unital rational algebra \(A\), dimension \(d\), with a tuple \(x_1,\ldots,x_s\in A\) generating \(A\) over \(\mathbb Q\). Nilpotents, zero coordinates in local factors, and nonintegral elements are permitted. For \(\mathbf n=(n_1,\ldots,n_s)\) let
\[
 D_{\mathbf n}=\{\alpha\in\mathbb Z_{\ge0}^s:0\le\alpha_i<n_i\},\qquad
 S_{\mathbf n,H}=\left\{\sum_{\alpha\in D_{\mathbf n}}a_\alpha x^\alpha:
                          a_\alpha\in\{0,\ldots,H\}\right\}.
\]
Let \(\chi_i^{\rm pr}\) be the primitive integer polynomial proportional to the monic characteristic polynomial of multiplication by \(x_i\) on \(A\), with positive leading coefficient \(a_i\), and put \(M_i=M(\chi_i^{\rm pr})\), the multiplicative Mahler measure.

**Theorem.** There is an explicitly determined nonzero polynomial \(P_A(\mathbf n)\) with nonnegative real algebraic coefficients, given in §3, and fixed \(C_1,C_2>0,H_0,n_0\) such that
\[
 C_1 (H+1)^d P_A(\mathbf n)\prod_i M_i^{n_i}
 \ \le\ |S_{\mathbf n,H}|\ \le\
 C_2 (H+1)^d P_A(\mathbf n)\prod_i M_i^{n_i}                 \tag{1}
\]
for every integer \(H\ge H_0\) and every \(\mathbf n\) with \(\min_i n_i\ge n_0\). The constants are for the fixed algebra and generating tuple; (1) has no restriction on the ratios of the \(n_i\). The polynomial gives a comparison, not in general a limiting constant.

If \(A\) is reduced, \(P_A\) is a positive constant times \(\prod_i n_i^{u_i}\), where \(u_i\) counts complex characters \(\sigma\) with \(|\sigma(x_i)|=1\), counting conjugates separately. For arbitrary \(A\) the correction can mix different powers of the \(n_i\); for example \(A=\mathbb Q[\epsilon]/(\epsilon^2)\), \(x_1=x_2=1+\epsilon\), gives order \((n_1n_2)^2(n_1+n_2)\). These are observations from a fixed finite alphabet in a rectangle, not directional entropy along a single iteration.

Fix a rational basis of \(A\) and use its Lebesgue measure for all real covolumes and real full-dimensional volumes. We will compare the digit image with its continuous zonotope and then evaluate the archimedean and non-archimedean factors separately.

## 2. Uniform inset lifting on lower sets

The algebraically bounded inverse step works for every finite coordinatewise lower set \(D\subset\mathbb Z_{\ge0}^s\): if \(\alpha\in D\) and \(0\le\beta_i\le\alpha_i\) for all \(i\), then \(\beta\in D\). Write \(P_D\) for the rational linear map sending the coefficient at index \(\alpha\) to its multiple of \(x^\alpha\), and \(\Lambda_D=P_D(\mathbb Z^D)\). There is a constant \(\kappa\) such that
\[
 \Lambda_D\cap P_D([\kappa,H-\kappa]^D)\ \subseteq\ P_D(\{0,\ldots,H\}^D) . \tag{2}
\]
The empty index set is immediate, and an empty inset makes the implication vacuous.

For each \(i\), choose a one-variable integer annihilator \(q_i(X_i)\) of positive degree \(d_i\) for \(x_i\), for instance the primitive associate of its monic minimal polynomial. Divide a polynomial supported in \(D\) by these polynomials successively, axis by axis over \(\mathbb Q\) or \(\mathbb R\). Subtracting an appropriately shifted multiple of \(q_i\) at a leading term in axis \(i\) only lowers this coordinate, so every touched index stays in \(D\). It does not increase a previously reduced coordinate. The resulting remainder is supported in the fixed low box \(E=\prod_i[0,d_i-1]\cap\mathbb Z^s\), intersected with \(D\). If the original polynomial is in the observation kernel, this remainder is in the kernel of the fixed substitution on those low coordinates.

Pick an integer lift \(f_0\) of a proposed point in (2) and a bounded real lift \(f\) in the inset. Applying the division just described to \(f-f_0\) gives \(\sum_i q_i u_i+v\), where \(v\) is a real vector in the rational kernel on \(D\cap E\). Express \(v\) using a fixed integer-coefficient basis of that kernel over \(\mathbb Q\), extended to \(\mathbb R\). Round all coefficients of all \(u_i\) and all coordinates of \(v\) in this basis. Both the shifted annihilators and the low vectors still have support in \(D\). The resulting bounded coefficient disturbance has maximum absolute size at most
\[
       \tfrac12\sum_i\|q_i\|_1+\tfrac12
                      \max_{\beta\in D\cap E}\sum_\nu |v_{\nu,\beta}|,
\]
where \(v_\nu\) are the chosen low kernel basis vectors. There are only finitely many subsets of \(E\). Choose one basis for each, interpreting an empty maximum as zero. A common upper bound \(\kappa\), then proves (2) for all lower sets. For explicitly listed \(D\) a witness can use a rational inset lift from linear programming, an integer lift from a cleared rational linear system, and exact basis rounding as above. This does not assert a bound for arbitrary sparse-index sets.

For sufficiently large rectangles a fixed list of \(d\) monomial columns is a rational basis of \(A\), also generating a full sublattice of \(\Lambda_{\mathbf n}=\Lambda_{D_{\mathbf n}}\). The latter admits a fundamental domain inside the centered unit parallelepiped for those \(d\) columns: choose one representative for each finite quotient orbit in the corresponding half-open torus. Its volume is \(\operatorname{covol}\Lambda_{\mathbf n}\). Put \(Z_{\mathbf n}=\sum_{\alpha\in D_{\mathbf n}}[-1/2,1/2]x^\alpha\). Tiles at the integer digit observations lie in a translate of \((H+1)Z_{\mathbf n}\), since a tile moves only the selected basis parameters, by at most \(1/2\). Conversely a target from the coefficient interval \([\kappa+1/2,H-\kappa-1/2]\) at every index has its tile representative in the inset image of (2), by moving only those same parameters. Thus
\[
 (H-2\kappa-1)^d\operatorname{vol}Z_{\mathbf n}
 \ \le |S_{\mathbf n,H}|\operatorname{covol}\Lambda_{\mathbf n}
 \ \le (H+1)^d\operatorname{vol}Z_{\mathbf n} .               \tag{3}
\]
No basis columns need be removed from the zonotope, which also allows local factors with zero spectral coordinates. Take \(H_0\ge 2\kappa+2\), so the two width factors are comparable uniformly.

## 3. The mixed polynomial

Over \(\mathbb C\), write \(A_\mathbb C=\prod_\sigma A_\sigma\) into its local Artin factors. Let \(\lambda_{\sigma i}\) be the residue value of \(x_i\) there. A **type** \(\tau\in\{-,0,+\}^s\) records whether \(|\lambda_{\sigma i}|\) is below, equal to or above one, including zero in the first case. It is unchanged by conjugation. All elements in the following type-dependent definitions are restricted to the product of factors of that type; they are extended by zero to other types. Write \(I_\tau=\{i:\tau_i=0\}\). For \(i\notin I_\tau\) let \(b_i=x_i\) if \(\tau_i=-\), and \(b_i=x_i^{-1}\) if \(\tau_i=+\) (the inverse is only within that type). For a fixed type group its characters further by the identical tuple \(\gamma=(\lambda_{\sigma i})_{i\in I_\tau}\), and let \(e_\gamma\) be the idempotent projecting onto the factors of that signature. In particular when \(I_\tau\) is empty there is one signature.

For every tuple of integers \(0\le h_i<d\) for \(i\notin I_\tau\) and \(0\le k_i<d\) for \(i\in I_\tau\), form the fixed vectors
\[
 z_{\tau,\gamma,h,k}=
       e_\gamma\left(\prod_{i\notin I_\tau} b_i^{h_i}\right)
                 \left(\prod_{i\in I_\tau}
                         (x_i/\gamma_i-1)^{k_i}\right)
               \in A_\mathbb C .
                                                               \tag{4}
\]
Attach to both \(\operatorname{Re}z\) and \(\operatorname{Im}z\) the weight \(w_z(\mathbf n)=\prod_{i\in I_\tau}n_i^{k_i+1}\). These real and imaginary parts are taken for the conjugation of the rational algebra; they lie in \(A_\mathbb R\). Keep the real vectors as a finite list \(g_\nu\) with weights \(w_\nu\), allowing repetitions or zeros. Then the polynomial in (1) is
\[
               P_A(\mathbf n)=
               \sum_{\substack{J\text{ list indices}\\ |J|=d}}
                 \bigl|\det(g_\nu:\nu\in J)\bigr|
                    \prod_{\nu\in J}w_\nu(\mathbf n).           \tag{5}
\]
Equivalently it is the volume of the ordinary centrally symmetric zonotope with segments \([-w_\nu g_\nu/2,w_\nu g_\nu/2]\). This is the classical determinant expansion, used here on a fixed list rather than on all rectangular monomials.

The list spans: after projection to a signature its generators are truncated monomials in the displayed algebra generators. A nonneutral inverse generates the same subalgebra as its invertible element by its polynomial relation; scaling and shifting a neutral element does not change the generated unital subalgebra there. All powers can be reduced to the first \(d\) by the minimal polynomials; the neutral shifted elements are nilpotent. Because the \(x_i\)'s generate \(A\), the truncated monomials span each projected algebra. Taking real and imaginary parts across the conjugate pairs spans \(A_\mathbb R\). Thus (5) has a positive term. All data in (4)–(5) may be determined by finite exact algebraic operations on the rational algebra: the complex factors and their idempotents can be constructed over a finite algebraic splitting field, and the spectral type and equality of signature coordinates can be decided there with exact algebraic comparisons. The coefficients are algebraic in the chosen rational coordinates, and the determinant formula makes them nonnegative. No polynomial algorithm for constructing a variable-size splitting field or enumerating (5) is claimed.

## 4. Archimedean volume, uniformly over aspect ratios

Normalize the original monomial columns \(x^\alpha\) by the invertible real linear map \(G_{\mathbf n}\) that multiplies each type by \(\prod_{i:\tau_i=+} x_i^{-(n_i-1)}\). This is well-defined even with nilpotents, since those factors are units on the indicated type. Its absolute determinant is
\[
       |\det G_{\mathbf n}|=\prod_{\sigma,i:\,|\lambda_{\sigma i}|>1}
                     |\lambda_{\sigma i}|^{-(n_i-1)\dim_\mathbb C A_\sigma}.
\]
This uses the triangular scalar-plus-nilpotent multiplication on each local factor; conjugates are counted separately. We show that the support function of \(G_{\mathbf n}Z_{\mathbf n}\) is bounded above and below by fixed positive multiples of the support function of the finite weighted zonotope in (5).

For a real dual vector \(u\) write \(u_\tau\) for its restriction to the type and extend it complex-linearly there. Define the weighted size
\[
 V_\tau(u)=\sum_{\gamma,h,k}|u_\tau(z_{\tau,\gamma,h,k})|
                              \prod_{i\in I_\tau} n_i^{k_i+1}.
\]
The sum of these sizes is comparable to the model support function, using
\(|a+ib|\le |a|+|b|\le\sqrt2|a+ib|\) in the real/imaginary generators and the common factor \(1/2\) for support functions.

For \(i\notin I_\tau\), the correct end-index of a column is \(r_i=\alpha_i\) for a stable coordinate and \(r_i=n_i-1-\alpha_i\) for an expanding coordinate. The normalized factor in this coordinate is \(b_i^{r_i}\). Its expression in the first \(d\) powers of \(b_i\) has coefficients bounded by \(C\rho^{r_i}\) for a fixed \(0<\rho<1\), allowing separate fixed constants for the finitely many types and coordinates. Indeed the multiplication by \(b_i\) has all residue roots of modulus less than one, so its powers decay geometrically up to a fixed polynomial, absorbed by increasing \(\rho<1\). On its cyclic power span take coordinates in an independent initial segment of powers. This includes a nilpotent \(b_i\), whose powers eventually vanish. For each unit-modulus coordinate in a signature expand
\[
      e_\gamma x_i^{\alpha_i}=
          \gamma_i^{\alpha_i}e_\gamma
              \sum_{k_i<d}\binom{\alpha_i}{k_i}(x_i/\gamma_i-1)^{k_i}.
\]
For \(k_i>\alpha_i\) the binomial coefficient is zero. The two expansions express all pairings in terms of (4). Summing absolute values on the full rectangle and using
\(\sum_{\alpha_i<n_i}\binom{\alpha_i}{k_i}=O(n_i^{k_i+1})\) and \(\sum_{r_i\ge0}\rho^{r_i}=O(1)\) bounds the contribution of type \(\tau\) by \(C V_\tau(u)\). This proves a uniform upper bound.

For the lower bound use, for each \(\tau\), the following disjoint sub-box of columns \(F_\tau\): \(r_i\) ranges through \(0,\ldots,d-1\) at each nonneutral coordinate of that type, and \(\alpha_i\) through the integer middle third at each neutral coordinate. The nonneutral windows and the middle window are disjoint for all large \(\min_i n_i\), so different types have disjoint sets of columns.

Fix the nonneutral indices \(h\) in \(F_\tau\). Write \(\gamma^\alpha=\prod_{i\in I_\tau}\gamma_i^{\alpha_i}\). In the neutral indices, the pairing for its own type takes the form
\[
 \sum_\gamma \gamma^\alpha
      \sum_k A_{\gamma,k}
             \prod_{i\in I_\tau} n_i^{-k_i}\binom{\alpha_i}{k_i},
 \qquad
 A_{\gamma,k}=u_\tau(z_{\tau,\gamma,h,k})\prod_{i\in I_\tau} n_i^{k_i}.
                                                               \tag{6}
\]
Replacing each normalized binomial by \((\alpha_i/n_i)^{k_i}/k_i!\) gives a uniform error \(o(1)\sum_{\gamma,k}|A_{\gamma,k}|\), as \(\min_i n_i\to\infty\). The normalized mean square of (6), divided by \(\prod_{i\in I_\tau}n_i\), converges as a quadratic form in the coefficients \(A_{\gamma,k}\) to
\[
   \sum_\gamma \int_{[1/3,\,2/3]^{I_\tau}}
          \left|\sum_k A_{\gamma,k}\prod_{i\in I_\tau}t_i^{k_i}/k_i!\right|^2\,dt .
                                                               \tag{7}
\]
For the same signature this is ordinary product Riemann summation. For different signatures, at least one coordinate has a fixed phase ratio unequal to one. In that coordinate the partial sums of the geometric progression are bounded, and one-dimensional summation by parts with a bounded polynomial weight gives \(O(1/n_i)\) after normalization. The remaining coordinates factor on each pair of monomials, each bounded uniformly. Thus the off-diagonal terms tend to zero with no assumption on how the lengths compare. This also treats resonances: coincident joint phases are deliberately in a single \(\gamma\), not assumed to cancel. For zero neutral coordinates this is read simply as an exact finite sum with one signature.

The form (7) is positive definite on the full fixed coefficient space. A polynomial zero on that box is identically zero, and within each signature the displayed monomials are distinct. Together with the sup bound \(O(\sum |A_{\gamma,k}|)\), the mean square implies a normalized mean absolute value at least \(c\sum |A_{\gamma,k}|\), by \(\sum|z|^2\le\max|z|\sum|z|\). It is important that this is uniform on the *scaled* coefficients \(A\), which may have large ratios. Summing over \(h\) proves that the own-type contribution on \(F_\tau\) is at least \(c V_\tau(u)\).

Now examine a different type \(\tau'\) on \(F_\tau\). The same upper expansion bounds its absolute sum by a fixed multiple of \(V_{\tau'}(u)\) times a product of coordinate bounds. For a neutral coordinate of \(\tau'\), this bound is at most the length of the window from \(F_\tau\) divided by \(n_i\), because a single binomial is \(O(n_i^{k_i})\). If \(\tau\) uses a nonneutral window there, this is \(O(1/n_i)\). For a nonneutral coordinate of \(\tau'\), the bound is a sum of geometrically decaying factors \(\rho^{r_i}\) over the window from \(F_\tau\). It is always \(O(1)\); if \(\tau\) uses the middle third or the opposite end, it is \(o(1)\), since the distance from the correct end is at least \(n_i/3-O(d)\). There is at least one mismatching coordinate. The whole cross contribution is \(o(1)V_{\tau'}(u)\) uniformly, irrespective of large powers of the other \(n_i\).

By the triangle inequality on each \(F_\tau\) and disjointness of these windows, the total support function is bounded below by a fixed multiple of \(\sum_\tau V_\tau(u)\) for large \(\min_i n_i\); the finitely many cross errors can be absorbed. The two support-function comparisons give containment between constant dilates of the model zonotope (5). Therefore
\[
 \operatorname{vol}Z_{\mathbf n}\ \asymp\
 P_A(\mathbf n)\!
 \prod_{\sigma,i:\,|\lambda_{\sigma i}|>1}
                |\lambda_{\sigma i}|^{n_i\dim_\mathbb C A_\sigma}.
                                                               \tag{8}
\]
The fixed shifts by one in the determinant have been absorbed in constants.

## 5. The arithmetic lattice factor

For a prime \(p\), complete \(A\) over \(\mathbb Q_p\) and write it as a product of finite local Artin algebras \(A_v\), with residue fields \(K_v\) and \(m_v=\dim_{K_v}A_v\). The vector-space structure over \(K_v\) uses its coefficient-field section. Such a section exists in characteristic zero: lift a primitive element of the separable residue field and correct its simple minimal-polynomial root through the nilpotent ideal (the Newton correction squares the error ideal); it gives an embedded copy of \(K_v\). Use the absolute value of \(K_v\) extending \(|p|_p=p^{-1}\). Write \(\lambda_{vi}\) for the residue of \(x_i\) in this factor.

At all but finitely many primes, the \(p\)-adic lattice generated by the rectangular monomials is the standard \(\mathbb Z_p^d\) in our reference rational coordinates. Indeed outside denominators of the multiplication matrices and of 1, all columns are integral, and one fixed rational monomial basis has determinant a unit there except at finitely many other primes. For a prime in the fixed exceptional set normalize the actual \(\mathbb Z_p\)-span of these columns by the local map \(G_{p,\mathbf n}\) that multiplies the \(v\)-component by \(\prod_{|\lambda_{vi}|_v>1} x_i^{-(n_i-1)}\). The normalized lattice stays between two fixed full \(p\)-adic lattices, with constants depending on the prime but not the rectangular lengths.

For the upper inclusion, every normalized monomial is bounded in fixed local coordinates. A stable or neutral factor with nonzero residue has powers bounded by a constant times that residue's modulus to the power, since the binomial coefficients are \(p\)-adically bounded by one and the nilpotent polynomial has fixed degree; a zero-residue factor is nilpotent and only its finite initial powers are needed. For an expanding factor use the reversed exponent of \(x_i^{-1}\), whose residue is contracting. Hence all normalized columns, and all their \(\mathbb Z_p\)-linear combinations, lie in a fixed lattice.

For the lower inclusion, choose a fixed \(\mathbb Q_p\)-basis of each local component, supported only in that component of the product. Because the \(x_i\) generate the whole algebra also after base change, every such basis element can be written as a \(\mathbb Q_p\)-linear combination of a fixed finite set of low monomials. Choose \(b\) so each coordinate in these supports is at most \(b\), and clear their \(p\)-adic denominators by one fixed power of \(p\). For a basis element supported in the component \(v\), multiply this expression by \(x_i^{n_i-1-b}\) in every expanding coordinate of that component. All resulting indices are in the rectangle when \(\min n_i>b\) and the expression is still supported only in \(v\). Under normalization the large powers cancel, leaving the original basis element times the fixed unit \(\prod_{|\lambda_{vi}|_v>1}x_i^{-b}\) and the fixed denominator-clearing scalar. These elements generate a fixed full lattice. This proves the two-sided local comparison without assuming equal indices, unique basis generators, or reduced algebras.

With Haar measure normalized on \(\mathbb Z_p^d\), multiplication by \(x_i\) on this component has determinant absolute value \(|\lambda_{vi}|_v^{m_v[K_v:\mathbb Q_p]}\); this follows from the scalar-plus-nilpotent multiplication over \(K_v\) and the field norm. Removing the normalization therefore shows that the local lattice volume is comparable to
\[
                  \prod_{v,i}\max(1,|\lambda_{vi}|_v)^{n_i m_v[K_v:\mathbb Q_p]}.
\]
For each \(i\), the product here without \(n_i\) is exactly \(p^{v_p(a_i)}\). To see this, view the characteristic polynomial over a splitting field of \(\mathbb Q_p\); the local embeddings of each \(K_v\) give all its roots with multiplicity \(m_v\), and preserve the normalized absolute value. The Gauss norm of the monic rational characteristic polynomial is the product of \(\max(1,|\lambda|_p)\) over those roots, by multiplicativity of the Gauss norm. Its primitive integer associate has Gauss norm one, so dividing by its leading coefficient gives \(p^{v_p(a_i)}\). Thus the local factors multiply to \(\prod_i a_i^{n_i}\), up to fixed constants.

For a full rational lattice with a rational basis matrix \(B\), the real covolume is \(|\det B|_\infty\) and its completed \(p\)-adic volume is \(|\det B|_p\). The rational product formula shows the latter volumes multiply to the inverse real covolume. We get
\[
                  \operatorname{covol}\Lambda_{\mathbf n}^{-1}
                       \ \asymp\ \prod_i a_i^{n_i}.             \tag{9}
\]
Combining (3), (8) and (9) gives (1).

## 6. Examples and boundaries

If \(A\) is reduced, each nonzero vector of (4) has all its neutral exponents \(k_i=0\). On a fixed type the model zonotope is scaled by \(\prod_{i\in I_\tau}n_i\) in its full dimension. Summing the type dimensions for each neutral coordinate gives \(u_i\). If instead \(A=\mathbb Q[\epsilon]/(\epsilon^2)\) and \(x_1=x_2=1+\epsilon\), the lists from (4) are \(1,\epsilon,\epsilon\) with weights \(n_1n_2,n_1^2n_2,n_1n_2^2\). The determinant expansion is exactly \((n_1n_2)^2(n_1+n_2)\) in this rational basis. The two tables generate the same nilpotent direction, and a separated product of one-variable Jordan exponents would be wrong.

Arbitrary sparse supports need not admit (2), even in a one-variable algebra. In the basis \(1,\epsilon\) for the same dual-number algebra, use \(x=1+\epsilon\) and only indices \(0,1,N\). For even \(H\) and even \(N>H\), the real coefficients \(H/2-1/2,H/2,H/2+1/2\) have an integral observation, so it lies in the observation lattice because the first two columns are an integer basis. Any integral lift changes the last coefficient by at least \(1/2\), forcing a change of magnitude at least \(N/2\) in the middle coefficient. It cannot lie in \([0,H]\). For every proposed fixed inset margin take \(H\) large enough that the displayed real coefficients lie in the inset. The lower-set condition is a genuine support hypothesis, not an assertion that all coefficient masks saturate.

No optimal alphabet threshold, boundary classification, or asymptotics for fibre multiplicities are asserted.
