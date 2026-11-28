# Exact parametric minima and deepest holes for polyhedral lattice norms

## 1. A one-parameter theorem

For each positive integer \(t\), let \(\Lambda_t\) be a subgroup of \(\mathbb Z^n\), with real span \(V_t\). Assume the single-parameter family \((\Lambda_t)\) is given by a fixed parametric Presburger formula: variables range over the integers, equations and inequalities are linear in those variables with coefficients in \(\mathbb Z[T]\) evaluated at \(T=t\), and Boolean operations and integer quantification are allowed. We keep \(n\) and the formula fixed. Examples include polynomially generated integer lattices and saturated kernels \(\{z\in\mathbb Z^n:A(t)z=0\}\) for rational polynomial matrices \(A(T)\).

Fix a finite list \(\ell_1(T),\ldots,\ell_b(T)\) of rational polynomial row vectors on \(\mathbb R^n\), closed under negation. Assume
\[
 N_t(x)=\max_j \ell_j(t)x
\]
is a norm on \(V_t\) for all sufficiently large \(t\), with the zero-dimensional norm interpreted in the usual way. The list length and ambient dimension are fixed, but the facets may vary with \(t\). This includes the original ambient sup norm; rational-function rows with no eventual poles also reduce to polynomial rows after multiplying the norm by a fixed positive polynomial denominator (the unrescaled minima in that case are only asserted to be quasi-rational). Write \(\lambda_i(t)\) for the successive minima of \(\Lambda_t\) in \(N_t\), and
\[
 R(t)=\max_{x\in V_t}\ \min_{z\in\Lambda_t}N_t(x-z)
\]
for its covering radius. A point attaining this maximum is a deepest hole. The maximum exists by periodicity and compactness of a fundamental region, since a subgroup of \(\mathbb Z^n\) is a full discrete lattice in its span. For rank zero set \(R(t)=0\) and choose the hole \(0\).

An eventually quasipolynomial function (EQP) agrees with a rational polynomial on each residue class of some fixed integer period for all sufficiently large arguments. We say eventually quasi-rational if the pieces are rational functions of \(t\) instead.

**Theorem.** For the above fixed family, after finitely many initial parameters:

* The rank is periodic. On every rank-fixed residue class the existing \(\lambda_i(t)\) are EQP, with a system of independent lattice witnesses \(v_1(t),\ldots,v_{\mathrm{rank}}(t)\) whose coordinates are EQP and whose norms are the successive minima in order.
* The covering radius is eventually quasi-rational. There is a choice of deepest hole in the original ambient coordinates that is likewise eventually quasi-rational, using the same refined residue classes. One fixed polynomial denominator can be chosen for the radius and the hole coordinates, after multiplying together finitely many class-wise denominators.

No dimension-uniform running time or small period is asserted. The result uses the one-parameter Presburger selection theorem and a continuous-to-integer step specific to polyhedral norm geometry. We do not infer the same claim for Euclidean norms, for a family with growing dimension or number of facet templates, or for unrestricted multiple parameters.

## 2. Greedy exact minima and a parameterized real frame

We use Bogart–Goodrick–Woods's parametric Presburger theorem (Theorem 1.15 and Corollary 1.16, Property 3a in the cited paper). In a fixed one-parameter parametric Presburger family, the existence of a point is eventually periodic and whenever a fixed linear objective has a maximum or minimum, such an optimum admits an eventually quasipolynomial selection. These statements allow quantifiers over all integers; coefficients, not the integer object variables, may have polynomial dependence on the single parameter.

