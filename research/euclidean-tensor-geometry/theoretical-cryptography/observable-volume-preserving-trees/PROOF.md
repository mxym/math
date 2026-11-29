# Observable volume-preserving recursion in multi-affine tree programs

A typed multi-affine tree program has finitely many types \(A\), with a
finite-dimensional coordinate space \(F^{d_A}\) for each, and finitely
many productions
\[
             A\longrightarrow f(B_1,\ldots,B_k).
\]
Here \(f:\prod_i F^{d_{B_i}}\to F^{d_A}\) is a polynomial map, affine
in each argument as a block when the others are fixed. The production
uses independent child trees, even when several types coincide.
Nullary productions give constants. An allowed finite rooted tree
evaluates bottom-up by its production maps. The instance has a chosen
root type \(S\) and coefficients in an explicitly presented number
field \(F\); Euclidean assertions use a specified real embedding.
Its image consists of the values at the root, not the complete
intermediate history. The size of a tree means the number of its
production nodes, including nullary and unary nodes.

**Theorem A (observable quotient and algebraic closure).** There is a
computable affine quotient for each useful type, preserving the root's
output, such that all differences in a quotient are detectable by
some fully evaluated one-hole context to the root. One can compute
the affine hulls of the quotient's attainable values and the exact
finite-dimensional test space for polynomials of any supplied degree
on its one-hole contexts. If the affine self-context maps at every useful type are
invertible on that observable affine hull, the ordinary polynomial
Zariski closure and the finite-union affine or linear hull of the
root image are computable. A context need not be invertible on
discarded coordinates. In this clause invertibility is a promise,
not a claimed general decision procedure for detecting it.

**Theorem B (effective boundedness/Euclidean closure).** One can test
whether the observable self-contexts preserve absolute affine volume,
that is, whether every linear part has determinant \(1\) or \(-1\).
If so, there is an exact boundedness **decision** algorithm for the
observed root set in the specified real embedding. The answer is
bounded if and only if each useful quotient type has both a common
fixed point and a positive definite quadratic form preserved by its
self-context linear parts. These certificates are computable.
In the bounded case the exact Euclidean closure, as well as the
Zariski and finite-union hulls, are computable. A supplied open
semialgebraic predicate can be tested for existence of a satisfying
output, and the extreme values of algebraic polynomial observations
are computable on a nonempty compact closure. Intermediate raw
coordinates may be unbounded.

The conclusions on closures and open tests are also effective
cofinally, for trees with arbitrarily many nodes: in the respective
invertible or compact regimes, the tail closures already equal one
fixed tail closure after an explicit grammar-size cutoff. There is
no uniform polynomial bit-time assertion. Outside the volume
condition the usual compactness/semialgebraic conclusion does not
hold, even for one-dimensional affine iteration.

## 1. Moment saturation on ordinary and marked trees

We record the following finite-dimensional elementary calculation.
For a vector \(x\) and a fixed degree \(j\), let
\[
                  \Phi_j(x)=(1,x,x^{\otimes2},\ldots,x^{\otimes j}).
\]
Take bases for the linear spaces of these vectors attainable at each
type by repeatedly adding all images of tuples of current basis
members. For any production of arity \(k\), there is one multilinear
map of the \(k\) lifted arguments evaluating
\(\Phi_j(f(x_1,\ldots,x_k))\). To see this, every monomial of an
output coordinate polynomial has degree at most \(j\) **in each
child block**, and its powers within one child appear as coordinates
of \(\Phi_j\). Terms not using a child are multiplied by that child's
degree-zero coordinate. Arity zero gives the specified lifted constant.
Computability here permits enumerating the required finite tensors.

The ascending spaces stabilize by their sum of dimensions. Their
least fixed values are the actual spans: one inclusion follows from
multilinearity and the other by induction on a tree. Bases can be
chosen among genuinely obtainable lifted vectors, since products
of previously chosen actual representatives are actual tree
evaluations. Store their trees as acyclic shared descriptions if desired.
A polynomial of degree at most \(j\) vanishes on the entire type
image precisely if its linear functional on that basis vanishes.
A failing basis member witnesses failure. Degree one gives the
ordinary affine span because of the leading constant coordinate.

