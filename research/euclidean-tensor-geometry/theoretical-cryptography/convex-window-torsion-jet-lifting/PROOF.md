# Which finite Laurent observations round uniformly on convex windows?

Fixed-normal windows admit uniform coefficient rounding for every fixed Laurent relation module. If the normals can vary, there is a complete dimension-dependent classification for finite rational Laurent quotients. The planar positive argument compacts every finite window to a bounded residual core. The higher-dimensional obstruction uses fixed endpoint slices and a phase filter that annihilates every interior site, even when their number grows.

## 1. Definition and statements

A finite lattice window \(W\subseteq\mathbb Z^s\) is lattice convex if \(W=\operatorname{conv}(W)\cap\mathbb Z^s\); lower-dimensional windows are allowed. Let \(R=\mathbb Q[X_1^{\pm1},\ldots,X_s^{\pm1}]\), and consider a nonzero finite-dimensional quotient algebra \(A=R/I\). Write \(x_i\) for the image of \(X_i\). The observation of the coefficient array \(a\) on W is
\[
                  P_W(a)=\sum_{u\in W}a_u x^u\in A
\]
and extend this map to reals by scalar extension. Its integer relation lattice is \(L_W=\ker P_W\cap\mathbb Z^W\). Define its sup-norm covering radius in the real kernel by
\[
        \rho(W)=\sup_{z\in\ker_{\mathbb R}P_W}
                      \inf_{v\in L_W}\|z-v\|_\infty .
\]
Thus \(\rho(W)\le C\) asserts that every integral residue class rounds from its real affine fibre to within C in each coordinate. Consequently, once a real point in the prescribed fibre stays at least C inside an explicit coefficient box, its fibre has an integer point in that box. We use the radius formulation, not an equivalence between optimal box margins and optimal radii. The condition studied below is one finite C valid for **all** lattice-convex W.

**Classification.** The uniform rounding condition is characterised as follows.

- \(s=1\): it holds for every A.
- \(s=2\): it holds if and only if each coordinate value at each geometric support point is a root of unity, and the local defining ideal at every point is a power of its entire maximal ideal.
- \(s\ge3\): it holds if and only if A is reduced and all its geometric coordinate values are roots of unity.

A local quotient by the \((D+1)\)-st power of the maximal ideal is called a **full jet** of order D; its log-jet observations are all moments of total degree at most D, with the phase of the support point. The planar conclusion allows arbitrary mixtures of orders at distinct torsion phases. In every positive case the integer relation lattices also admit generators of uniformly bounded \(\ell^1\) norm. For fixed A in the planar positive case, rounding or witnessing an inset lift is polynomial-bit on an explicitly listed W. The planar first jet at the identity has the simpler universal bound \(\rho(W)\le6\).

In one dimension \(R\) is a principal ideal domain, and I is nonzero since A is finite. Take a primitive integer polynomial Q generating I over the rational Laurent ring, with \(Q(0)\ne0\). After translating to an ordinary interval, the real relations are exactly products of Q with polynomials of the fitting degree; no Laurent tail can disappear since \(Q(0)\ne0\). Gauss's lemma gives the same description of integer relations with integer multipliers. Rounding their coefficients gives a sup-norm radius at most \(\|Q\|_1/2\), since each row sees each coefficient of Q at most once. The shifts of Q are a bounded integer generating list. This also covers a window shorter than Q, whose relation lattice is zero.

## 2. Reduced observations: an exact spectral criterion

If A is reduced and all geometric values of the \(x_i\) are roots of unity, there is one positive q with \(x_i^q=1\) in A for all i, by testing the equality at the geometric characters. Thus the columns \(x^u\) take only finitely many exact values \(\beta_1,\ldots,\beta_h\), independent even of the shape of W. Group the sites by those values and take their coefficient totals. For a present subset J of the types, the resulting relation lattice is the fixed lattice
\[
           \{c\in\mathbb Z^J:\sum_{j\in J}c_j\beta_j=0\}.
\]
It has finite covering radius in its real kernel because the columns have rational coordinates in A. There are finitely many J. Given a real coefficient array in the same fibre as an integral anchor, first round its totals within the corresponding integer aggregate fibre at error bounded by the maximum of these radii. Spread each total correction uniformly across its nonempty type. Within one type the corrected real entries have integral total; taking floors and rounding up just the needed number of fractional entries produces an integer array with that sum at error at most one. This gives a uniform radius for arbitrary finite windows, without assuming lattice convexity. It also gives uniformly bounded integer generation: eliminate every site except a representative of its type using pairwise differences of norm two, and then use a basis from the finite list of type-total lattices.

