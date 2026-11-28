# Multivariate lattice specialization: stable Plücker content and exact degeneration curves

## 1. Intrinsic specialization and the main theorem

Set \(R=\mathbb Q[T_1,\ldots,T_m]\), \(K=\mathbb Q(T_1,\ldots,T_m)\), with \(m\ge1\), and let \(W\subset K^n\) be an \(r\)-dimensional subspace, \(1\le r<n\). Choose a nonzero Plücker vector for \(W\), clear its rational-function denominators, then divide out every common polynomial factor and the common content of its rational integer coefficients. The resulting vector
\[
 P=(P_I)_{|I|=r}\ \in\ \bigwedge^r \mathbb Z[\mathbf T]^n
\]
has no common nonunit factor in \(\mathbb Z[\mathbf T]\). We call it the primitive polynomial Plücker vector. It is unique up to sign: two such vectors differ by a factor in \(K^*\); the polynomial valuations at irreducibles force the factor to be in \(\mathbb Q^*\), and the overall integer content then determines its magnitude. Only this intrinsic normalization is used. Multiplying a matrix of generators by a common polynomial may change its raw minors and its rank at some values, without changing \(P\).

Let \(B\subset\mathbb A^m_{\overline{\mathbb Q}}\) be the common zero set of the \(P_I\), the affine base locus. At \(\mathbf t\in\mathbb Z^m\) with \(P(\mathbf t)\ne0\), the Plücker relations yield a rational \(r\)-plane \(W_{\mathbf t}\). If a matrix describing the generic \(W\) retains rank \(r\) there and its coefficients are defined there, this is its row space. In general \(P\) defines the specialization independently, wherever it is nonzero. Put
\[
 g(\mathbf t)=\gcd_I |P_I(\mathbf t)|,\qquad
 L_{\mathbf t}=W_{\mathbf t}^{\perp}\cap\mathbb Z^n.
\]
Here orthogonality is for the ordinary coordinate dot product; the covolume is in the real span with its induced Euclidean measure. Write \(D=\max_I \deg P_I\) and \(P_D\) for the tuple of degree-\(D\) homogeneous parts.

**Theorem.**

1. The following are equivalent: \(B\) is empty; the \(P_I\) generate \(R\); \(g(\mathbf t)\) is bounded over the defined integer specializations; \(W\) is the span of the first \(r\) columns of a polynomial matrix in \(\operatorname{GL}_n(R)\). In this case \(g(\mathbf t)\) is exactly periodic in all coordinates modulo one integer. In a fixed rational-polynomial frame for \(W_{\mathbf t}^\perp\), the coordinate lattices of \(L_{\mathbf t}\) are likewise exactly periodic, with no restriction on the number or relative growth of the parameters.
2. If \(B\ne\varnothing\), choose any closed point represented by \(\boldsymbol\alpha\in B(\overline{\mathbb Q})\), let \(E=\mathbb Q(\alpha_1,\ldots,\alpha_m)\), \(d=[E:\mathbb Q]\), and \(e=\min_I\operatorname{ord}_{\boldsymbol\alpha}P_I\) (the least nonzero total Taylor degree at that point; an identically zero entry has infinite order). For every fixed residue class \(\mathbf a\bmod M\), \(M\ge1\), and every nonempty open cone \(\mathcal C\subset\mathbb R^m\), there is an integer-polynomial curve \(\boldsymbol\gamma(T)\) of degree \(d\) and a primitive irreducible polynomial \(f(T)\in\mathbb Z[T]\) of degree \(d\) such that:
   * \(\boldsymbol\gamma(t)\equiv\mathbf a\bmod M\) and \(\boldsymbol\gamma(t)\in\mathcal C\) for all large positive integers \(t\);
   * \(\boldsymbol\gamma(t)\) is defined for Plücker specialization for such \(t\), and exactly
     \[
       g(\boldsymbol\gamma(t))=|f(t)|^e H(t)
     \]
     with \(H(t)\) a positive bounded periodic function of \(t\);
   * \(\|\boldsymbol\gamma(t)\|_2\asymp t^d\), \(\|P(\boldsymbol\gamma(t))\|_2\asymp t^{dD}\), and \(\operatorname{covol} L_{\boldsymbol\gamma(t)}\asymp t^{d(D-e)}\), with an exact positive asymptotic constant on each residue of \(H\).