A one-hole context with bottom type \(B\) and top type \(A\) is
a valid \(A\)-tree with exactly one unexpanded occurrence of \(B\),
all its other leaves evaluated. Substitution into the hole gives
an affine map \(F^{d_B}\to F^{d_A}\). Compute the space of its degree
\(j\) lifts by adjoining marked types \(A^{[B]}\). They take values
in coefficient spaces of such affine maps. The identity hole is a
nullary option for \(B^{[B]}\). Each marked production marks exactly
one child; all other children use the unmarked grammar. For fixed
index \(i\) write
\[
    f(x)=L_i(x_{\ne i})x_i+t_i(x_{\ne i}),\qquad x_i=Pz+a.
\]
The resulting coefficient pair is
\((L_i P,L_i a+t_i)\), itself multi-affine in the marked pair
\((P,a)\) and in every ordinary child block. Thus the preceding
linear saturation applies unchanged. This represents correlated
entries of each context together without replacing the set of
context operators by an unrestricted Cartesian product.

We discard useless types and productions after identifying the
productive trees and those types with at least one such context
to the root, by ordinary Boolean grammar marking. An empty root
set is handled separately. Every remaining type has an actual value,
and any value at such a type can be grafted into any of its
contexts to the root.

## 2. Quotienting exactly the unobservable directions

Use degree one in Section 1 to compute the affine span \(E_A\)
of the attainable set \(V_A\) at each useful type \(A\); choose
one actual point of it as the coordinate origin. Each operation
restricts to the indicated affine spans, by multi-affinity: expanding
each argument in an affine combination of actual values expresses
its output as an affine combination of actual outputs. Let \(W_A\)
be the translation space of \(E_A\). For a context \(C:A\to S\)
write \(\ell_C:W_A\to W_S\) for its linear part. Define
\[
                         N_A=\bigcap_{C:A\to S}\ker\ell_C .       \tag{1}
\]
It is effectively computed by the degree-one marked spans, taking
the intersection for a finite spanning list of actual coefficient
maps. The root identity context implies \(N_S=0\).

The productions descend to affine quotient spaces \(E_A/N_A\).
Indeed, changing a single input of a production of target type
\(A\) by a vector in \(N_{B_i}\), with fixed other **attainable**
inputs, changes its output by a vector annihilated by every
root context's linear part. Composing that root context with the
chosen production and its actual other children is exactly a
root context from \(B_i\), so annihilation follows from (1).
The same assertion for arbitrary inputs in the other affine spans
follows by expanding each in affine combinations of actual values,
because the change is multi-affine in them. Quotienting the target
therefore removes this change. Doing this for each input separately
proves that replacing all its input representatives is harmless.
Use any explicit affine sections to express the descended maps;
they are still multi-affine.

The attainable sets of this quotient grammar are precisely the
projections of the original ones, by induction on the same trees.
They span their entire affine coordinate spaces by construction.
The descended contexts have the joint zero kernel asserted in
Theorem A. Among affine direction quotients through which all
root contexts factor, (1) discards the largest possible translation
subspace. Thus this step is a genuine observation quotient:
states having the same image in it agree under every fully
evaluated root context, and conversely.

For use in the real boundedness problem, root boundedness implies
boundedness of every quotient attainable set. For a fixed type,
take a finite set of actual contexts with intersection kernel
\(N_A\). Each composed map sends all its attainable values into the
bounded root set. On the quotient their combined map into a finite
product of root spaces is an injective affine map, hence has a
linear left inverse on its direction image, and bounded outputs
give bounded inputs. This argument does not assert boundedness of
the raw child states before taking the quotient.

## 3. Effective closures of affine self-context monoids

The rest of the proof works with the quotient grammar, in its
reachable affine coordinate spaces. At type \(A\) the self-contexts
compose to a monoid and contain identity. Suppose their affine
matrices \(g=(L,t)\), in homogeneous coordinates, are invertible.
They lie in a \(\mathrm{GL}_{r+1}\) chart, \(r=\dim(E_A/N_A)\).
There is no need for a primitive production map to have equal
source and target dimensions: only same-type contexts are square.

