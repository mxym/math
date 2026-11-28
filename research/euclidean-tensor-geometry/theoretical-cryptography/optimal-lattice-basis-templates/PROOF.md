# Optimal finite templates for specialised saturated lattice bases

## 1. Statement

Fix integers \(m,n,r\ge1\) with \(r\le n\). Put \(R=\mathbb Q[T_1,\ldots,T_m]\) and \(F=\operatorname{Frac}(R)\). Let \(S\subset F^n\) be a rational \(r\)-plane, and \(M=S\cap R^n\) its saturated polynomial module. Write \(P=(P_I)\) for the primitive integral polynomial Plücker vector of \(S\): remove the common polynomial divisor over \(\mathbb Q\), clear coefficient denominators, and remove their joint integer content. Thus \(P\) is unique up to sign; its coordinates have no common nonconstant factor. For \(\mathbf t\in\mathbb Z^m\) with \(P(\mathbf t)\ne0\), the plane \(S_{\mathbf t}\subset\mathbb Q^n\) is defined by \(P(\mathbf t)\), and put
\[
 L_{\mathbf t}=S_{\mathbf t}\cap\mathbb Z^n,\qquad
 g(\mathbf t)=\gcd_I P_I(\mathbf t)>0 .
\]
The Plücker relations are polynomial identities, so this definition of the plane is valid at every nonzero specialisation. We ignore the exceptional parameters \(P(\mathbf t)=0\).

A template is an \(n\)-by-\(r\) matrix of fixed rational functions in the \(T_i\). It succeeds at \(\mathbf t\) if all entries are defined there and its column list is a \(\mathbb Z\)-basis of \(L_{\mathbf t}\). A catalogue succeeds where at least one template succeeds; it is finite and fixed independently of the size of the parameter window. It does not get to compute a new basis by a parameter-dependent algorithm.

For densities one can use \([-X,X]^m\cap\mathbb Z^m\), or condition on any fixed integer congruence class and use any dilate \(X\Omega\) of a bounded Jordan-measurable set of positive volume. Limits below are relative to that window and class. Let \(G\) be the limiting distribution of the positive integer \(g(\mathbf t)\) in the chosen window and class. Each atom of this distribution corresponds to a value attainable at a nonexceptional parameter in the class; the distribution and its support can depend on the class but not on \(\Omega\).

**Theorem.** Under these definitions:

1. If \(M\) is not free over \(R\), every fixed finite catalogue succeeds on at most \(O(X^{m-1}(\log(2+X))^C)\) parameters in a box of radius \(X\), for some constant \(C\) depending on the catalogue and \(P\). In particular its limiting success fraction is zero. For polynomial templates the bound is \(O(X^{m-1})\).
2. If \(M\) is free, for every positive integer \(g_*\) there is a **single** rational-coefficient polynomial template that succeeds at all nonexceptional parameters with \(g(\mathbf t)=g_*\), and nowhere else among nonexceptional parameters. With an integral polynomial basis of \(M\) available, the construction is effective. For fixed dimensions, its degree is bounded by the degree of that basis plus a fixed power of the numerical auxiliary index used in the proof; this is not a bit-polynomial claim in that index.
3. Consequently, in the free case the largest limiting success fraction for catalogues with at most \(k\) fixed rational-function templates is exactly the sum of the \(k\) largest atom masses of \(G\), omitting nonexistent atoms. All fixed catalogues have limiting success fractions in the stated windows. A finite catalogue succeeding everywhere on a congruence class of nonexceptional parameters exists if and only if the primitive \(P\) has no common affine zero over \(\overline{\mathbb Q}\). In that case the least number of templates is exactly the number of distinct attained gcd values in that class. If \(M\) is free but \(P\) has a common affine zero, one can get arbitrarily close to success fraction one, but no fixed finite catalogue reaches it in any such class.

In dimension \(m\le2\) the saturated module is always free, so only the second arithmetic distinction matters. This can fail already for \(m=3\), even on a set of lattice planes whose primitive gcd equals one with positive density.

The two obstructions are separate. Freeness determines whether even positive-density exact basis templates are possible. The distribution of specialisation content determines how many templates are needed when they are possible. In particular, merely finding a rational basis, or a polynomial full-rank column list, does not give an exact saturated integer basis after specialising.

## 2. Integrality is sparse for a nonpolynomial entry