An open cone here is a nonempty open subset invariant under multiplication by positive reals; no convexity assumption is needed. Part 2 realizes the ordinary point order \(e\), not a claim that no higher-order contact or stronger degeneration is possible on other curves. Part 1 removes the arithmetic coefficient-lattice variation beyond fixed residues; it is not a claim about uniform multivariate growth of norms or radii.

## 2. Why primitive content is a covolume denominator

At a specialization with \(P(\mathbf t)\ne0\), the row lattice \(W_{\mathbf t}\cap\mathbb Z^n\) is saturated in \(\mathbb Z^n\). Indeed, if an integral nonzero multiple of an integer vector belongs to the rational subspace, that vector belongs to it. A basis of a saturated lattice extends to a basis of \(\mathbb Z^n\), by the Smith normal form. Its exterior product is therefore primitive in the integer exterior space and has Plücker direction \(P(\mathbf t)\). Up to sign it is exactly \(P(\mathbf t)/g(\mathbf t)\). Hodge star takes a primitive integral exterior vector to a primitive integral exterior vector because it just signs and permutes the entries in the standard coordinate wedges. It also takes this decomposable direction to the orthogonal plane and preserves Euclidean norm. Applying the same primitive assertion to \(L_{\mathbf t}\) gives
\[
          \operatorname{covol} L_{\mathbf t}=\frac{\|P(\mathbf t)\|_2}{g(\mathbf t)}.     \tag{1}
\]
This is the standard relation between primitive Plücker height and Euclidean sublattice covolume; the question is the behavior of the integer factor \(g\) under specialization.

## 3. No base point: exact periodic coordinates

Emptiness of \(B\) is equivalent to the unit-ideal condition by the Nullstellensatz, with contraction back to \(R\) (or ordinary ideal membership over \(\mathbb Q\)). Clearing coefficients in a Bézout identity gives an integer \(N>0\) and integer polynomials \(F_I\) with \(\sum_I F_I P_I=N\), up to changing the sign of a certificate. Thus \(g(\mathbf t)\) divides \(N\), and
\[
    g(\mathbf t)=\gcd\bigl(N,(P_I(\mathbf t))_I\bigr)
\]
is exactly a function of \(\mathbf t\bmod N\). Testing the unit ideal can be done before choosing any integer parameters, for instance by a Gröbner basis; no uniform complexity claim is needed.