Conversely, suppose some geometric value \(\lambda_i\) of \(x_i\) is not a root of unity; the argument permits nilpotents in A. Choose \(j\ne i\) and the primitive lattice direction \(v_t=t e_i+ e_j\), for positive integers t. Let \(p_t(Z)\) be the primitive integer form of the rational minimal polynomial of \(x^{v_t}\) in A, of degree \(d_t\le\dim_\mathbb Q A\). Take the lattice segment from 0 to \(d_t v_t\), whose sites are exactly \(k v_t\), \(0\le k\le d_t\). Its real relation space is one dimensional and its integer lattice is generated by the coefficient vector of \(p_t\), since \(p_t\) is primitive. The radius is therefore exactly \(H(p_t)/2\), with H coefficient sup norm. At the chosen character, \(p_t\) has root \(\lambda_i^t\lambda_j\), and these values are pairwise distinct because all the \(\lambda_j\) are nonzero. With fixed degree bound, bounded integer height would give only finitely many polynomials and thus only finitely many roots. Therefore the radii are unbounded.

## 3. What polynomial families of kernels force

We use an elementary finite-dimensional observation. Let \(B(t)\) be a fixed rectangular matrix over \(\mathbb Q[t]\). Let \(K_\star\) be the common real kernel of all its coefficient matrices, and let \(d_g\) be the generic real kernel dimension (the complementary rank over \(\mathbb Q(t)\)). For integer t, the radii of \(\ker B(t)\cap\mathbb Z^n\) in \(\ker_{\mathbb R}B(t)\) are bounded uniformly if and only if \(\dim K_\star=d_g\). In the affirmative case all but finitely many kernels are literally \(K_\star\). In the negative case the radii grow at least linearly for all sufficiently large \(|t|\).

To see this, clear a common denominator of B. There is a fixed \(D_0\ge1\) so that for any integer vector a, a coefficient of any entry of \(B(t)a\) has size at most \(D_0\|a\|_\infty\). Every root of any nonzero such polynomial has modulus at most \(1+D_0\|a\|_\infty\), by the Cauchy bound and the integral nonzero leading coefficient. Thus integer kernel vectors of norm at most \(|t|/(2D_0)\) are in \(K_\star\) for \(|t|>2\). If \(K_\star\) is proper in \(\ker B(t)\), take a vector there with norm and distance to \(K_\star\) both \(|t|/(4D_0)\): choose a nonzero class in the normed quotient by \(K_\star\), realize its quotient norm by a shortest representative, and scale. The distance from it to every integer kernel vector is at least \(|t|/(4D_0)\), by the preceding short-vector bound and the triangle inequality. Outside the finite zeros of some nonzero maximal minor, the dimension is \(d_g\), proving the negative case. If \(\dim K_\star=d_g\), that same finite exceptional set suffices and the remaining rational kernel is fixed, establishing uniform boundedness.

Now suppose all geometric values are torsion and fix q divisible by their orders. For distinct i,j consider the integral shear
\[
       S_t(u)=u+qt\,u_j e_i,\qquad t\in\mathbb Z .
\]
In A the element \(x_i^q-1\) is nilpotent. The values on a sheared finite support are
\[
       x^{S_t(u)}
         =x^u\sum_{\ell\ge0}\binom{t u_j}{\ell}
                              (x_i^q-1)^\ell ,
\]
a finite polynomial in t with rational coordinates, also for negative integer t. For a fixed lattice box \(W_0\) containing \(\{0,\ldots,d-1\}^s\), where \(d=\dim_\mathbb Q A\), its sheared sets \(S_tW_0\) remain lattice convex. The observation maps after reindexing all have rank d. Indeed the sheared coordinate monomials are invertible generators of the same algebra, since the shear is unimodular. Each generator and its inverse reduce their powers to degrees \(0,\ldots,d-1\) by its minimal polynomial with nonzero constant term. Products of those powers span A. By the preceding lemma, uniform rounding forces the common kernel for this polynomial family to equal its kernel even at t=0, since the rank is constant for every t. Enlarge \(W_0\) arbitrarily to contain the support of any chosen element of I. It follows that I is invariant under all elementary shears with exponents divisible by q (use the inverse shear as well).