Here is an explicit exact procedure to get the algebraic context
group. Start with the identity and a finite sample of actual
contexts. Compute the algebraic closure of the group they generate
using Derksen–Jeandel–Koiran, or the quantitative algorithm of
Nosan–Pouly–Schmitz–Shirmohammadi–Worrell. Test if all actual
contexts belong to it. This test is finite: in the determinant
graph model \((g,z)\) with \(z\det g=1\) clear the denominators
after substituting \(z=1/\det g\) in each given polynomial
equation. Because each actual context is invertible, the resulting
ordinary polynomial equations in \(g\) are equivalent on the
actual set. Use Section 1 for the finite containment test and a
witness upon failure. If a witness is found, adjoin it and repeat.
All sample groups strictly increase until the test passes.
The increasing-chain theorem for algebraic groups generated
over a fixed number field (Nosan et al., v4 Section 6)
therefore proves termination. This procedure works over \(F\);
alternatively, use restriction of scalars to rational matrices
and project a computed group back to the specified embedding.

The group obtained is exactly the closure of the context
monoid inside the invertible affine variety. Indeed the closure
of a submonoid of a linear algebraic group is itself a group:
for an element \(g\) in the closure \(H\), the descending
chain \(H\supset gH\supset g^2H\supset\cdots\) stabilizes, and
translation yields \(gH=H\). This gives \(g^{-1}\in H\).
Thus every sample group stays inside the desired closure;
the successful containment test gives equality. The affine
conditions on the last homogeneous row hold throughout this
closure. If the coefficient field is a real number field,
all ordinary operations may still be performed over its
algebraic closure and the desired real realization taken later.

## 4. The deepest same-type node gives an exact finite recursion

A tree of type \(A\) has some deepest \(A\)-node. Cutting there
gives one \(A\)-self-context applied to a tree rooted at \(A\)
having no lower occurrence of \(A\). Conversely every such
context and every such seed tree can be combined. This is a
literal equality of attainable sets; the domains are independent.
The seed sets are computed from the finitely many root
productions without \(A\) among their children, with all child
trees evaluated in the subgrammar deleting \(A\).
This is the same context decomposition used for words by
Bertoni–Choffrut–D'Alessandro, now with general typed multi-affine
evaluation. No depth or branching bound on the grammar is imposed.

Given child Zariski closures, polynomial images of their products
give seed closures by elimination. This is exact by independent
density in products and continuity. Given the group from Section 3,
apply it to that seed closure and take the polynomial image
closure, again by elimination. If a child subgrammar formed by
deletion has a smaller affine span, we may continue using the same
larger coordinates: all its same-type contexts are also actual
contexts in the original program on these coordinates, so remain
invertible. Subgrammar empty types simply contribute no seed.
Induct on the number of types removed at each call. This gives
the claimed root Zariski closure. The geometric components' affine
or linear spans give precisely the corresponding finite-union
hull: every irreducible component in a finite union of affine or
linear spaces belongs to one member. Its span descends to the
input coefficient field because the original attainable points
in each component are dense after deleting all other components.
All components and their span equations are effectively
computable by standard algebraic algorithms.

In the compact case described below, replace algebraic group
closure in this recursion by the exact Euclidean compact group
at each type and use actual compact images. Multiplication
(action) and all productions are continuous, and the image
of a product of finitely many compact sets is closed. Thus
the Euclidean closure is the computed semialgebraic set, not
the real points of an unrelated final algebraic image.

## 5. A finite certificate for compactness after the observation quotient

Let \(V_A\) be the attainable set in the observable affine space
of type \(A\), with its full affine span. The class premise that
\((\det L_g)^2=1\) for every self-context \(g\) at each useful type
is a polynomial identity in context coefficients. Section 1
decides it exactly after Section 2. In dimension zero the
determinant is defined as one. If the test passes, every relevant
self-context is invertible and Sections 3–4 apply ordinarily.

For the boundedness decision look for \(c_A\) and a symmetric
positive definite \(Q_A\) satisfying
\[
       L_g c_A+t_g=c_A,\qquad L_g^T Q_A L_g=Q_A
                 \quad\text{for every actual self-context }g.      \tag{2}
\]
The first constraints are affine linear in \(c_A\) with
coefficients obtained from the degree-one marked spans, and
the second are homogeneous linear in \(Q_A\) with coefficients
from the degree-two spans. Consequently (2) amounts to finite
linear systems plus positive definiteness. Real algebraic
feasibility decides it (or use an open positive definite cone
inside the explicitly computed solution space). When feasible,
we may take \(c_A,Q_A\) in the input real number field: the
linear constrained affine and vector spaces admit bases over it,
and positivity is open in the latter. Rational combinations
of such basis vectors are dense; searching and exact principal
minor tests give a strictly positive solution. Alternatively
quantifier elimination supplies real algebraic witnesses.