We prove a scalar bound to control arbitrary rational-function templates. For a fixed \(f\in\mathbb Q(\mathbf T)\setminus R\), the number of \(\mathbf t\in[-X,X]^m\cap\mathbb Z^m\) at which \(f\) is defined and integer is
\[
 O_f\bigl(X^{m-1}(\log(2+X))^{C_f}\bigr).
 \tag{1}
\]
Write \(f=A/B\) with coprime integral polynomials over \(\mathbb Q\), \(B\) nonconstant. A fixed unimodular integer shear lets one assume that the leading coefficient of \(B\) in the last coordinate is a nonzero constant, and that its degree in that coordinate is positive. Indeed evaluate its highest homogeneous part at a vector \((a_1,\ldots,a_{m-1},1)\) where that part is nonzero and use this vector as the last shear column. The original box is contained in a box of radius \(O_f(X)\) in these new coordinates. Over the rational function field on the first \(m-1\) variables, \(A,B\) have no common factor of positive last-coordinate degree. Clearing denominators in a univariate Bézout relation gives
\[
 U A + V B = D(T_1,\ldots,T_{m-1})
\]
with polynomial integral \(U,V,D\), \(D\ne0\). On a base slice where \(D(\mathbf b)\ne0\), integrality forces \(B(\mathbf b,T_m)\) to take a signed divisor of \(D(\mathbf b)\), and each value has at most \(\deg B\) roots because the leading coefficient is fixed. A reduced denominator zero cannot be repaired by choosing another polynomial fraction with nonvanishing denominator: the reduced denominator divides any such other denominator over \(R\). The slices \(D(\mathbf b)=0\) yield at most \(O(X^{m-1})\) parameters by elementary lattice-point polynomial zero counting. This zero count follows by induction in the number of variables, splitting the fibres where a leading coefficient vanishes. If \(m=1\) the base is a point and \(D\) is a nonzero constant.

For clarity, the weak polylogarithmic divisor mean needed here admits an elementary uniform-in-box proof for every fixed nonzero integral polynomial \(D\). In \(\ell\) variables it is
\[
 \sum_{\substack{\|\mathbf b\|_\infty\le X\\ D(\mathbf b)\ne0}}
        \tau(|D(\mathbf b)|)\ll_D X^\ell(\log(2+X))^{C_D}.
 \tag{2}
\]
Constants or zero variables need no argument. Otherwise enlarge and shear the box as above so the leading coefficient of \(D\) in some variable is the fixed nonzero integer \(c\) and its degree \(d\) is positive. For \(1\le N\le X^{D_0}\) (here \(D_0\) is any fixed sufficiently large exponent), group the prime factors at most \(X\), with multiplicity, into products at most \(X\), adding factors greedily until the next one does not fit. Two successive full groups have product greater than \(X\), since the first prime of the second group already did not fit. Pairing disjoint adjacent groups proves that their number is at most \(2D_0+1\). The primes exceeding \(X\) have at most \(D_0\) factors with multiplicity, contributing divisor function at most \(2^{D_0}\). Submultiplicativity of \(\tau\) and bounding every group by the largest give, for some fixed integer \(H\),
\[
 \tau(N)\le 2^{D_0}\sum_{\substack{q\mid N\\q\le X}}\tau(q)^H .
\]
For large \(X\) this applies uniformly to \(|D(\mathbf b)|\) in the enlarged box. If \(\rho(q)\) counts zeros of \(D\) modulo \(q\) in \(\ell\) variables, the number of points with \(q\mid D(\mathbf b)\) is \(O(X^\ell\rho(q)/q^\ell)\) for \(q\le X\). Including zeros of \(D\) in this congruence upper bound is harmless.