Over \(\mathbb C\) those shears fix each torsion geometric support point \(\lambda\) individually. At such a point use formal logarithm parameters \(z_i=\log(X_i/\lambda_i)\), defined by truncation to the finite jet order. A shearing substitution sends \(z_j\) to \(z_j+qt z_i\) and preserves the other coordinates. Choose a fixed sufficiently high power \(\mathfrak m^D\) of the local maximal ideal inside I and work in the finite-dimensional truncated local power-series ring. The membership condition for each elementary shear depends polynomially on its scalar parameter, so invariance for all integral multiples of q implies invariance for all complex parameters. The elementary shears generate \(\mathrm{SL}_s(\mathbb C)\).

In these formal parameters the truncation is the direct sum of the homogeneous symmetric powers of the defining representation (or its dual, depending on action convention). For \(s\ge2\) these are irreducible and pairwise nonisomorphic. One elementary verification is that the diagonal torus has distinct monomial weights within each homogeneous degree, and elementary shears move powers between coordinates, connecting all those monomials; different degrees have different dimensions. An invariant subspace in this direct sum, whose simple constituents are pairwise nonisomorphic, is therefore a sum of some whole homogeneous degrees. Since the invariant subspace is an ideal, once it contains a full degree it contains every higher degree by multiplication by the \(z_i\). It follows that the original local ideal is exactly a power of the maximal ideal, as claimed. This conclusion is a rigidity of a uniform radius across **varying** shapes; it is not required for fixed-normal boxes.

## 4. Planar sufficiency: a bounded residual core in every window

Assume \(s=2\), all geometric coordinate values are roots of unity, and the local ideals are full maximal-ideal powers. Fix q divisible by all the orders and put \(D=\dim_{\mathbb Q} A-1\). We show that the **integer** relation lattice on every lattice-convex window has a generating list of uniformly bounded column \(\ell^1\) norm. Section 5 will turn this into a rounding radius and an explicit algorithm.

### 4.1. Phase preservation and finite transformed kernels

For any step \(v\in q\mathbb Z^2\), all character values of \(x^v\) are one. Therefore \((x^v-1)^{D+1}=0\), since a nilpotent in an algebra of dimension \(D+1\) has index at most \(D+1\). Thus for each \(u\) the values
\[
             j\longmapsto x^{u+jv}
               =x^u\sum_{\ell=0}^D\binom j\ell(x^v-1)^\ell     \tag{2}
\]
are polynomial in the integer j of degree at most D. This also holds for negative j by truncated binomial expansion. In particular each \((D+1)\)-st difference on such a progression gives an integer relation of \(\ell^1\) norm \(2^{D+1}\).