Suppose the observed root set is bounded. Section 2 makes
each \(V_A\) bounded. Choose \(r+1\) affinely independent
actual points of \(V_A\), where \(r=\dim(E_A/N_A)\).
Every self-context maps all these points into \(V_A\), so its
linear part and translation are uniformly bounded: each
coefficient is a fixed linear combination of the images of
these \(r+1\) points. Since \((\det L_g)^2=1\), the closure
of the affine self-context monoid in its matrix coordinates
is compact and contains only affine automorphisms. It is a
group: for \(g\) in a compact submonoid of a matrix group,
two arbitrarily late powers can be chosen arbitrarily close,
with their gap tending to infinity. The powers of \(g\) with
those positive gaps tend to identity because inverses on
the compact monoid are uniformly bounded as matrices. The
one-less powers therefore approach \(g^{-1}\), giving its
membership. One can choose the two late powers by taking two
sufficiently far points in a convergent subsequence. Compactness
in the group topology follows from the determinant restriction.
Average one point over this compact group's Haar probability
measure to get a fixed point. Averaging \(L_g^TL_g\) gives
an invariant positive definite form, since each integrand is
strictly positive on every nonzero vector. This proves the
necessity of (2).

Conversely (2) puts every self-context after translation at
\(c_A\) and linear coordinate conjugation into an orthogonal
group. All such monoids then have compact closures. The recursion
in Section 4, starting from finitely many points and using compact
products and images, proves the root bounded. It works with
all type closures and every deleted subgrammar, since the same
type-specific center and form still apply to smaller context
monoids. This proves the necessary and sufficient certificate,
not just a sufficient pointwise contraction bound.

To compute the compact groups, make the fixed-point translation
and the positive-definite square-root conjugation using real
algebraic coefficients. Inside the orthogonal group a compact
subgroup is exactly the real zero set of its vanishing
polynomials. For example the continuous distance to that subgroup
in operator coordinates is invariant under multiplication on the
right by its orthogonal elements. Approximate that function
uniformly on the ambient compact orthogonal group by coordinate
polynomials, then average over the subgroup. Subtract the value
on identity to obtain a polynomial vanishing on the subgroup
and separating a given outside point. This proves the usual
algebraicity assertion. The equations can be computed by Section
3; any real polynomial vanishing on the actual context set is
in the real span of the algebraic-coefficient ones of its degree,
because the evaluation kernel is defined over the fixed number
field in that finite-degree space. Their real zero set is the
compact subgroup. Root closure is then computed as in Section 4
using real quantifier elimination. Its open-test and extremum
consequences follow from density, continuity and compactness.

## 6. Cofinal closures and necessary scope

Let \(N\) be the number of useful types and \(q\ge1\) the maximum
of one and the production arities. A tree of size at least
\((q+1)^{N+1}\) has a root-to-leaf path repeating some type:
otherwise it has at most \(N\) levels and at most
\(1+q+\cdots+q^{N-1}\) nodes. The repeated subcontext contains
at least one production and can be pumped in the same ambient
tree. Let \(g\) be the operator of that context. The arbitrary
late positive powers of \(g\) have Zariski closure containing
\(g\) itself when \(g\) is invertible, by the group argument
and translation of the power monoid. In the bounded volume
regime the same holds for the Euclidean closure in the compact
group. The exterior context and the fixed inside tree are
continuous maps, so the original root value lies in all tail
closures. This proves uniform stabilization of the closures
after the displayed size bound, and hence exact equivalence
for arbitrarily large witnesses passing open tests in the
compact regime. Grammar regularity is retained under the size
restriction: annotate nodes by the capped sum of their child
scores plus one, intersect with the desired final cap, and
view this as another finite typed grammar. Its cycles project
to cycles of the original type, so invertibility/compactness
on the existing coordinates is retained for the recursive
closure computation. In particular one need not re-quotient
this enlarged grammar to use the established certificates.