For \(p\nmid c\), fix the first \(\ell-1\) coordinates and regard the last-coordinate polynomial over \(\overline{\mathbb Q}_p\). A root modulo \(p^\nu\) lies at \(p\)-adic distance at most \(p^{-\nu/d}\) from at least one algebraic root, by factoring the polynomial and summing valuations. For each such algebraic root the possible integral arguments all lie in one class modulo \(p^{\lceil\nu/d\rceil}\), by the ultrametric inequality and integral valuations of differences. Hence
\(\rho(p^\nu)/p^{\ell\nu}\le d\,p^{-\lceil\nu/d\rceil}\).
For the finitely many \(p\mid c\) the same argument holds with \(\nu-v_p(c)\) in place of \(\nu\) when this is positive, and one uses the trivial bound otherwise. The CRT and the preceding estimates bound the sum in (2), divided by \(O(X^\ell)\), by an Euler product over \(p\le X\), whose local factors are
\[
 1+\sum_{\nu\ge1}(\nu+1)^H{\rho(p^\nu)\over p^{\ell\nu}}
      =1+O_{H,d}(1/p)
 \quad(p\nmid c).
\]
This follows by grouping \(\nu\) with the same \(\lceil\nu/d\rceil\) and summing the geometric series with polynomial weights. The finitely many bad factors are bounded. The usual upper bound \(\sum_{p\le X}1/p\le\log\log(2+X)+O(1)\) gives (2), and hence (1). Throughout, the base and all polynomial parameters are fixed. No uniform log exponent or optimal divisor asymptotic is asserted. A logarithmic loss is necessary in general for rational templates: over the constant plane \(\mathbb Q^2\), the determinant-one shear with upper-right entry \(x/y\) is an integer basis in \(1\le x,y\le X\) precisely when \(y\mid x\), giving \(X\log X+O(X)\) successful parameters.

## 3. What one polynomial template can cover

The wedge of an integral basis of \(L_{\mathbf t}\) is precisely \(\pm P(\mathbf t)/g(\mathbf t)\): the primitive integral Plücker vector of a rational plane is the wedge of a basis of its saturated integer lattice. Equivalently the gcd of the maximal minors is the index of an integral column lattice in its saturation, by Smith normal form.

A polynomial template \(B'(\mathbf T)\in R^{n\times r}\) either has zero wedge identically, or has wedge \(Q\) of generic rank \(r\). If \(Q\) and \(P\) are not proportional over \(F\), a nonzero polynomial cross-minor \(Q_I P_J-Q_J P_I\) vanishes at every successful parameter. Such a template is confined to \(O(X^{m-1})\) points. Otherwise \(Q=c(\mathbf T)P\) and \(c\in R\): a denominator prime of the proportionality scalar would divide all \(P_I\) in the UFD \(R\), which is impossible. Equality of plane wedges puts every column of \(B'\) in \(M\).

At a successful parameter one has \(\lvert c(\mathbf t)\rvert=1/g(\mathbf t)\le1\). If \(c\) is nonconstant, the values of \(c(\mathbf t)\) with that bound are in a fixed finite rational grid; each such level is the zero set of a nonzero polynomial. Again these parameters are \(O(X^{m-1})\). If \(c\) is a nonzero constant, the columns of \(B'\) freely generate \(M\): for any \(v\in M\) express \(v=B' u\) over \(F\), and for each \(r\)-row chart apply Cramer's rule. The reduced denominator of every coordinate of \(u\) divides every nonzero maximal minor \(cP_I\) in \(R\). Their gcd is a unit, so \(u\in R^r\). This proves the algebraic obstruction in the theorem. Together with (1) it also proves its quantitative sparse bound for arbitrary fixed rational-function templates in the nonfree case.

