# Exact normal slices for algebra representations over nilpotent thickenings

## 1. The normal bimodule and the two slice statements

Let \(O\) be a DVR, with residue field \(k\), and let \(A\) be a
finitely presented unital associative \(O\)-algebra. No flatness or
separability of \(A\) is assumed. Write \(E=\operatorname{Mat}_n(O)\).
Fix a unital \(O\)-subalgebra \(P\subset E\) that is an \(O\)-module
direct summand. In particular its image \(\bar P\subset E_k\) under
reduction is canonically \(P\otimes_O k\). Fix a residue
representation
\[
                     \rho_0:\bar A=A\otimes_Ok\longrightarrow\bar P.
\]
Our test rings \(S\) are commutative local Artinian \(O\)-algebras
with specified residue \(k\), inducing the given residue map from
\(O\). Write \(\mathfrak m_S\) for their maximal ideals. This includes
all DVR quotients of positive length and also the dual numbers via
\(O\to k\). A framed lift denotes an actual tuple of generator
matrices with fixed residue, without quotienting by conjugation.
Write \(\mathrm D(S)\) for all such lifts into \(E_S\) and
\(\mathrm D_P(S)\) for those into \(P_S\).

The vector space
\[
                    T=E_k/\bar P
\]
is a \(\bar A\)-bimodule by left and right multiplication using
\(\rho_0\). This assertion uses closure of \(\bar P\) under
multiplication; \(\bar P\) need not be a two-sided ideal in \(E_k\).
Let
\[
 h=\dim_k HH^0(\bar A,T),\qquad
 c=\dim_k T-h,\qquad HH^1(\bar A,T)=
           \operatorname{Der}_k(\bar A,T)/\operatorname{Inn}(\bar A,T).
\]
Only degree zero and one Hochschild groups are used in the positive
theorem. A normal reduction of a given lift \(\rho\) is a right coset
\[
                   gP_1(S),\qquad
 P_1(S)=1+\mathfrak m_S P_S,\qquad
 g\in G_1(S)=1+\mathfrak m_S E_S,
 \quad g^{-1}\rho(A)g\subset P_S .
\]
All matrices in these two groups are units, with inverses given by
a finite geometric series. For a flag stabilizer algebra \(P\),
these are exactly the stable lifted direct-summand flags reducing
to the specified flag. The condition is not a statement about all
unmarked residue flags.

**Theorem A (normal slice and reductions).** If
\(HH^1(\bar A,T)=0\), there are functorial bijections, after a
fixed choice of linear complements and coordinates over \(O\),
\[
 \mathrm D(S)\ \simeq\ \mathrm D_P(S)\times\mathfrak m_S^{\,c},
 \qquad 
 \{(\rho,\text{normal reduction})\}\ \simeq\
                    \mathrm D(S)\times\mathfrak m_S^{\,h}.     \tag{1}
\]
In particular, relative to any actual lift to \(O/\pi^L\),
a prescribed normal reduction at level \(j\le L\) lifts in
exactly \(q^{(L-j)h}\) ways if \(|k|=q<\infty\). The framed
counts at level \(L\) differ by the factor \(q^{(L-1)c}\).
The same relative reduction statement holds in any surjection
of test rings, replacing the power of \(q\) by the cardinality
of the kernel to the power \(h\), if this is finite.

**Theorem B (optimal supports of split residues).** Suppose
\(\rho_0=\bigoplus_i M_i\) in a fixed block basis. A matrix support
is specified by a preorder on the block labels: the \((i,j)\)
block is allowed when \(i\preceq j\). Thus the associated block
pattern is a subalgebra. Every framed lift can be conjugated
into this pattern by a matrix congruent to \(1\) if and only if
\[
           \operatorname{Ext}^1_{\bar A}(M_j,M_i)=0
                 \quad\text{for every missing block }(i,j).   \tag{2}
\]
The quantifier is over all test rings; a missing direction is
already detected over the dual numbers. If every diagonal
\(M_i\) lifts to \(O/\pi^2\), the negative witness can be made
at that actual DVR level. For a constant algebra over
\(k[[t]]\), a single missing direction even gives a genuine
\(t\)-adic witness.