Volume preservation is essential to the general Euclidean
conclusion. For one type with seed \(0\), unary maps
\(x\mapsto x/3\) and \(x\mapsto (x+2)/3\) produce a set whose
Euclidean closure is the middle-thirds Cantor set, since the
finite ternary strings using digits \(0,2\) are dense in it.
This set is bounded but not semialgebraic (a semialgebraic
subset of the real line is a finite union of intervals and
points). Its affine self-contexts are invertible but contract
volume. With \(x\mapsto x+1\) volume is preserved, yet no
common fixed point exists and the set is unbounded.
With seed \((1,1)\), together with a second seed \((0,1)\) and
\((0,0)\), the map \((x,y)\mapsto(x+y,y)\) preserves volume
and has fixed points but admits no invariant positive definite
form: its powers are unbounded on the full observable space.
Thus neither half of (2) can in general be omitted.

Finally consider a grammar \(A\) whose states are pairs \((u,x)\)
with \(u\) a rational unit octonion and \(x\) a scalar. Use
nullary unit-octonion seeds, and binary multiplication rules
\[
              ((u,x),(v,y))\longmapsto(uv,\,xy+1).
\]
An observer type evaluates just the first coordinate. This is
an honestly multi-affine example with nonassociative multiplication.
The scalar can be unbounded, by repeated binary squares from
\(x=1\), but it is invisible in every context to the observer.
On the surviving normed space each one-hole operator is a product
of left and right multiplications by unit octonions, hence is
orthogonal. Its restriction to the attainable affine hull is
still an affine isometry and has absolute determinant one.
Thus the visible Euclidean closure and strict polynomial tests
are decidable despite arbitrary nesting and unbounded invisible
storage. Division algebra calculations or scalar growth do not
enter the general decision test.

## 7. Algebraic-degree lifting and the scope of the invertibility promise

A useful extension allows general polynomial productions with all
genuine nonlinear dependence confined between different strongly
connected components of the type-dependency graph. Precisely, for
each child slot whose type lies in the parent's component, its
block degree in the production must be at most one; other degrees
are arbitrary finite input integers. Choose a positive integer
\(j_A\) for each type, constant inside a strongly connected
component, so that \(j_B\ge d_i j_A\) whenever \(B\) is a child
in a slot of degree \(d_i\). These inequalities are feasible by
taking components in parent-before-child order and propagating the
finite largest requirements. Then replace each state \(x\) at
\(A\) by its Veronese feature vector \(\Phi_{j_A}(x)\).
Each lifted production is multi-affine in the lifted child blocks,
by the same degree calculation as in Section 1. Only the specified
finite feature variety is reached, by induction on the tree; no
assumption about arbitrary points of the larger feature space is
needed for that identity. Reading off the degree-one coordinates
(or adding an affine observation root) recovers the original output.
Theorems A and B therefore apply to the lifted observable grammar
whenever it passes their respective tests or hypotheses. This is
not a closure theorem for unrestricted recursively nonlinear
polynomial programs.

We also record why testing the invertibility promise in Theorem A
should not be conflated with the explicit volume test in Theorem B.
Take integers or rationals \(A,u,v\) with \(A\) invertible and a
scalar linear-recurrence sequence \(s_n=v^TA^n u\).
Use a child type with seed \(u\) and unary iteration \(z\mapsto Az\).
Let the root be scalar with seeds \(0,1\) and binary production
\[
                          (x,z)\longmapsto x(v^Tz),
\]
where the first child has root type and the second is the separate
iteration type. Then the scalar root self-context multipliers are
exactly the finite products of \(s_n\), including the empty
product. The root is fully observable. The child's invisible
directions are \(\bigcap_{k\ge0}\ker(v^TA^k)\) within the translation
space of its own attainable affine hull: a root context chooses a
scalar and may iterate its plugged child before applying \(v^T\),
and the multiplier is one with the scalar seed 1. This direction
space is \(A\)-invariant. Since \(A\) is invertible, its restriction
and the induced linear part on this quotient are invertible.
The effective promise for all useful types is therefore equivalent
to \(s_n\ne0\) for every nonnegative integer \(n\). Invertible matrix
presentations suffice for the Skolem zero question after checking
a finite initial segment and removing the nilpotent zero-primary
part of an arbitrary recurrence. This is a reduction to the
promise-recognition question, not an undecidability claim about
Skolem or about computing the full singular closure.