We also give a global linear-algebraic formulation. For every nonzero \(P_I\) the \(I\)-coordinate projection on \(W\) is invertible and each omitted coordinate is a linear combination of the coordinates in \(I\) with coefficients signed quotients \(P_{I'}/P_I\). Write \(\Pi_I\) for the projector on \(W\) that uses those \(I\) coordinates of its input. This is defined over \(K\), and \(P_I\Pi_I\) has entries in \(R\). If \(\sum H_I P_I=1\) with \(H_I\in R\), then \(\Pi=\sum H_I P_I\Pi_I\) has entries in \(R\), takes vectors into \(W\), and is the identity on \(W\). In particular its restriction on \(R^n\) is idempotent, with image \(W\cap R^n\). Its image and complementary kernel are projective \(R\)-modules. Quillen–Suslin makes both free, so choosing their bases gives \(U\in\operatorname{GL}_n(R)\) with first \(r\) columns spanning \(W\).

Conversely, the exterior vector of the first \(r\) columns of any such \(U\) has maximal minors generating the unit ideal in \(R\): the first \(r\) rows of \(U^{-1}\) are a polynomial left inverse, and Cauchy–Binet yields an identity equal to 1. That exterior vector is already primitive over \(R\), hence is a nonzero rational constant times \(P\) by uniqueness. Thus \(P_I\) generate the unit ideal. This is the classical unimodular-frame mechanism from the unit maximal-minor condition, applied to an intrinsic Plücker vector rather than raw polynomial generators.

For clarity, let \(C(\mathbf T)\) be the last \(n-r\) columns of \(V=U^{-\top}\). They span \(W^\perp\) and after specialization \(W_{\mathbf t}^\perp\). The latter assertion follows either on a Plücker chart or because \(U(\mathbf t)\) is invertible at every \(\mathbf t\) (its polynomial determinant is a nonzero rational constant). Fix \(q>0\) so \(qV\) and \(qV^{-1}\) have integer-polynomial entries. If \(x=C(\mathbf t)c\in L_{\mathbf t}\), then \(c\in q^{-1}\mathbb Z^{n-r}\) by \(V^{-1}(\mathbf t)x\). Conversely, for \(a\in\mathbb Z^{n-r}\),
\[
 C(\mathbf t)a/q\in L_{\mathbf t}
       \quad\Longleftrightarrow\quad
 (qC(\mathbf t))a\equiv0\pmod{q^2}.                                    \tag{2}
\]
This describes the exact coefficient lattice, not only a bounded-index substitute, and its period divides \(q^2\) in each parameter. It uses no asymptotic ordering in parameter space.

## 4. Passing through a closed algebraic base point with a short integer curve

We first establish a degree bound for prescribing the closed point. Let \(\theta_0\) be an integral primitive element of \(E\) (take an ordinary primitive element and clear its denominators). Choose a positive integer \(q\) such that all
\[
 b_i=(\alpha_i-a_i)/M
\]
are rational polynomials in \(\theta_0\) of degree \(<d\) whose coefficient denominators divide \(q\). Set \(\beta=q\theta_0+1\) and \(\theta=\beta/q^d\). Both generate \(E\), and \(\beta\) is integral. On substituting \(\theta_0=(\beta-1)/q\), each \(b_i\) is \(B_i(\beta)/q^d\) for some \(B_i\in\mathbb Z[T]\) of degree \(<d\). Substituting \(\beta=q^d\theta\), the nonconstant terms are integer-polynomial terms in \(\theta\); only a multiple of \(1/q^d\) may remain.

Let the monic integer minimal polynomial of \(\beta\) have constant term \(c_0\). The norm of \(\beta=1+q\theta_0\) is \(1\bmod q\), so \(\gcd(c_0,q)=1\). (Expand the product over conjugates; the resulting elementary symmetric coefficients are integers.) Its relation after substituting \(q^d\theta\) reads \(c_0+q^d A(\theta)=0\) with \(A\in\mathbb Z[T]\) of degree \(d\). Choose integers \(u,v\) with \(u c_0+v q^d=1\); then \(1/q^d=v-u A(\theta)\). It follows that each \(b_i\) is an integer polynomial \(Q_i(\theta)\) of degree **at most \(d\)**. This degree bound does not require the original coordinates \(\alpha_i\) to be integral or the field to have a monogenic ring of integers.

Let \(f\in\mathbb Z[T]\) be the primitive irreducible polynomial of \(\theta\), with positive leading coefficient. It has degree \(d\) and is separable. Put \(\Gamma_0(T)=\mathbf a+M(Q_i(T))_i\), so \(\Gamma_0(\theta)=\boldsymbol\alpha\). Consider
\[
                \boldsymbol\gamma_{\mathbf v}(T)=\Gamma_0(T)+M f(T)\mathbf v,\qquad
                              \mathbf v\in\mathbb Z^m.                  \tag{3}
\]
These curves stay in the residue class at all integer arguments, have degree at most \(d\), and pass at each root of \(f\) through the corresponding conjugate of the original closed point. We now choose \(\mathbf v\) to control their entire pullback of the base ideal.

## 5. Exact contact, and no other roots

Since the \(P_I\) have no common polynomial divisor, their base locus has codimension at least two over \(\overline{\mathbb Q}\). One justification is that a height-one prime in the rational polynomial UFD is generated by an irreducible polynomial; if there were a common hypersurface over \(\overline{\mathbb Q}\), its finite Galois orbit would give a common hypersurface over \(\mathbb Q\). Thus \(m\ge2\) when \(B\ne\varnothing\).

Allow the parameter \(\mathbf v\) in (3) to vary over \(\overline{\mathbb Q}^m\). For \(T\) not a root of \(f\), the map \(\mathbf v\mapsto\boldsymbol\gamma_{\mathbf v}(T)\) is an affine bijection. Consequently the incidence
\[
 \{(z,\mathbf v): f(z)\ne0,\ \boldsymbol\gamma_{\mathbf v}(z)\in B\}
\]
is isomorphic to \((\mathbb A^1\setminus V(f))\times B\), via the change to the coordinates \((z,\boldsymbol\gamma_{\mathbf v}(z))\). Its dimension is at most \(m-1\). The closure of its projection to the \(\mathbf v\)-space has dimension at most this, so avoiding a proper algebraic closed set makes the curve miss every base point away from roots of \(f\).

At a root \(z_0\) of \(f\), the derivative \(\boldsymbol\gamma'_{\mathbf v}(z_0)=\Gamma_0'(z_0)+M f'(z_0)\mathbf v\) is an affine bijection in \(\mathbf v\). The minimum vanishing order of the entries of \(P\) is \(e\) at each conjugate point. Choose a nonzero order-\(e\) homogeneous Taylor part of one entry there; its evaluation at the derivative is not identically zero as a polynomial in \(\mathbf v\). Exclude its zero set for each of the finitely many roots of \(f\). Then all pullback entries vanish to order at least \(e\) and one vanishes to order exactly \(e\) at each root. The second assertion follows by expanding \(\boldsymbol\gamma_{\mathbf v}(z_0+s)=\boldsymbol\gamma_{\mathbf v}(z_0)+s\boldsymbol\gamma'_{\mathbf v}(z_0)+O(s^2)\); the coefficient of \(s^e\) is exactly the evaluation of that Taylor part. Combining the two exclusions, the gcd of the pullback polynomials over \(\mathbb Q[T]\) is \(f^e\) up to multiplication by a nonzero constant. This is an exact assertion, not just a divisibility lower bound.

The coefficient of \(T^d\) in (3) varies as an affine bijection in \(\mathbf v\). It can be required to lie in \(\mathcal C\) and not to annihilate \(P_D\), in addition to avoiding the previous algebraic closed sets. To justify an integer choice, pick a nonzero rational direction in the open cone and take boxes of side proportional to \(R\) around \(R\) times that direction, for large \(R\), which lie wholly in \(\mathcal C\). Under the inverse of the coefficient affine bijection their scaled boxes contain integer grids of arbitrary large side counts. Such grids cannot all lie in a fixed proper algebraic closed subset, by the elementary polynomial zero bound on grids (or repeated interpolation in each variable). Apply it to a nonzero polynomial vanishing on the finite union of excluded sets, including the condition \(P_D\) vanishes and the zero leading vector. This gives a single integer \(\mathbf v\) with all requirements. Denote its curve by \(\boldsymbol\gamma\) and its leading coefficient vector by \(c\ne0\).

By Gauss's lemma, since \(f^e\) is primitive, every quotient \(S_I(T)=P_I(\boldsymbol\gamma(T))/f(T)^e\) is an integer polynomial. The exact contact statement says the \(S_I\) have no common complex zero. A univariate Bézout identity, after clearing denominators, gives a fixed positive integer \(N'\) in their integer-polynomial ideal. Thus
\[
       g(\boldsymbol\gamma(t))=|f(t)|^e H(t),\qquad
       H(t)=\gcd\bigl(N',(S_I(t))_I\bigr)                                \tag{4}
\]
for all integers with \(f(t)\ne0\), and \(H\) is positive and periodic modulo \(N'\). In particular \(g\) is unbounded in every fixed residue class and open cone, proving the remaining direction in part 1. Since \(c\in\mathcal C\) and \(P_D(c)\ne0\), the curve eventually lies in that cone and
\[
 t^{-d}\boldsymbol\gamma(t)\longrightarrow c,\qquad
 t^{-dD}P(\boldsymbol\gamma(t))\longrightarrow P_D(c).
\]
By (1) and (4), along any residue on which \(H(t)=h\) the exact covolume asymptotic constant for \(t^{d(D-e)}\) is \(\|P_D(c)\|_2/(|\operatorname{lc}f|^e h)\). In terms of \(\|\boldsymbol\gamma(t)\|_2\), the observed polynomial degree is \(D-e\), losing precisely the realized ordinary local order \(e\).

The unstable case is not confined to powers of finitely many primes. The nonconstant \(f\) has infinitely many prime divisors of its values: otherwise, if the only primes were in a finite set, choose \(t_0\) with \(f(t_0)\ne0\) and a progression step \(A\) equal to \(|f(t_0)|\) times the product of those primes. The integer-polynomial quotient \(f(t_0+A k)/f(t_0)\) is congruent to one at each of those primes and has absolute value greater than one for large \(k\), a contradiction. For infinitely many of these primes the polynomial has a simple root modulo \(p\), after disregarding the leading coefficient and discriminant divisors. The root then lifts by Hensel's lemma modulo every \(p^h\). Taking arbitrarily large integer representatives yields unbounded \(p\)-adic exponents in (4) separately for each such prime, on the same fixed curve, still within the prescribed congruence class and cone.

## 6. A typical joint covolume law

Here is a contrasting statement about typical parameters, using the classical large-prime sieve. Fix the same congruence class \(\mathbf a\bmod M\), and a bounded Jordan-measurable set \(\Omega\subset\mathbb R^m\) of positive volume. Sample integer vectors \(\mathbf t\equiv\mathbf a\bmod M\) uniformly with \(\mathbf t/B_0\in\Omega\) as \(B_0\to\infty\), ignoring parameters where \(P(\mathbf t)=0\). This exceptional set has density zero, because it is in the vanishing set of a nonzero polynomial. Let \(X\) have the uniform distribution on \(\Omega\). For each prime \(p\), independently sample \(U_p\) with Haar distribution on \(\mathbf a+p^{v_p(M)}\mathbb Z_p^m\); take the whole \(\mathbb Z_p^m\) when \(p\nmid M\). Put
\[
     G=\prod_p p^{\,\min_I v_p(P_I(U_p))}.
\]
This is a finite positive integer almost surely. Then
\[
 \left(\frac{\mathbf t}{B_0},g(\mathbf t),\frac{\operatorname{covol} L_{\mathbf t}}{B_0^D}\right)
     \ \Longrightarrow\
 \left(X,G,\frac{\|P_D(X)\|_2}{G}\right),                               \tag{5}
\]
with \(X\) independent of \(G\). The gcd distribution in this assertion is classical; the joint form records explicitly the geometric scale and the arithmetic factor for this observation family.

Here are the details. If the tuple contains a nonzero constant, its prime support is a fixed finite set. Otherwise choose two integer linear combinations \(F_1,F_2\) of the \(P_I\) that are relatively prime over \(\mathbb Q[\mathbf T]\): take a nonzero entry and, to find the second combination, avoid the finitely many proper linear subspaces whose combinations are divisible by one of its irreducible factors. If the chosen entry is constant, the preceding simpler case applies. For large \(p\) the common zero locus of this pair modulo \(p\) has codimension at least two, so the probability of a nonzero \(p\)-adic exponent is \(O(p^{-2})\); see the same geometric bound in Poonen's sieve proof. Each local exponent is finite almost surely because the zero set of a nonzero polynomial has Haar measure zero. The first Borel–Cantelli lemma makes the product finite almost surely.

For finitely many primes and bounded valuation cutoffs, the constraints on \(\mathbf t\) are fixed congruences. Chinese remaindering and the lattice Riemann-sum limit on \(\Omega\) give joint convergence to independent local residues and \(X\). The exceptional primes larger than a cutoff may be removed uniformly in limiting density, using Poonen's large-prime lemma on \(F_1,F_2\). Indeed the sampling region lies in an ordinary box of size \(O(B_0)\), and its count in the chosen class is asymptotic to \((\operatorname{vol}\Omega)B_0^m/M^m\); conditioning on it therefore changes the vanishing upper-density bound only by a fixed factor. If the box is not in the positive orthant, apply the lemma after the finitely many coordinate-sign changes and discard coordinate hyperplanes of density zero. For each fixed finite set of primes the finite-cutoff errors for their valuation exponents tend to zero as the cutoffs increase, by the local zero-measure observation. Truncating both ways proves the asserted joint convergence of \((\mathbf t/B_0,g(\mathbf t))\) to \((X,G)\). Finally \(B_0^{-D}P(\mathbf t)-P_D(\mathbf t/B_0)\) tends to zero uniformly on the bounded region, and (1) proves (5). We do not infer convergence of unbounded empirical moments from this weak limit.

## 7. An exact degree-two fixture

For example take the plane generated in \(K^4\) by \((0,1,0,0)\) and \((2x^2-1,0,(x-y)^2,0)\). Its two nonzero primitive Plücker entries, up to sign, are \(2x^2-1\) and \((x-y)^2\); the base points have \(x=y=\pm1/\sqrt2\), degree \(d=2\), and ordinary contact order \(e=1\). Put \(z=1+2t\), \(f(t)=2z^2-1=8t^2+8t+1\), and let \(x=z+2f(t),\,y=z+4f(t)\). This curve visits the positive quadrant, stays in the odd-odd class, and exactly
\[
 (2x^2-1,(x-y)^2)=\bigl(f(1+8z+8f),\,4f^2\bigr).
\]
The reduced content is \(\gcd(1+8z+8f,4f)\). It is odd, and every common divisor with \(f\) divides \(1-64z^2\equiv-31\) modulo \(f\). Divisibility by \(31\) occurs precisely when \(z\equiv27\bmod31\), that is \(t\equiv13\bmod31\). Thus the content is \(|f|\) times \(31\) on that residue and \(|f|\) otherwise; the specialization has a real periodic factor in addition to its exact forced growth. For comparison, the primitive row \((x,2)\) has no affine base point, but its content still exhibits the bounded parity factor \(\gcd(x,2)\).