Consequently the finest universal preorder is the transitive,
reflexive closure of the directed support with the arrow
\(j\to i\) when \(\operatorname{Ext}^1(M_j,M_i)\ne0\).
In particular, block upper triangularization may group the
strongly connected components and topologically order the
quotient. Among ordered partitions of the original marked
blocks, the least possible universal largest block dimension
is
\[
                  \max_C\sum_{i\in C}\dim_k M_i,              \tag{3}
\]
where \(C\) runs through those components. This remains least
even when the ordered partition may depend on the lift: one
dual-number lift simultaneously forces all the directed
edges. For isotypic blocks of a semisimple residue this also
applies to conjugators whose reduction commutes with \(\rho_0\),
not necessarily to the identity reduction alone: such residue
automorphisms are block diagonal. Here the partitions
always group whole original blocks. We do not assert (3) for
arbitrary unmarked nonsemisimple summands, or for adaptive
orders restricted to exact DVR points.

**Theorem C (separated similarity blocks).** Suppose
\(\rho_0=\bigoplus_i M_i\), with no common indecomposable
isomorphism type between different \(M_i\), and all ordered
cross \(\operatorname{Ext}^1(M_j,M_i)=0\). Then the ordinary
similarity classes of lifts are in bijection with the product
of the ordinary similarity classes of the individual lifted
modules. Here both sides are restricted to the stated residue
types, not all representations of those dimensions.
For actual lifts \(X_i\), put
\(d=\sum_{i\ne j}\dim_k \operatorname{Hom}_{\bar A}(M_j,M_i)\).
Each ordered cross Hom at any test ring is free of the
corresponding rank with reduction onto the residue Hom.
For finite \(S=O/\pi^L\), the exact stabilizer size is
\[
 |\operatorname{Aut}(\bigoplus_i X_i)|
                  = q^{L d}\prod_i |\operatorname{Aut}(X_i)|. \tag{4}
\]
Thus the sum of reciprocal automorphism sizes is the product
of the corresponding sums for the blocks times \(q^{-L d}\).
The undirected connected components of the cross-Ext graph
on indecomposable isomorphism types, retaining each full
multiplicity, always give such a division when that graph
is disconnected. Cross Hom need not vanish, and no central
idempotent of \(A\) separating the types is required.

## 2. A unique digitwise normal form

Fix a finite list \(x_1,\ldots,x_s\) of algebra generators.
Derivations, including inner derivations, are determined by
their values at the generators. View them as linear
subspaces of \(T^s\). The inner map is
\[
         d^0(z)(a)=\rho_0(a)z-z\rho_0(a),\qquad z\in T.
\]
Write \(H=\ker d^0\), choose a complement \(U\) to \(H\) in
\(T\), and choose a linear map \(\ell:T^s\to U\) such that
\(\ell d^0\) on \(U\) is the identity. Choose an \(O\)-linear
complement \(T_O\) to \(P\) in \(E\), with projection
\(\operatorname{pr}:E\to T_O\), and lift all these vector-space
coordinates to free direct summands \(H_O,U_O\) of \(T_O\) and a
linear \(\ell_O:T_O^s\to U_O\). Bases may be lifted because
their reductions are bases. The lifts need not extend
the bimodule action to a separate algebra on \(T_O\).