Choose a fixed integer \(d\ge1\) so that \(M_j(T)=d\ell_j(T)\) has integer polynomial coordinates for every \(j\). Then \(N'_t=dN_t\) is integer-valued on \(\Lambda_t\). At step \(i\) of greedy selection, consider pairs \((h,v)\) with \(h\ge0\), \(v\in\Lambda_t\), all \(M_j(t)v\le h\), and \(v\) outside the real span of the chosen \(i-1\) independent vectors. At step one the last condition means \(v\ne0\). At each later step work on a refined residue class on which the previous witness vectors have fixed polynomial coordinate formulae. Being outside their span is equivalent to the nonvanishing of at least one \(i\times i\) minor with those known columns followed by \(v\). Each such determinant is **linear in the new integer variable vector \(v\)**, with rational polynomial coefficients in \(t\), which can be cleared by a constant denominator. This is a parametric Presburger condition, not an independence constraint on simultaneous unconstrained variable columns.

Minimize the fixed coordinate objective \(h\). If there is an eligible \(v\), a minimum exists because \(h\) ranges over nonnegative integers. Presburger selection makes the existence periodic and the selected \(h,v\) EQP. Restricting to a class can be formalized by writing \(t=P u+a\) with integer parameter \(u\); the resulting polynomials translate back to rational polynomials in \(t\). Repeating for at most \(n\) steps and refining finitely yields eventually periodic ranks and independent EQP witnesses. Each \(h_i\) is exactly \(d\lambda_i(t)\): the values do not decrease since the forbidden spans increase, and any \(i\) independent vectors of norm at most \(\lambda_i(t)\) include one outside the previous \((i-1)\)-dimensional span. Conversely the first \(i\) greedy vectors are independent and of norm at most \(h_i\) in \(N'_t\). This gives both inequalities and shows that the chosen vectors have the asserted norms.

On one residue class of positive rank \(r\), let \(C(T)\in\mathbb Q[T]^{n\times r}\) be the polynomial matrix of the chosen independent vectors. At all parameters considered, \(C(t)\) has integer entries and spans \(V_t\) over the reals. It need not be a basis of the entire integer lattice. This suffices: the unit cube in these coordinates, mapped by \(C(t)\), covers \(V_t\) modulo the sublattice \(C(t)\mathbb Z^r\subseteq\Lambda_t\). Thus it is an exact compact domain over which to take the covering maximum.

## 3. A common polynomial grid for the continuous maximum

We first work with \(N'_t\) and fix one positive-rank residue class as above. There is a polynomial bound in \(t\) on the ambient absolute coordinates of every lattice point that is nearest to any point of \(C(t)[0,1]^r\), uniformly over that entire cube. Indeed the distance to zero bounds the nearest distance there by some positive polynomial \(B(t)\), using the finite polynomial entries of \(M_j(T)C(T)\). If \(z\) is nearest, the triangle inequality gives \(N'_t(z)\le 2B(t)\). The row matrix of the \(M_j(T)C(T)\) has rank \(r\) at the parameters under consideration because these rows define a norm on the span. Choose one rational polynomial \(r\times r\) minor which is not identically zero, and clear its fixed denominator to make an integer polynomial matrix \(H(T)\). Eventually \(\det H(t)\ne0\), and then \(|\det H(t)|\ge1\). An adjugate bound hence gives a polynomial upper bound on the max norm of the coefficients of any \(z\in V_t\) in \(C(t)\), in terms of \(N'_t(z)\). The polynomial entries of \(C(t)\) then give the asserted uniform ambient bound. In particular, for fixed \(t\) a finite set of integer sites suffices for all points of this cube. We will not enumerate it.

Write \(y\in[0,1]^r\). For each of those sites \(z\), the function \(N'_t(C(t)y-z)\) is the maximum of finitely many affine forms
\[
 M_j(t) C(t)y-M_j(t)z .
\]
Taking the minimum over sites gives the distance on the cube. Subdivide by all pairwise comparisons of these affine forms, and by the cube faces. On every cell the distance is affine (the ordering of the forms determines a maximizer at each site and then a minimizing site). Each cell is a compact polytope, so at least one vertex of the subdivision attains the global maximum. Constant comparisons or identically equal affine forms can be omitted. At every vertex there are \(r\) independent active constraint normals.

The point of introducing the coordinate cube is that **all normals come from a fixed finite list of templates independent of the integer sites**:
\[
  (M_i(T)-M_j(T))C(T) \quad\text{and the signed coordinate rows}.
\]
The offsets for comparisons are \(M_i(t)z-M_j(t)z'\); cube offsets are 0 or 1. Multiply all templates and their offsets by one fixed integer clearing denominators in \(C(T)\), so the normals are integer polynomial rows and the offsets are integers at all parameters. Let \(\Delta(T)\) be the product of the squares of all nonidentically-zero \(r\)-row determinant polynomials from this finite list. Cube rows ensure a nonzero determinant in the list. Eventually \(\Delta(t)>0\) and any determinant nonzero at \(t\) divides \(\Delta(t)\) as an integer. By Cramer's rule every vertex \(y\) belongs to \(\Delta(t)^{-1}\mathbb Z^r\). This works also for vertices on lower-dimensional faces: the active normals in the full cube arrangement still span \(\mathbb R^r\) there. We have proved that at least one deepest hole arises from this polynomial-denominator grid, with no rounding loss. The denominator is chosen from the normals only; the number and identity of nearest-site candidates need not stabilize.

## 4. Recover the exact maximum and a hole by Presburger selection

At a grid point \(y=Y/\Delta(t)\), the scaled norm of its difference from any integer site is
\[
 \Delta(t)N'_t(C(t)y-z)
   =\max_j M_j(t)\bigl(C(t)Y-\Delta(t)z\bigr).                         \tag{1}
\]
This is an integer on the residue class, because the entries of \(C(t)\) and \(M_j(t)\), \(Y,z,\Delta(t)\) are integers there. Form a parametric Presburger family of tuples \((H,Y)\) by
\[
  H\ge0,\qquad 0\le Y_k\le\Delta(t)\ (1\le k\le r),\qquad
  \forall z\in\mathbb Z^n\
  \left[z\in\Lambda_t\Rightarrow
    \bigvee_j M_j(t)\bigl(C(t)Y-\Delta(t)z\bigr)\ge H\right].          \tag{2}
\]
Coefficients are polynomial in the single parameter; constant rational denominators can be cleared. There is no product of two quantified variables. The universal quantifier can be left unbounded under the cited theorem; alternatively it may be restricted to the proved polynomial coordinate bound on nearest sites, which does not change the maximum. In particular it is not necessary to select a nearest site by a possibly nonuniform formula on real coordinates. The only real quantifier in the geometric problem has been eliminated by the grid lemma.

This family is nonempty (\(H=0\) is feasible), and the objective \(H\) has a finite maximum by taking \(z=0\) in (2). By (1) and the existence of a true maximizing grid vertex, its maximum is exactly \(\Delta(t)d R(t)\), not a floor and not an evaluation on an approximate grid. Property 3a gives an EQP maximizing \(H_t,Y_t\). The exact radius and the selected deepest hole in the ambient span are then
\[
 R(t)=\frac{H_t}{d\Delta(t)},\qquad x_t=\frac{C(t)Y_t}{\Delta(t)}.
\]
Refining the finitely many residue classes gives the claimed eventual quasi-rational form. The various positive class-wise denominator polynomials can be multiplied into one nonzero positive polynomial, with the numerators still EQP. On zero-rank classes the zero radius and hole can be included directly. This proves the theorem.

## 5. Sharp scope: a variable denominator and two parameters

The radius need not be EQP, even for the original ambient sup norm and a simple saturated polynomial kernel. For \(t\ge2\), consider the integer plane
\[
  (t x,\ t y,\ (t+1)(x+y),\ x,\ y),\qquad x,y\in\mathbb Z .
\]
It is the integer kernel given by three equations isolating its first three coordinates, so saturation is immediate. The induced norm of \((x,y)\) is
\[
 \max(a|x|,a|y|,b|x+y|),\qquad a=t,\quad b=t+1 .
\]
More generally for \(a>0\) and \(a\le b\le3a/2\), this norm on \(\mathbb Z^2\) has covering radius
\[
 R=\frac{2ab}{a+2b}.
\]
Put \(u=a/(a+2b)\). Work in the lower triangle \(x,y\ge0,\ x+y\le1\) of the unit square; central reflection about its center treats the other triangle. If \(x+y\le2u\), the origin is at distance at most \(2bu=R\). Otherwise choose the larger coordinate, say \(x\ge y\), so \(x\ge u\) and \(y\le1/2\). The distance to \((1,0)\) is at most
\[
 \max(a(1-u),\,a/2,\,b(1-2u))=R
\]
using \(a\le b\le3a/2\). The same argument works with \((0,1)\) when \(y\ge x\). At \((u,u)\) the lower three corners have distance exactly \(R\) by these inequalities, and \((1,1)\) has distance at least \(a(1-u)=R\). Any other lattice vector differs from this point by magnitude \(>1\) in some coordinate, so has distance \(>a>R\). This proves the exact formula. For the displayed kernel it specializes to \(2t(t+1)/(3t+2)\); no rational polynomial agrees with it on an infinite sequence, because a polynomial identity would remove the genuine pole at \(-2/3\). Thus there is no finite period that makes this radius EQP. The deepest hole \((u,u)\) in coefficient coordinates also illustrates the need for a polynomial grid denominator rather than a constant one.

There is no corresponding universal fixed-period piecewise rational statement in two independent parameters, even allowing an additional finite semialgebraic partition. For the integer kernel of the row \((u,v)\) with \(u,v>0\), the primitive direction is \((-v,u)/\gcd(u,v)\), so in the original sup norm the radius is \(\max(u,v)/(2\gcd(u,v))\). For any proposed common period \(P\), choose a prime \(\ell\) and restrict to \(u=P m,\ v=P(m+\ell)\). Both parameters lie in the same fixed residue pair; a finite semialgebraic partition restricts on that line to a finite union of intervals and points in each cell, so a single cell contains its eventual tail. One rational function of \(m\) would have to represent the radius on that tail. For infinitely many \(m\) coprime to \(\ell\) the radius there is \((m+\ell)/2\), while on the infinitely many multiples of \(\ell\) it is \((m+\ell)/(2\ell)\). The first infinite equality forces an identity of rational functions, contradicting the second. This boundary concerns fixed congruence and semialgebraic descriptions, not every possible multi-parameter data language.

The argument treats finite polyhedral facet templates because pairwise distance comparisons have fixed normal templates. For quadratic norms, comparisons of squared distances can have normals depending on the lattice sites themselves; no such polynomial-denominator conclusion follows from this proof.