Changing lattice coordinates by \(u=u_0+Sv'\) with \(S\in\mathrm{GL}_2(\mathbb Z)\) reindexes the coefficient array. The common factor \(x^{u_0}\) is a unit and does not affect its relation lattice. The relevant ideal in the new lattice coordinates is \(\phi_S^{-1}I\), where \(\phi_S(X^v)=X^{Sv}\). These transformed ideals take only finitely many values, despite unbounded entries of S. Indeed if \(S_0\equiv I_2\pmod q\) then \(\phi_{S_0}\) fixes each geometric support point separately. At that point the induced local automorphism preserves each power of the maximal ideal. The complexified ideal is the intersection of those maximal-ideal powers, by its Artin decomposition, so is preserved. Contraction back to the rational Laurent ring then preserves I as well. Consequently \(S_1\equiv S_2\pmod q\) implies \(\phi_{S_1}^{-1}I=\phi_{S_2}^{-1}I\), using \(S_2S_1^{-1}\equiv I_2\pmod q\). Also \(S(q\mathbb Z^2)=q\mathbb Z^2\), so (2) continues to hold in every such affine lattice chart.

It follows that residual supports in any **fixed bounded coordinate box**, after such a chart, have a uniform bound on the norms of generators of their integer relation lattices. There are finitely many subsets of the box and finitely many relevant transformed ideals; for each pair take any integer kernel basis. This finite bound is computable for the fixed A. For example, enumerate the finite image of \(\mathrm{GL}_2(\mathbb Z)\) modulo q using the elementary shears, coordinate swaps and sign changes, keeping one integer lift for each element discovered. For each residual subset and each of those finitely many lifts, compute the rational observation matrix, clear denominators, and take its integer kernel by Smith normal form. This is fixed preprocessing, with no uniform efficiency in the description of A claimed.

### 4.2. Thin windows

Fix a width threshold \(H_0\) depending only on q,D, chosen explicitly in Section 4.3. For a polygon whose lattice width is less than \(H_0\), choose a primitive integer covector attaining this width and make it the y-coordinate of an integral unimodular chart. Such a minimum is attained for a full-dimensional compact polygon: containing a real ball bounds the norms of all covectors below any fixed width. Translate so the extreme site rows are \(y=0,h\), where \(0\le h<H_0\). For \(h>0\), choose one integer site in each extreme row, and translate x so the bottom one is \((0,0)\); write the top one as \((a,h)\). Their segment lies in the polygon. Subtract a nearest integer to \(a/h\) times y from x by an integer shear; the resulting segment meets every intermediate row at an x-coordinate of modulus at most \(h/2\).

Consider any nonempty row, and separately each residue of x modulo q that occurs in it. The points in this residue form an unbroken q-step progression inside the horizontal slice. Its nearest point to the segment has distance at most q from the segment's x-coordinate: a point at greater distance could be moved one q-step toward the segment, staying in the convex horizontal slice. This works if the segment is nonintegral, if the row contains only one such point, and when some whole rows are empty (those need no test). Keep a consecutive block of \(D+1\) points of this progression containing that nearest point, or the entire progression if it is shorter. All retained sites lie in
\[
             |x|\le H_0/2+q(D+1),\qquad 0\le y\le H_0 .
\]
For a collinear window, put it on a horizontal line by an integral chart, translate its first point to zero, and choose the equivalent first-block rule \(0\le x<q(D+1)\), \(y=0\). Empty and singleton windows are immediate.

Using the difference relations from (2), reduce any integral array to one supported on the retained blocks. Indeed, if a block has its full length \(D+1\), a site above the block can be eliminated using a difference with that site as its last term and leading coefficient one. Eliminate from the highest site down; the differences fit the original row and introduce nothing past the low end of the retained block. Similarly eliminate from the lowest site up using the first term of a difference, whose coefficient is \(\pm1\). For short progressions there is nothing to eliminate. Each coefficient and multiplier is an integer. This reduction preserves the observation and all the used relations fit the actual window. A kernel vector reduces to a kernel vector on the retained support, now a finite-template problem under Section 4.1. The relations used for eliminating and the bounded-template generators together span the full integer lattice.

### 4.3. Wide windows

We first give a purely geometric normalization with explicit loose constants. If \(P=\operatorname{conv}(W)\) has nonempty interior, take a maximum-area triangle inside it and write points in affine coordinates of that triangle, now with vertices \(0,e_1,e_2\). Every barycentric coordinate of every point in P has modulus at most one, since replacing that vertex by the point would otherwise increase the triangle area. Thus P lies in \([-1,1]^2\) in these coordinates. The triangle contains the disk of radius \(1/6\) about \((1/3,1/3)\), and the outer square is contained in the disk of radius 2 about the same point. Consequently in the original Euclidean plane there are a centre z and an invertible real map T with
\[
                z+T\mathbb B_2\subseteq P\subseteq z+12T\mathbb B_2,
\]
where \(\mathbb B_2\) is the unit disk. No optimal ellipsoid computation is needed.

In the Euclidean lattice \(T^{-1}\mathbb Z^2\), take a shortest nonzero vector b_1. It is primitive; complete it to a basis and adjust the second vector b_2 by an integer multiple of b_1 so that \(|\langle b_1,b_2\rangle|\le \|b_1\|^2/2\). Since \(\|b_2\|\ge\|b_1\|\), the sine of their angle is at least \(\sqrt3/2\). Write \(S=(Tb_1,Tb_2)\), an integral unimodular basis matrix, and express P in this lattice chart. Put \(L_i=1/(2\|b_i\|)\) and let c be the coordinates of z. The box centered at c with half-lengths \(L_i\) is inside P, by the triangle inequality in the unit disk. The outer disk implies a bounding box centered at c with half-lengths \(28L_i\): the ith coordinate is bounded in absolute value relative to c by \(12/(\|b_i\|\sin\theta)<28 L_i\). The second coordinate functional of this integral chart is primitive, so the minimum lattice width \(w(P)\) satisfies \(w(P)\le56 L_2\). Also \(L_1\ge L_2\).

Take \(K=256(D+1)\) and \(H_0=224((K+D)q+1)\). If \(w(P)\ge H_0\), both \(L_i\ge4((K+D)q+1)\). Translate the chart by rounding c to the nearest integer coordinatewise. With integer half-lengths \(R_i=\lfloor L_i\rfloor-1\ge L_i/2\), the inner box \(B=\prod_i[-R_i,R_i]\) has every lattice point in W, and every site of W satisfies \(|u_i|\le57R_i\) in this chart. These bounds follow from the loss of at most \(1/2\) in rounding c. Also \(R_i\ge2(K+D)q\).

Given \(u\in W\setminus B\), choose a step \(v\in q\mathbb Z^2\) by rounding \(-u/K\) coordinatewise to the nearest multiple of q. For \(0\le a\le D\),
\[
  |u_i+(K+a)v_i|
    \le (57D/K)R_i+(K+D)q/2
    <R_i .
\]
The first term uses \(v_i=-u_i/K+\varepsilon_i\) with \(|\varepsilon_i|\le q/2\), and the strict inequality follows from the given constants. Thus the entire progression of \(D+1\) interpolation sites fits the inner box, with no missing integer site and with the same phases as u. Let \(f(j)=x^{u+jv}\) in the transformed observation algebra. Newton interpolation at \(K,K+1,\ldots,K+D\) reads
\[
   f(0)=\sum_{\ell=0}^D\binom{-K}{\ell}\Delta^\ell f(K).
\]
All weights are integers. Expanding the differences expresses the unit vector at u, modulo the kernel, by an integer combination of those inner sites with absolute sum of coefficients at most \(\sum_{\ell=0}^D|\binom{-K}{\ell}|2^\ell\). This depends only on q,D (in fact K alone with D). The resulting bounded move can remove the coefficient at u without introducing another coefficient outside B.

Having reduced to B, apply the q-step differences first in each row, keeping the first \(D+1\) sites of each nonempty residue or all if shorter. This restricts x to the first \(q(D+1)\) lattice columns of B. Next apply the same differences in each column to restrict y to the first \(q(D+1)\) rows. Since B is a full box, all necessary move sites occur. The retained set, translated from that corner, lies in a fixed-size box. Section 4.1 again supplies its exact integer kernel basis from finitely many templates. This completes bounded \(\ell^1\) generation for every planar window.

## 5. Constructive rounding and the bound six for first moments

We use the following column form of Beck–Fiala floating-variable rounding, with its short proof. If an integer matrix G has every column of \(\ell^1\) norm at most C, each real vector c can be rounded to an integer z so that \(\|G(z-c)\|_\infty\le C\). Subtract the componentwise floors of c and work in the unit cube. At each step a row is heavy if its remaining floating entries have absolute column weights summing to more than C. There are fewer heavy rows than floating variables, by the sum of the column bounds. Keep the heavy row values fixed and move to a vertex of that affine slice of the cube on the floating coordinates. At least one variable hits the boundary, since otherwise a nontrivial null direction would remain. Once a row becomes light, it never becomes heavy again, and every subsequent change in its value altogether is at most C from the time of its release. Heavy rows are preserved exactly until then. This proves the claim. For rational c, each heavy equality has its original rational right side minus contributions of fixed zero/one variables; a rational basic feasible point of polynomial bit size can be computed at each step by exact LP. This gives polynomial bit complexity in the explicit matrix and c. It is the classical rounding mechanism; the point here is using column rather than row control for relation generators.

For a fixed planar A satisfying Section 4's hypotheses, let \(C_A\) bound the whole list of column \(\ell^1\) norms from Sections 4.1–4.3. Applying this lemma to a matrix of those generators now proves uniform radius \(C_A\) and completes the planar equivalences. The construction can avoid calculating the geometric chart: enumerate all integer vectors on the explicit W with \(\ell^1\) norm at most \(C_A\), and retain exactly those in the kernel. This takes \(|W|^{O(C_A)}\) trials, hence polynomial time for fixed A. Evaluating monomials at potentially large binary exponents is also polynomial-bit: write each exponent modulo q plus q times an integer, and use the fixed truncated binomial law for each \(x_i^q\). Its binomial coefficients have size polynomial in the exponent magnitudes and thus bit length polynomial in their binary length. The initial observation matrix, integer image-lattice test and anchor (via Smith normal form), exact rational LP in the inset, and a rational linear solution for the generator coefficients consequently have polynomial bit cost. The floating-variable rounding above then produces the exact integer lift. No claim is made of deciding all fibres for which only the outer LP is feasible.

For planar total mass and first moments, the observation columns are \((1,u_1,u_2)\) for all \(u\in W\). When W spans the plane, this is the toric configuration of the lattice polygon \(\operatorname{conv}(W)\). By Koelman's degree-2-and-3 generation theorem the toric ideal is generated by the binomials \(z^a-z^b\) with equal total mass and first moments and degrees at most three. Consequently the move vectors \(a-b\) generate the **integer** relation lattice. For example, localize the coordinate polynomial ring at all z's. Modulo the ideal generated by these binomials the localized monomials have a basis indexed by cosets of the lattice spanned by these moves, as in a group algebra. Since the toric ideal contains the binomial of every integer relation, every relation belongs to that lattice. All chosen moves have \(\ell^1\) norm at most six and can be listed in polynomial bit time by enumerating pairs of at most three sites with repetition and testing their sums. For a collinear window, the sites form a consecutive primitive progression and the shifts of the second difference generate the relation lattice, by integer polynomial division by \((Z-1)^2\). A zero- or one-site window is immediate.

For an integral anchor and a real point in the same fibre, solve linearly for their difference as a real combination of these columns, then use the column rounding bound. The resulting change preserves the original integer residue and has per-coordinate error at most six. On an explicit instance the integral anchor can be computed by integer normal form when only its value in the image lattice is given. A rational LP finds a real point in the inset box if one exists; linear algebra and rounding then give the polynomial-bit witness. This planar consequence holds with no fixed family of normals.

## 6. Higher-dimensional obstruction with any number of torsion phases

Assume \(s=3\). In view of Section 3, to rule out uniform rounding in every nonreduced algebra it remains to treat all-torsion support with full local jets. Denote the variables by \(x,y,z\); write \(D_\lambda\) for the degree retained at the geometric support point \(\lambda=(\lambda_x,\lambda_y,\lambda_z)\), so its defining ideal is \(\mathfrak m_\lambda^{D_\lambda+1}\). Some \(D_\lambda\ge1\).

Consider the horizontal subalgebra \(B\subset A_{\mathbb C}\) generated by \(x^{\pm1},z^{\pm1}\). Its support is the projection to \(\chi=(\lambda_x,\lambda_z)\), and at each such \(\chi\) it is a full horizontal jet of order \(D_\chi=\max_{\lambda:\,\lambda_{xz}=\chi} D_\lambda\). Indeed in each local logarithm system the horizontal variables evaluate in the independent parameters \(\xi_x,\xi_z\) with precisely the horizontal degree cutoff \(D_\lambda\). For fixed \(\chi\) these truncation ideals are nested, so their intersection retains the largest order; distinct projected points separate by the ordinary Artin decomposition. Fix one \(\chi\) with \(D=D_\chi\ge1\), and let \(G\) be the set of points over it with \(D_\lambda=D\). Write \(h=|G|\). Their \(y\)-values \(\eta_\lambda=\lambda_y\) are pairwise distinct and nonzero. Choose q divisible by the orders of all geometric coordinate values, not just those of G.

For \(t\) a positive multiple of \(hq\), use the lattice points \(W_t\) of the convex hull of the following two horizontal boxes, with \(L\ge\dim_{\mathbb C}B\) a fixed integer:
\[
 \{(a,0,b):0\le a,b\le L\},\qquad
 \{(a+tb,h,b):0\le a,b\le L\}.
\]
Here each displayed box for the convex hull is real, and we take **all** lattice points of the hull. At each integer height \(j=0,\ldots,h\), the hull contains the interpolated box, whose integer sites include \((a+(jt/h)b,j,b)\) for integers \(0\le a,b\le L\). This follows by taking the same parameters \((a,b)\) in the bottom and top boxes. The factor \(jt/h\) is integral. There may be many additional sites in the middle slices; the only slices whose entire support we identify are the bottom and top, which are exactly their displayed boxes.

Choose complex weights \(\omega_\lambda\) in the cyclotomic field of the phases such that
\[
                 w_j=\sum_{\lambda\in G}\omega_\lambda\eta_\lambda^j
                 =0\quad(1\le j\le h-1),\qquad w_0 w_h\ne0.  \tag{3}
\]
This is possible by Vandermonde: the \(h-1\) consecutive rows \(j=1,\ldots,h-1\) have rank \(h-1\), and adjoining either endpoint row gives an invertible \(h\times h\) matrix. This also covers \(h=1\), where there are no vanishing constraints.

Every relation \(f\) on \(W_t\) annihilates \(D!\) times the coefficient of the horizontal log monomial \(\xi_x^D\) in each local factor in G. Apply to these equations the linear combination with weights \(\omega_\lambda\) from (3). This functional on a site \((x',j,z')\) is \(w_j\chi_x^{x'}\chi_z^{z'}(x')^D\), by truncated exponential evaluation. It annihilates **every** intermediate site, regardless of the size of the intermediate slices. Since \(\chi_x^t=1\), the resulting constraint is \(\Psi_f(t)=0\) for the polynomial
\[
 \begin{split}
 \Psi_f(T)={}&w_0\sum_{a,b} f_{(a,0,b)}\,\chi_x^a\chi_z^b\,a^D\\
            &+w_h\sum_{a,b} f_{(a+tb,h,b)}\,\chi_x^a\chi_z^b\,(a+Tb)^D .
 \end{split}                                                \tag{4}
\]
Both sums have the fixed index range \(0\le a,b\le L\). In (4) the endpoint coefficients of the given array f are fixed while T varies.

For an **integer** array f, all coefficients of (4) are in one fixed number field. In a fixed rational basis, and after clearing a common constant denominator of the coefficient forms, every coordinate polynomial has integer coefficients bounded by \(C\|f\|_\infty\) for a fixed \(C\ge1\), because the endpoint index range is fixed. If \(\Psi_f\not\equiv0\), select one nonzero coordinate polynomial. Its root t has modulus at most \(1+C\|f\|_\infty\). Thus for \(t>2\), all integer relation vectors of norm at most \(t/(2C)\) lie in the real linear subspace
\[
              E_t=\{f\in\ker_{\mathbb R}P_{W_t}:\Psi_f\equiv0\}. 
\]
It matters that (4) ignores the possibly growing interior supports; the constant C is independent of t.

We verify that \(E_t\) is proper by constructing a relation over \(\mathbb C\). Let \(g\in B\) have at \(\chi\) the single top log term \(\xi_z^D\), and be zero at every other horizontal support. On any component over \(\chi\) of smaller order it vanishes. For each integer \(j\), the monomials on the interpolated box at height j span \(y^j B\): the elements \(x\) and \(x^{jt/h}z\) and their inverses generate B, and their powers through \(\dim B-1\) suffice by their minimal polynomials with nonzero constant terms. In particular choose coefficients on this box with observation \(c_j y^j g\). Choose \((c_0,\ldots,c_h)\) to be the coefficients of \(\prod_{\lambda\in G}(Y-\eta_\lambda)\). Both endpoints are nonzero. Multiplying a top term by \(y^j\) on the factors in G only scales it by \(\eta_\lambda^j\), since the remaining terms have total degree beyond the cutoff. All the other factors vanish. Hence combining these arrays on the actual slices gives a true complex relation. At any point in G, its top slice has \(z^D\) moment, including its horizontal phase, exactly \(c_h D!\), by the chosen horizontal top log term (before the factor \(y^h\)). The top moment is unchanged by reindexing the x-shear. Therefore its coefficient of \(T^D\) in (4) is \(w_h c_h D!\ne0\), since \(D\ge1\) and the bottom term is constant in T. This relation is not in the complexification of \(E_t\). Because the original observation matrix is rational, its complex kernel is the complexification of its real kernel. Thus \(E_t\) is proper.

As in Section 3, take a real vector in the kernel whose norm and distance to \(E_t\) both equal \(t/(4C)\), using the quotient norm. Integer relation vectors in \(E_t\) are at distance at least \(t/(4C)\); the others have norm greater than \(t/(2C)\) and the triangle inequality gives the same lower bound. Therefore \(\rho(W_t)\ge t/(4C)\) along the chosen arithmetic progression. This proves the obstruction regardless of the number of support points or the differing jet orders.

For \(s>3\) restrict the exponent windows to the first three axes. The subalgebra generated by their coordinate variables has the projected geometric support; its local full-jet order is the maximum over the points with the same projection, by the same truncation argument used for B. A positive order therefore survives. Apply the three-dimensional obstruction to this subalgebra. Its observation kernels are unchanged by inclusion into the original algebra, and the embedded windows are lattice convex in \(\mathbb Z^s\). This proves the higher-dimensional necessity.

## 7. A quantitative single-point example

In dimension three take the bottom lattice triangle with sites \((0,0,0),(1,0,0),(0,1,0)\) and at height 1 the primitive segment from \((0,0,1)\) to \((t,1,1)\). The convex hull has precisely these five sites: no other integer height occurs, and the two slices have exactly the listed sites. For mass and first moments the relation lattice is generated by
\[
                       (t+1,-t,-1,-1,1)
\]
in the displayed order. The rank is one, primitivity follows from an endpoint coefficient of modulus one, and the radius is exactly \((t+1)/2\).

For all moments of total degree at most D, with fixed \(D\ge1\), use the same height-one construction with bottom sites \((a,b,0)\) for \(a,b\ge0,\ a+b\le D\), and top sites \((it,i,1)\), \(0\le i\le D\), where t is a positive integer. Again the sites of the convex hull are exactly those prescribed. On heights 0 and 1 the restrictions of a polynomial of degree at most D have the form \(p(x,y)\) and \(p(x,y)+q(x,y)\), with \(\deg p\le D\), \(\deg q\le D-1\); every such pair is obtained by \(p+zq\). The top coefficients of a relation therefore annihilate all degrees below D along the progression, hence are a scalar multiple of the order-D finite-difference vector \(((-1)^{D-i}\binom Di)_{i=0}^D\). Once these coefficients are chosen, the full degree-D conditions determine the bottom coefficients uniquely. In the basis \(\binom{x}{a}\binom{y}{b}\) over \(a+b\le D\), the bottom evaluation matrix is unitriangular in a total-degree order (or its transpose), so integral top coefficients give integral bottom coefficients. Thus the full kernel again has a primitive rank-one generator, with top endpoints of modulus one. Applied to \(x^D\), its top sum is \(D!t^D\). The finitely many fixed bottom weights are bounded, so the generator has height at least \(c_D t^D\) for some \(c_D>0\). The exact radius is half its height and is unbounded. In \(s>3\) place these windows in the first three coordinates, fixing the rest to zero.

Finally, in the quotient at the identity by \(\mathfrak m^{D+1}\), the class of \(X^u\) has log-jet coordinates \(u^\alpha/\alpha!\) for \(|\alpha|\le D\) by the truncated exponential, exactly the moment configuration used above. If there is one geometric support point defined over \(\mathbb Q\), that point has rational coordinates because all Galois conjugates must coincide. Its rational torsion coordinates are signs. At that point, changing signs of input coordinates by the factors \(\lambda^u\) is an isometry of the coefficient lattice and takes the full jet observations to those at the identity. This gives the sharper lower bound of order \(t^D\) for a single full jet in this separate width-one construction; the phase-filtered proof in Section 6 is what establishes the general classification.