For a fixed \(\rho\in\mathrm D(S)\), and \(h'\in\mathfrak m_S H_O(S)\),
use the map
\[
 \Psi_{\rho,h'}(u)=
 \ell_O\operatorname{pr}
     \left( (1+h'+u)^{-1}\rho(x_i)(1+h'+u)\right)_{i=1}^s ,
 \qquad u\in\mathfrak m_S U_O(S).
\]
The values are in \(\mathfrak m_S U_O(S)\). Changing \(u\) by
\(\delta\in\mathfrak m_S^j U_O(S)\) changes \(\Psi\) by \(\delta\)
modulo \(\mathfrak m_S^{j+1}\): at the first nonzero level only
the residue commutator and \(\ell d^0|_U=1\) remain.
Therefore \(\Psi=0\) has a unique solution, found one digit at a
time. This argument uses only nilpotence of \(\mathfrak m_S\), not
DVR coordinates or inverses of integers. The same argument
handles any given value in the maximal ideal, and works
naturally in maps of test rings.

Let \(\rho'=(1+h'+u)^{-1}\rho(1+h'+u)\) for this solution.
If some generator still has nonzero outside projection, let
\(j\ge1\) be the first nonzero degree in the filtration by
powers of \(\mathfrak m_S\). All algebra elements have their
outside coefficients in \(\mathfrak m_S^j\) because the
pattern \(P_S\) is an algebra. The first outside
coefficient is a derivation
\[
        \bar A\longrightarrow T\otimes_k
                    (\mathfrak m_S^j/\mathfrak m_S^{j+1}).
\]
Indeed the product of two inside entries is inside; the
terms with one outside entry interact at that degree only
with the appropriate residue actions, and two outside
entries are too deep. The map depends only on the residue
of \(a\in A\) since it is \(O\)-linear and the indicated
coefficient space is killed by the maximal ideal.
If \(HH^1(\bar A,T)=0\), this first outside coefficient belongs,
in each coefficient coordinate, to the image of \(d^0\).
On that image \(\ell\) is injective, whereas \(\Psi=0\) kills it.
This contradiction proves \(\rho'\in\mathrm D_P(S)\).

With \(h'=0\), the resulting factorization is inverse to
\((Y,u)\mapsto (1+u)Y(1+u)^{-1}\) for \(\rho_P=Y\);
uniqueness follows from the same leading coordinate test
applied to \(\Psi_{\rho,0}\). This proves the first part of (1).

Every element of \(G_1(S)\) has a unique factorization
\((1+z)p\) where \(z\in\mathfrak m_S T_O(S)\) and \(p\in P_1(S)\).
To see this, solve the equation for \(z\) and \(p-1\) digitwise:
its first change at every new level is the direct sum map
\((\delta_z,\delta_{p-1})\mapsto\delta_z+\delta_{p-1}\).
Thus right cosets of \(P_1(S)\) are uniquely parametrized by \(z\).
Putting \(z=h'+u\), the normal reductions are exactly the solutions
above for each choice of \(h'\). This proves the second part of (1).
If \(P\) stabilizes a direct flag, all lifts of the marked residue flag
occur in these cosets: choose adapted lifted bases, then adjust
their residue by its flag stabilizer to get a basis change
congruent to the identity. This gives the stated interpretation.

Both bijections are compatible with reduction of all data,
since they are specified by unique solutions of the same equations.
For a fixed lift over \(S'\) and a prescribed coset over \(S\),
lift its \(h'\)-coordinate freely through \(\mathfrak m_{S'}^h\);
there are precisely \(|\ker(S'\to S)|^h\) choices.
The same lifting also proves formal smoothness of the normal
reductions over the framed deformation functor in the claimed
range. The coordinate description is stronger than only giving
a tangent dimension.

For explicit presentations and residue matrices the condition
itself involves just finite linear algebra: evaluate the
derivative of each defining relation on \(T^s\) using the product
rule and the given residue actions. The joint kernel is exactly
\(\operatorname{Der}(\bar A,T)\) because a derivation on generators
descends precisely when it kills the relation generators.
Its quotient by the image of \(d^0\) gives \(HH^1\).
When ring arithmetic is given, the normal slice can then be
computed at precision \(L\) by at most \(L-1\) such digit solves,
using the same linear inverse on tangent coordinates.
This is an exact arithmetic construction for supplied
presentations; no polynomial-in-\(\log L\) output claim is made.

For an explicit non-pattern example, take \(A=O[X]/(X^2)\)
and \(P=\operatorname{Mat}_2(O)\otimes I_2\) inside
\(\operatorname{Mat}_4(O)\). At the residue \(J_2\otimes I_2\),
the normal bimodule is
\(\operatorname{Mat}_2(k)\otimes(\operatorname{Mat}_2(k)/kI_2)\),
with the left and right \(\bar A\)-actions on the first factor.
The size-two module is regular, with self \(\operatorname{Ext}^1=0\)
and endomorphism dimension two. The second tensor factor has
dimension three, so \(h=c=6\). A lift into \(P\) is a size-two
square-zero matrix with residue \(J_2\). Since its upper-right
entry \(b\) is a unit, the relation forces the lower-right
entry to be \(-a\) and the lower-left entry to be \(-a^2/b\),
where \(a\equiv0,\ b\equiv1\bmod\pi\) are free choices;
these conditions also suffice. Thus the full framed fibre has
exactly \(q^{8(L-1)}\) points, and every one has
\(q^{6(L-1)}\) normal reductions. The subalgebra in this example
is not a zero pattern.

## 3. Ordered patterns, with or without split residue

For the split residue and an allowed preorder pattern, \(T\) is
the direct sum of the omitted block spaces
\(\operatorname{Hom}_k(M_j,M_i)\) as \(\bar A\)-bimodules.
In this coefficient space, a derivation is precisely the
off-diagonal block defining a module extension
\[
 \rho(a)=
 \begin{pmatrix}\rho_i(a)&\delta(a)\\0&\rho_j(a)\end{pmatrix},
\]
after splitting the two underlying vector spaces. Changing
the vector-space splitting adds an inner derivation. Thus
\[
 HH^1(\bar A,\operatorname{Hom}_k(M_j,M_i))
                   =\operatorname{Ext}^1_{\bar A}(M_j,M_i),
 \qquad
 HH^0(\bar A,\operatorname{Hom}_k(M_j,M_i))
                   =\operatorname{Hom}_{\bar A}(M_j,M_i).
\]
This proves the sufficiency of (2) including the parameters \(c,h\).

Conversely, let an omitted block contain a nonzero extension
class and represent it by a derivation \(\gamma\).
At \(k[\epsilon]/(\epsilon^2)\) use \(\rho_0+\epsilon\gamma\)
in that block only. It is a representation by the derivation
identity. A near-identity conjugation can change its leading
block only by an inner derivation, so it cannot be made zero.
If individual block lifts at \(O/\pi^2\) exist, start with
their block direct sum and add the same first coefficient
in \(\pi E/\pi^2 E\). This gives a representation by the same
derivation identity and no such conjugation. In an
equal-characteristic constant family \(A=A_k\otimes_k k[[t]]\),
\(\rho_0+t\gamma\) is an actual representation even before
reducing, since a single strictly off-diagonal block has
zero product with itself. Its reduction at \(t^2\) detects
the failure of any near-identity reduction to the pattern.

All valid preorders must therefore contain every directed
Ext edge. The orientation convention is that an edge \(j\to i\)
requires that row \(i\) be allowed in column \(j\), i.e.
\(i\preceq j\). The transitive reflexive closure is itself
permitted and gives the finest universal pattern.
For adaptive ordered partitions, in dual numbers choose a
nonzero extension class on every nonzero ordered cross
space simultaneously, using additivity at the square-zero
level. No near-identity change can delete any of those blocks.
Any pattern that is block upper triangular for that lift must
therefore put all labels of each directed strongly connected
component in one block. Conversely, the component order on
the acyclic quotient works uniformly. This gives (3) with
possibly unequal dimensions. An arbitrary residue automorphism
of a semisimple direct sum of distinct isotypic pieces is
block diagonal by vanishing of cross Hom, and conjugates
nonzero edge classes to nonzero edge classes. Thus it
does not remove the negative witness. This argument does
not extend to arbitrary unmarked nonsemisimple flags.

There is a useful positive case even when the residue
representation is already in a preorder pattern but is
*not* block diagonal. First group labels into the equivalence blocks defined by
\(i\preceq j\) and \(j\preceq i\) simultaneously; the quotient is a
partial order. Take a linear extension written
so every strict allowed matrix block is above the diagonal.
The diagonal blocks \(M_i\) of the actual pattern-valued
\(\rho_0\) are then representations themselves.
Filter the missing block spaces of \(T\) by row index minus
column index, with smaller differences first. Strict upper
entries of \(\rho_0\) lower this difference on either side,
and any product entering \(\bar P\) is zero in \(T\).
The graded coefficient bimodule therefore decomposes into
the same omitted block Hom spaces with diagonal actions.
If their cross \(\operatorname{Ext}^1\)'s vanish, the long exact
cohomology sequences give \(HH^1(\bar A,T)=0\). They also
show that the dimensions of \(HH^0\) add (the subsequent
\(HH^1\) terms of the smaller filtered pieces vanish).
This yields the exact same \(h\) from those Hom spaces
for a nonsplit marked invariant flag. It is a sufficient
condition here, not an iff like the split-block case.

## 4. Exact cross intertwiners and ordinary classes

Take any actual lifts \(X_i,X_j\) at a test ring \(S\).
For a tentative \(f:S^{\dim M_j}\to S^{\dim M_i}\), its error
\[
                    X_i(a)f-fX_j(a)
\]
satisfies the derivation identity between these two module
actions. When the error vanishes through degree \(r-1\),
its degree-\(r\) projection is a derivation into the
residue Hom space with coefficients
\(\mathfrak m_S^r/\mathfrak m_S^{r+1}\). Cross Ext vanishing
makes it inner; correcting \(f\) by one digit removes it.
Therefore every residue Hom lifts. Choose lifts of a basis:
their span is free because projection to a chosen residue
Hom-coordinate summand has matrix invertible modulo the
maximal ideal. Subtracting this span from any exact Hom
leaves a map in a fixed complementary coordinate space.
If this remainder were nonzero, its first nonzero digit
would be a residue Hom in that complement, impossible.
This gives all the cross Hom freeness in Theorem C.

Now use the diagonal (no cross blocks) case of Theorem A
to put all framed lifts into direct-sum form.
Suppose \(X=\oplus X_i\) and \(Y=\oplus Y_i\) are isomorphic.
The residue of an isomorphism, with the marked residues in
both, belongs to \(\operatorname{Aut}_{\bar A}(\oplus M_i)\).
In the endomorphism algebra of a finite direct sum of
indecomposables, maps between nonisomorphic indecomposable
summands lie in the matrix radical, and the quotient is
the product of the matrix algebras over the residue
division rings of each isomorphism type. This is the
ordinary Krull–Schmidt radical description: endomorphism
rings of indecomposables are local, and a composition
through a nonisomorphic indecomposable cannot be a unit
by the splitting of any such unit factorization.
With the stipulated disjoint types, invertibility is
therefore equivalent to invertibility of every diagonal
block in the residue endomorphism algebra. Each diagonal
block of the given isomorphism is a true intertwiner of
the two lifts and is invertible over \(S\) by its residue.
Thus \(X_i\simeq Y_i\) for all \(i\). The reverse implication
is given by a block direct sum. The proof concerns isomorphism
classes; it does not identify the full groupoid with a
product of groupoids because cross maps remain.

For an automorphism of \(X\), a tuple of arbitrary
cross intertwiners and diagonal intertwiners is invertible
exactly when all its diagonal blocks are. Thus (4) follows
from freeness of the cross Hom spaces and the residue unit
criterion. Finally summing reciprocal automorphism sizes
over the product of similarity classes gives the mass formula.
It is an exact finite statement and does not assume the
diagonal deformation problems themselves are unobstructed.

## 5. Two distinct boundaries

For a general, not necessarily split, residue in \(P\), the
condition detected just by universal first-order conjugation
is that the natural map
\[
  HH^1(\bar A,E_k)\longrightarrow HH^1(\bar A,T)
\]
be zero, not that the target be zero. Indeed a dual-number
lift differs from \(\rho_0\) by a derivation into \(E_k\);
conjugation changes its projection into \(T\) by exactly an
inner derivation. The first-order condition alone does not
imply all-depth lifting of a normal reduction, and there is
no uniform finite testing depth from the residue model alone.

For a concrete delayed obstruction, fix odd \(b\ge1\), take
\(A=O[X]/(X^2-\pi^b)\), \(n=2\), \(P\) the upper triangular
algebra, and \(\rho_0(X)=J=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)\).
Its residue module is the rank-one regular \(\bar A\)-module,
so its self \(\operatorname{Ext}^1\) vanishes. The quotient
\(T\) is the single lower block with trivial \(X\)-actions,
so \(HH^1(\bar A,T)\) has dimension one (the value at \(X\)
is arbitrary and no inner derivation is nonzero).
Any lift on \(O/\pi^L\) has cyclic vector \(w=e_2\): the
columns \(Xw,w\) form an adapted basis reducing to the given
basis. In that basis its matrix is
\(\left(\begin{smallmatrix}0&1\\\pi^b&0\end{smallmatrix}\right)\).
A stable lifted line reducing to \(ke_1\) is then precisely
a line \((1,s)\) with \(s\in(\pi)\) and \(s^2=\pi^b\).
There is such a line at every \(L\le b\), but none at any
\(L\ge b+1\), since a square with nonvanishing residue
valuation below \(L\) must have even valuation. The twin
facts “every earlier representation has some stable line”
and “every *specified* earlier line lifts” are not the same;
the example proves only the former and the eventual failure.
In all examples the residue representation and flag can
be fixed while \(b\) increases.

Finally the adaptive SCC width in Theorem B is a theorem
about all nilpotent thickenings, and not about choosing a
new block order for each exact DVR family. A constant
counterexample to that extrapolation is the two-vertex
quiver with one arrow each way, and both products zero.
The same quiver is used for a field-geometric comparison in
Crawley-Boevey–Schröer, §12.6; here it separates exact DVR
points from nilpotent thickenings.
Use residue dimension one at each vertex, with both
arrows zero. The two vertex idempotents split the underlying
\(O\)-module into rank-one pieces in every lift (choose
bases of their summands). The two scalar arrows \(a,b\)
then satisfy \(ab=0\). Over a DVR, at least one is identically
zero, so an order with one-dimensional triangular blocks
can be chosen for each lift. At the first square-zero
thickening take both arrows \(\epsilon\ne0\). It is a
legitimate representation, and neither lifted vertex
line is invariant under both arrows. In fact a stable
line reducing to a vertex must be that vertex line,
since its residue vertex idempotent acts by the
corresponding scalar idempotent exactly. Thus arbitrary
adaptive ordering really requires the two-vertex block at
that finite level, as (3) predicts. This does not conflict
with the single missing-edge arc obstruction in Theorem B,
which concerns one *fixed* proposed pattern.