In the constant-scalar case, success at a nonexceptional parameter is exactly the conjunction of \(g(\mathbf t)=1/\lvert c\rvert\) and integrality of all entries of \(B'(\mathbf t)\). (An integral list of that wedge has index one.) Thus it can meet only one gcd stratum; the integrality test is a fixed set of congruence classes after clearing coefficient denominators. This will give both an upper bound and the existence of the limiting success probability for any fixed catalogue.

## 4. One template for the whole gcd stratum

Suppose \(M\) is free and pick a polynomial basis, then clear its numeric coefficient denominators to get an integer polynomial column matrix \(B\). Clearing a nonzero rational scalar does not change the basis property over \(R\). Its wedge is \(c_B P\) for a nonzero integer \(c_B\). To see the scalar is constant, localise the saturated module \(M\) at each irreducible polynomial prime of \(R\). This is a saturated submodule of a free module over a DVR and hence an integral direct summand there; its basis wedge is primitive there. The polynomial scalar consequently has no irreducible factor. Its rational constant is integral after the numeric clearing because the coefficient content of \(P\) is one.

Fix \(g_*\), put \(q=|c_B|g_*\), and consider parameters with \(g(\mathbf t)=g_*\). Then \(B(\mathbf t)\) has rank \(r\) and its integer columns span an index-\(q\) sublattice of \(L_{\mathbf t}\). In its coefficient coordinates, the superlattice of \(\mathbb Z^r\) is
\[
 H_{\mathbf t}=\{u\in\mathbb Q^r:B(\mathbf t)u\in\mathbb Z^n\},\qquad
 [H_{\mathbf t}:\mathbb Z^r]=q.
 \tag{3}
\]
For a prime \(p\) write \(H_{\mathbf t,p}\) for the analogous lattice over \(\mathbb Q_p\). At \(p\nmid q\) it is \(\mathbb Z_p^r\). If \(p^s\Vert q\), its index over \(\mathbb Z_p^r\) is \(p^s\) and it is contained in \(p^{-s}\mathbb Z_p^r\). Thus it only depends on \(B(\mathbf t)\bmod p^s\), hence on \(\mathbf t\bmod p^s\). In making the catalogue one can examine every such residue, form the lattice restricted to \(p^{-s}\mathbb Z_p^r\), and keep the classes giving index \(p^s\); all true stratum parameters meet one kept class at each \(p\).

For each kept residue \(\rho\) at \(p\), let \(H\) be an integer triangular Hermite basis matrix (columns) for
\[
 \{v\in\mathbb Z^r:B(\rho)v\equiv0\bmod p^s\}.
\]
It has positive diagonal and determinant \(p^{(r-1)s}\), since \(p^{-s}H\) spans the local lattice of index \(p^s\) over \(\mathbb Z_p^r\). Put
\[
 \Lambda_0=\operatorname{diag}(1/q,1,\ldots,1),\qquad
 \Lambda_{p,\rho}=p^{-s}H\operatorname{diag}(p^s/q,1,\ldots,1).
\]
This rescaling of the first column is by a \(p\)-adic unit, so its columns are still a local basis, but now the exact rational determinant is \(1/q\). The relative matrix
\[
 V_{p,\rho}=\Lambda_{p,\rho}\Lambda_0^{-1}
           =H\operatorname{diag}(1,p^{-s},\ldots,p^{-s})
 \tag{4}
\]
has determinant one, entries in \(\mathbb Z[1/p]\), all entry valuations at least \(-s\), and a triangular form with diagonal powers of \(p\). The use of the local basis separately at each prime is essential; no selector for the congruence of \(\mathbf t\) simultaneously at *all* primes is demanded at a single \(p\).

For \(r=1\), (3) is \(q^{-1}\mathbb Z\), so \(B/q\) works for all parameters in the stratum. If \(q=1\), \(B\) itself works in every rank. Otherwise assume \(r\ge2\). Decompose (4) into elementary transvections over \(\mathbb Z[1/p]\). Here no general elementary-generation theorem over that ring is needed: eliminate the triangular unipotent part with a fixed number of row additions, and the remaining determinant-one diagonal matrix is a product of two-coordinate diagonals \(D(a)=\operatorname{diag}(a,a^{-1})\) with \(a\) a power of \(p\). Each \(D(a)\) is \(W(a)W(-1)\), with
\[
 W(a)=(I+aE_{12})(I-a^{-1}E_{21})(I+aE_{12}).
\]
Let \(V_{p,\rho}(X)\) be the product obtained by multiplying every transvection coefficient by the same scalar indeterminate \(X\). It has determinant identically one, \(V_{p,\rho}(0)=I\), \(V_{p,\rho}(1)=V_{p,\rho}\). Its coefficients are in \(\mathbb Z[1/p]\) and their \(p\)-adic valuations are bounded below by \(-K_r s\) for a dimension-dependent integer \(K_r\). Indeed every HNF pivot is a power of \(p\) at most \(p^{(r-1)s}\), the initial entry valuations in (4) are at least \(-s\), and taking the diagonal ratios or eliminating the unipotent part uses only a bounded number of products, sums, and inverses of diagonal powers with exponent \(O_r(s)\). The degree of this deformation is bounded in \(r\).

We now realise local class switches by rational polynomials that take integer values at all integer arguments. For \(p^s\Vert q\), in each coordinate take the specified digits \(d_j\) of \(\rho\) in base \(p\) and form the product of
\[
               1-\bigl(\tbinom{T_i}{p^j}-d_j\bigr)^{p-1},
               \qquad 0\le j<s,
\]
over all coordinates and digits. Its value is \(1\bmod p\) on the class and zero elsewhere. In fact \(\binom{t}{p^j}\bmod p\) is the \(j\)-th base-\(p\) digit of the residue of \(t\) modulo \(p^s\), by expansion of \((1+X)^t\bmod p\) for a nonnegative representative. The congruence is periodic for all (even negative) integers, since Vandermonde's identity for \(\binom{t+p^s}{p^j}\) has all additional terms divisible by \(p\). Taking a power at least \(E_p\) and divisible by \(\varphi(p^{E_p})\) yields \(1\) or \(0\bmod p^{E_p}\) as appropriate. Finally multiply by a fixed integer CRT coefficient, equal to \(1\bmod p^{E_p}\) and to \(0\bmod p'^{\,2v_{p'}(q)+1}\) at every other \(p'\mid q\). Denote the resulting integer-valued polynomial by \(I_{p,\rho}(\mathbf T)\). The feature that its values are integral at every integer tuple, despite rational polynomial coefficients, prevents new bad primes.

Take \(E_p=(K_r+2)s+1\) and set
\[
 V(\mathbf T)=\prod_{p,\rho} V_{p,\rho}\bigl(I_{p,\rho}(\mathbf T)\bigr),
       \qquad U(\mathbf T)=V(\mathbf T)\Lambda_0 .
 \tag{5}
\]
Fix any order of the product; all factors have determinant identically one. At an actual stratum parameter \(\mathbf t\), and at \(p^s\Vert q\), the factor for its true \(p\)-residue is congruent entrywise to \(V_{p,\rho}\) modulo \(p^{2s+1}\); all other factors are congruent to \(I\) modulo \(p^{2s+1}\). For factors belonging to \(p\), the loss of precision is at most \(K_r s\) from their coefficients. Those belonging to a different prime have \(p\)-integral coefficients, so the CRT suppression alone suffices. Multiplication on both sides by products of matrices \(\equiv I\bmod p^{2s+1}\) loses at most \(s\) further powers because entries of the target \(V_{p,\rho}\) have valuation at least \(-s\). Thus \(V(\mathbf t)-V_{p,\rho}\) has entries in \(p^{s+1}\mathbb Z_p\), and
\[
     U(\mathbf t)-\Lambda_{p,\rho}\in p\,\mathbb Z_p^{r\times r}.
\]
Since \(\Lambda_{p,\rho}^{-1}\) is \(p\)-integral (the local lattice contains \(\mathbb Z_p^r\)), multiplication by it gives \(\Lambda_{p,\rho}^{-1}U(\mathbf t)\equiv I\bmod p\), which preserves the \(\mathbb Z_p\)-basis. At \(p\nmid q\) all factors are integral at evaluation, with determinant a unit, so \(U(\mathbf t)\) already spans \(\mathbb Z_p^r\). The equality \(U(\mathbf t)\mathbb Z^r=H_{\mathbf t}\) now follows by testing rational coefficients in every \(\mathbb Z_p\). The desired single template is \(B(\mathbf T)U(\mathbf T)\); its wedge is \(\operatorname{sgn}(c_B)P/g_*\), so outside the chosen gcd stratum it cannot be an exact basis.

For fixed dimensions the number of class factors is \(O(q^{m+1})\). Before exponentiation each digit product has degree at most \(m(p^s-1)\), and the lift exponent can be chosen \(E_p\varphi(p^{E_p})\), polynomial in the numerical \(q\) since \(p^{E_p}\le q^{K_r+3}\). The bounded degree of each elementary deformation and adding degrees across the product give the claimed \(q^{O_{m,r}(1)}\) degree bound. Enumerating these classes, CRT, HNF and the displayed formula give an effective construction. No degree or uniform running time bound polynomial in the bit length of \(q\) is implied.

Freeness is also decidable from an explicit rational plane, without a time claim. Clearing equations for the plane gives a polynomial syzygy presentation of \(M\). Its rank-\(r\) Fitting ideal is the unit ideal exactly when every localisation can be generated by \(r\) elements. Such a generating list is a basis because the kernel of a surjection from a free rank-\(r\) module has rank zero and is torsion-free. Thus the unit-ideal test is local freeness, and Quillen–Suslin identifies it with freeness. Given a positive answer one can even enumerate rational polynomial column lists and test whether their wedge is a nonzero constant times \(P\); a successful list will exist and provides the input basis to the explicit template construction.

## 5. Densities, exact optimisation, and the dimension threshold

Here is the precise use of the usual gcd density theorem. For finitely many primes, valuations of the integer polynomial tuple up to fixed cutoffs are congruence conditions, so their joint distribution is the product of the corresponding local Haar laws conditional on the given congruence class. These residue densities are unchanged by replacing a box by \(X\Omega\): a lattice of any fixed modulus has its usual density in dilates of a bounded Jordan-measurable set. For large primes the common-divisor events have a vanishing uniform tail in the window, by Poonen's large-prime common-divisor lemma for two coprime integer polynomials. To apply it choose two integer linear combinations of the \(P_I\) that are coprime over \(\mathbb Q\): fix one nonzero coordinate and choose the second combination to avoid every irreducible factor of that coordinate; the finite union of excluded proper linear subspaces does not exhaust the choices. If the first coordinate is constant its prime support is already finite. A containing box, split into coordinate orthants by sign changes, reduces the bound for \(X\Omega\) and the conditional class to the same lemma. At any fixed prime the chance all coordinates vanish in \(\mathbb Z_p\) is zero, since a nonzero polynomial zero set has Haar measure zero, by slicing and induction. Thus arbitrary valuations can be recovered by truncation and the positive integer \(G\) is almost surely finite. The same argument gives the limiting density of a fixed gcd value intersected with any fixed additional congruence conditions.

For all sufficiently large primes the local probability \(p\mid g\) is \(O(1/p^2)\). For example use the two coprime combinations just chosen, shear the first to have constant last-variable leading coefficient, and use their nonzero base-variable Bézout denominator as in §2. Outside finitely many primes, the base-variable polynomial is nonzero modulo \(p\); its zero count is \(O(p^{m-2})\), and each such base has at most the fixed degree many common last-coordinate roots. If \(m=1\) the Bézout denominator is constant, and there are no common roots outside finitely many primes. For a gcd value \(g_*\) attained at some nonexceptional parameter in the specified class, every factor of the local product for \(G=g_*\) is positive: the actual parameter has a finite valuation at each prime, and its property at that prime persists on an open ball inside the corresponding local class. Since only finitely many primes divide \(g_*\) and the class modulus, the sums of the remaining \(O(p^{-2})\) exclusions converge. The product is therefore positive. Conversely a positive-density gcd value is certainly attained. This proves the asserted support description.

Each polynomial template with constant wedge scalar covers one gcd value (possibly restricted by extra residue conditions), by §3. All other templates have zero density by §§2–3. Thus the limiting fraction of any finite catalogue exists, and using at most \(k\) templates cannot exceed the sum of the \(k\) biggest atom masses. In the free case §4 attains this sum with one template per atom. A probability distribution on a countable set admits such a list of largest atoms for each finite \(k\), omitting missing atoms.

If \(P\) has no common affine zero, a polynomial Bézout identity for its coordinates over \(\mathbb Q\) clears denominators to a fixed nonzero integer on the right. Thus \(g(\mathbf t)\) divides this fixed integer at every parameter. Also at every prime ideal of \(R\) there is a unit Plücker chart; the corresponding column coordinates on that chart express \(M\) as a free direct summand, by the usual ratios of Plücker coordinates. Hence \(M\) is projective and then free by Quillen–Suslin. All gcd values in the specified class give positive atom masses, so §4 supplies an everywhere-successful catalogue with exactly as many templates as attained values, and the density bound gives minimality.

Conversely suppose there is a common affine zero with coordinates in a number field \(K\). Use an integral primitive element of \(K\) and express every coordinate as a polynomial in it with fixed rational coefficients. Infinitely many primes admit a root modulo \(p\) of its integer minimal polynomial, by Schur's theorem on the prime divisors of polynomial values. Outside a finite set of primes, polynomial substitution gives a common zero modulo \(p\): the substituted coordinates vanish modulo the minimal polynomial over \(\mathbb Q\), and finitely many coefficient denominators were cleared. For each such prime away from the fixed class modulus, that modular common zero and the class combine by CRT. There is an actual nonexceptional integer parameter in that combined class, since a nonzero polynomial cannot vanish on an entire integer congruence class. Its gcd is at least \(p\). Thus the support of \(G\) is unbounded in any fixed class. This excludes an everywhere-successful finite catalogue, even in the free case. The finite mass sums can nevertheless approach one when free.

Finally, \(M\) is reflexive: inside \(S\) it is the intersection of its height-one localisations, since coordinatewise \(R\) is the intersection of its height-one DVRs. The localisation of \(M\) at any such prime is indeed \(S\cap R_{\mathfrak p}^n\), by clearing denominators outside \(\mathfrak p\). Over a regular ring of dimension at most two, a finite reflexive module is locally free (apply the depth bound for reflexive modules and Auslander–Buchsbaum), so it is free over \(R\) by Quillen–Suslin. For \(m=3\) take
\[
             M=\{(f_1,f_2,f_3)\in\mathbb Q[X,Y,Z]^3:
                              Xf_1+Yf_2+Zf_3=0\}.
\]
All such polynomial vectors have zero constant terms, from the degree-one part of this equation. Their two-vector wedges thus vanish to order at least two at the origin, whereas the primitive \(P\) is the Hodge dual of \((X,Y,Z)\) and vanishes to order one. No polynomial basis of \(M\) can exist by §§3–4. Specialisations with \(\gcd(x,y,z)=1\) nevertheless have positive density, and a fixed polynomial frame can succeed for \(\Theta(X^{m-1})\) points, e.g. \((-Y,1,0),(-Z,0,1)\) on \(x=1\). This witnesses sharpness of the codimension-one exponent even for nonfree modules; it is not a claim that every logarithmic factor in (1) is optimal.

## 6. A two-prime frame-gluing example

Let the two columns of \(B(x,y,u,v)\) be \((x,y,0,0)^\top\) and \((0,0,u,v)^\top\). They freely generate the saturated polynomial module, since the two coordinate pairs are disjoint and each coordinate pair has polynomial gcd one. In an ordinary box,
\[
 g=\gcd(x,y)\gcd(u,v),\qquad
 \mathbb P(G=h)={\tau(h)\over\zeta(2)^2 h^2}.
\]
Indeed each pair has the elementary independent two-variable gcd distribution. At \(g=12\), the two individual gcds give six possible coefficient superlattices; no single *constant* coefficient basis covers all six. Nonetheless (5) gives one polynomial coefficient matrix of determinant \(1/12\) that is valid at all of them. Both primes \(2,3\) participate and may split their local valuations differently across the columns. The first checker implements this special diagonal instance using residue selectors for the valuation groups and the elementary deformation of \(D(a)\). The second checker independently verifies a nondiagonal local transport and the exact sparse-density comparison panels. These finite panels are not substitutes for the density or optimality proofs.

## 7. A sharp degree-versus-catalogue obstruction at one prime

The preceding construction has a degree bound in the **numerical** index. This distinction cannot be removed even for a linear input frame. For a prime \(p\) take
\[
 B(X,Y)=\begin{pmatrix}X&Y\\p&0\\0&p\end{pmatrix}.
\]
The columns form a basis of the free generic saturated module over \(\mathbb Q[X,Y]\), since their bottom two rows are \(pI\). The wedge is \(pP\), where \(P=(-Y,X,p)\) in the ordered two-row charts. Thus the affine base locus is empty, and \(g(x,y)=1\) exactly off the origin modulo \(p\) (at the origin modulo \(p\), \(g=p\)). We measure the total degree of a polynomial template as the maximum degree of its matrix entries.

For any fixed catalogue of at most \(k\) templates whose polynomial entries have degree at most \(d\) in each *polynomial template* (allow arbitrary nonpolynomial rational-function templates as well), the limiting covered fraction on the \(g=1\) stratum in an ordinary expanding box is at most
\[
                 \min\left\{1,\ {k(dp-1)\over p^2-1}\right\},
                 \qquad d\ge1 .
 \tag{6}
\]
In particular all-stratum coverage requires \(k(dp-1)\ge p^2-1\). One template needs degree exactly \(p\); degree one needs exactly \(p+1\) templates. For \(2\le d\le p\), at most \(\lceil(p-1)/(d-1)\rceil\) degree-\(d\) templates suffice. The latter bound and (6) give the order of the whole tradeoff.

To prove (6), by §§2–3 only polynomial templates \(W\) with wedge identically \(\pm P\) can contribute positive density on this stratum. Write its bottom two-row matrix as \(C\) and its top row as \(W_0\). The plane and wedge identities give
\[
                 [X,Y]C=pW_0,\qquad \det C=\pm p .
 \tag{7}
\]
If the coefficients of \(W\) were all \(p\)-integral, (7) modulo \(p\) would force both columns of \(C\) to be polynomial multiples of \((-Y,X)^\top\). In particular \(C(0,0)\) would have all entries divisible by \(p\), contradicting \(\det C(0,0)=\pm p\). Thus there is a least integer \(a\ge1\) such that \(p^aW\) has \(p\)-integral coefficients, and at least one of its entries is a nonzero polynomial modulo \(p\). All of its entries modulo \(p\) vanish at \((0,0)\): for the lower block apply the same polynomial syzygy to \([X,Y]p^aC=p\,(p^aW_0)\); for the top row (7) gives \(W_0(0,0)=0\) already over \(\mathbb Q\). If \(W(x,y)\) is integral then \(p^aW(x,y)\equiv0\bmod p\) entrywise. The nonzero reduced entry of degree at most \(d\) accordingly restricts those pairs to at most \(dp-1\) **nonzero** residue pairs, because a nonzero polynomial of total degree \(d\) has at most \(dp\) zeros in \(\mathbb F_p^2\), and the origin is one of them. Since each residue pair has the same density, union bound gives (6). Nonpolynomial or nonconstant-wedge items of the catalogue have zero density by the prior sections and cannot fill a missing positive-density residue class. In particular the one-template lower bound holds even if the sought template is initially allowed to be rational-function: whole-stratum coverage would force it to be polynomial. This is a total-degree bound, not a lower bound for sparse encodings, arithmetic circuits, or algorithms that choose a basis separately at each \((x,y)\).

For the one-template upper bound, put \(h=\max(2,p-1)\) and \(A=X^{p-1}+Y X^{h-1}\). The matrix
\[
 V=\begin{pmatrix}1-A&-A^2/X^h\\X^h&1+A\end{pmatrix}
\]
belongs to \(\operatorname{SL}_2(\mathbb Z[X,Y])\): the quotient is polynomial since \(2(h-1)\ge h\), and its determinant is one. If \(v\) is its first column, \([X,Y]v=X-X^p\). It follows that the template \(W=B V\operatorname{diag}(1/p,1)\) is integral at every integer pair, because that first top entry is \((X-X^p)/p\) and the other entries are integral polynomials. Its wedge is \(P\), hence its columns are a basis exactly on \(g=1\). For \(p\ge3\), \(V\) has degree at most \(p-1\), so \(W\) has degree \(p\). For \(p=2\), \(A=X(1+Y)\) and the top entry in the second column reduces to \(Y-X(1+Y)\), giving degree two again. Thus the exact lower bound is attained for every prime.

For degree one, use one constant special-linear integral \(V\) for each of the \(p+1\) lines in \(\mathbb F_p^2\), with first column reducing to a generator of that line. Such an integral \(V\) is obtained by using first column \((1,a)^\top\) or \((0,1)^\top\) and an elementary completion. Then \(B V\operatorname{diag}(1/p,1)\) has degree one; it covers precisely the nonzero residue pairs for which the chosen line is the kernel of the row \([x,y]\). This attains the lower bound \(p+1\) from (6).

For intermediate degree \(d\ge2\), partition the nonzero \(x\)-residues into sets \(\mathcal A\) of size at most \(d-1\). For each set choose integer lifts \(\ell_a\) of \(a^{-1}\bmod p\), and let \(R_\mathcal A(X)=\prod_{a\in\mathcal A}(1-\ell_a X)\). Put
\[
 v_1=R_\mathcal A(X)-XY,\quad v_2=X^2,\quad
 b(Y)=R_\mathcal A'(0)-Y,\quad
 u_2=1-b(Y)X,\quad u_1=(v_1u_2-1)/X^2 .
\]
Here \(u_1\) is integral polynomial since \(v_1=1+b(Y)X+O(X^2)\) as a polynomial in \(X\). Then \(V=[v,u]\) has determinant one, and \([X,Y]v=X R_\mathcal A(X)\). The associated template \(B V\operatorname{diag}(1/p,1)\) is integral if and only if \(x\bmod p\) is zero or in \(\mathcal A\), and within that set gives a basis just when \(g=1\). Its degree is at most \(d\) if \(d\ge3\), by construction. For \(d=2\) write \(R_\mathcal A=1+\lambda X\); the second top entry is \(Y-\lambda X(\lambda-Y)\) and the remaining degrees are also at most two. Thus each group covers its own nonzero \(x\)-residues and also \(x=0\), giving the stated bound with no extra template. The input \(B\) is linear and uses constants of \(O(\log p)\) bits. Requiring a single fixed polynomial frame on its most densely attained stratum therefore inherently demands degree exponential in this bit length.
