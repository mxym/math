# Exact Artin fibre lengths in finite characteristic

A reduced state diagram in characteristic p sees where an observation
is possible, but not how much nilpotent length is attached to that
state. We compute the lengths even though the thick local algebras
are never lifted to mixed characteristic. Only a finite diagram of
their **integer cyclic-module multiplicities** is lifted.

## 1. Statement

Let p be a prime in binary, and let \(A_v\) be nonzero finite
commutative unital \(\mathbb F_p\)-algebras given by explicit
multiplication tables, bases and units. A supplied tree decomposition
of fixed width w covers the variables and satisfies running intersection.
Each bag t has local ideal generators \(J_t\) and
an additive scalar observable \(\eta_t\) in its tensor algebra.
Write
\[
     R=A_V/\sum_t J_t A_V,\qquad
     \eta=\sum_t\eta_t\quad\text{in }R .
\]
For an original edge with separator S, call its **ambient**
tensor algebra geometrically curvilinear when, after scalar
extension to \(\overline{\mathbb F}_p\), each of its local
Artin factors is a truncated one-variable ring
\(\overline{\mathbb F}_p[\pi]/(\pi^d)\) for some \(d\ge1\).
There need not be a single generator over the small ground
field for the whole separator. Bag algebras, constraints,
and the resulting R need not be curvilinear.

Assume each original separator is geometrically curvilinear.
Let r be the number of distinct values \(\lambda=\eta(x)\)
at the geometric points, not supplied. Then there is a
deterministic algorithm polynomial in the explicit binary
input length L and \(1+r\) at fixed w which returns
\[
       (m, C_m(Z)),\qquad
       C_m(Z)=\prod_{\lambda:\,m(\lambda)=m}(Z-\lambda)
                                                    \tag{1}
\]
with positive integer m in binary and square-free
\(C_m\in\mathbb F_p[Z]\). Here \(m(\lambda)\) is the sum
of the geometric **local Artin lengths** of all points
at value \(\lambda\), not the number of these points and
not reduced modulo p. Total polynomial degree is r.
The algorithm tests the separator hypothesis and recognizes
the empty result. It uses no finite-field polynomial
factorization into irreducibles or common splitting field.
It also gives the characteristic polynomial of multiplication
by \(\eta\) in the compressed form \(\prod_m C_m(Z)^m\).
The main result does not output an expanded characteristic polynomial
or Jordan blocks of \(\eta\); Section 6 gives a separate consequence
under the stronger reduced-separator assumption.

We use [E] for the reduced support construction and its
integer-valued finite étale diagram theorem. In that diagram
the integers are computed by lifting only reduced algebras
and their maps. The earlier characteristic-zero
length-weighted result [Q] provides the module-theoretic
precedent and also distinguishes the support and length passes.
The issue here is to realize the nonreduced length transfers
by an explicit reduced diagram with honest integer weights,
including when local dimensions are multiples of p.

## 2. Local computation without finite-field factorization

Use the following elementary utilities on explicitly sized
\(\mathbb F_p\)-algebras. For a finite Artin algebra A let
\(\mathfrak n_A\) be its nilradical and \(E_A=A/\mathfrak n_A\).
A sufficiently high \(p^a\)-power kills all nilpotents and
is bijective on \(E_A\). Thus the kernel of this linear map
is \(\mathfrak n_A\), and its image is a reduced subalgebra
mapped isomorphically onto \(E_A\) by the quotient.
This gives an explicit coefficient-algebra section
\(E_A\hookrightarrow A\), using only matrix powers, algebra
powers and linear solving. Take \(p^a\ge\dim A\); the bit
size of the exponent is polynomial. The section is independent
of a once the power is high enough, as the reduced image has
stabilized, and works for a product of nonsplit local rings.
Images and powers of ideals are computed as finite spans.
No arbitrary thick algebra is moved to characteristic zero.

We will repeatedly use a **dimension decoration**. Suppose
E is a finite étale algebra and W a finite-dimensional
E-module given by explicit matrices over \(\mathbb F_p\);
we want the ordinary integer values \(d(x)=\dim_{\bar k}W_x\)
at every geometric state \(x\) of E. If necessary extend
scalars to an explicit finite field \(\kappa\) of cardinality
greater than \((D+1)^3\) using the method of [E, §2],
where D bounds the relevant dimensions of E. A separating
primitive element \(c\in E_\kappa\) is found by that same
deterministic search over a polynomially sized collection
of scalars. Its square-free minimal polynomial is G.
Compute the characteristic polynomial H of the action of c
on W after this scalar extension. After geometric splitting,
c has the distinct eigenvalues \(c(x)\) on the components
and
\[
                     H(Z)=\prod_x (Z-c(x))^{d(x)} .
\]
The factors grouping roots of equal multiplicity are recovered
by square-free decomposition, not by irreducible factorization.
This operation works over a perfect finite field: the usual
gcd-with-derivative loop removes multiplicities prime to p,
and a remaining p-th power is replaced by its p-th root
and processed recursively, multiplying the resulting
multiplicity indices by p. Coefficient p-th roots are
inverse Frobenius in the explicit field. All degrees here
are bounded by \(\dim W\), and if \(p>\deg H\) the
derivative-zero recursion is unneeded. Zero-dimensional
components have group polynomial \(G/\gcd(G,H)\).
Use the Chinese remainder theorem on G and its group factors
to write the indicator idempotents in the original E basis
over \(\kappa\). Each descends to \(\mathbb F_p\), since
\(d(x)\) is invariant under absolute Frobenius of the original
module. Thus d is explicitly given as finitely many ordinary
integer values and base-field idempotents, with no reliance
on the dimensions being nonzero modulo p.

In particular an indicator \(e\in E\) defines an allowed
integer diagram function: push the constant 1 from the
algebra \(eE\) to E along the state inclusion corresponding
to the map \(E\to eE,\ a\mapsto ea\). Multiply by its
declared integer value and sum the indicators to decorate E
by d. The idempotents are computed entirely in the finite
field; their integer decorations are evaluated only upon
the lift. This converts small module-rank calculations to
integer-valued reduced diagram functions.

For a separator A, apply this dimension computation to the
\(E_A\)-module \(\mathfrak n_A/\mathfrak n_A^2\). A geometric
local factor is curvilinear exactly when that module's local
dimension is at most one. To see the nontrivial implication,
if the local maximal ideal has one generator modulo its
square, repeated substitution using nilpotence shows that
one element \(\pi\) generates the ideal. The successive
powers of the ideal have one-dimensional graded terms until
they vanish: if \(\pi^j\ne0\) then \(\pi^j\notin(\pi^{j+1})\),
since \(1-c\pi\) is a unit. The elements \(1,\pi,\ldots\)
span and are independent up to the first zero power,
giving the stated truncated ring. A zero cotangent space
similarly gives the residue field. This tests the hypothesis
without choosing a uniformizer in an explicitly split field.
Only the intrinsic powers \(\mathfrak n_A^j\) are used by
the algorithm.

## 3. Support pass and bag arity

The set of geometric points and values is exactly the set
after all variable algebras are reduced and local tests are
projected. Indeed a character annihilates nilpotents, and
the universal property of the tensor identifies feasible
characters with compatible tuples of variable characters
passing each local test. Keeping only these points in the
support pass does not remove any of the thick lengths
from the later calculation.

We first reduce arbitrary arity to a bound depending only
on w, **without copying thick bags**. Root the supplied tree.
For each original bag t group its children by the actual
separator variable set \(U=B_t^{\rm scope}\cap B_c^{\rm scope}\).
There are at most \(2^{w+1}\) different groups. Replace
the edges from t to the children in the same group by
one binary fan of auxiliary bags, all with scope exactly U.
Attach the children at its leaves, and put no constraints
or observable summands on any new bag. Each new edge in
this fan has separator exactly U, including the edge into
t and the edges to its original children. Its ambient
algebra satisfies the original curvilinear hypothesis.
Running intersection is preserved: a variable used both
at t and in the corresponding child branch already had
to be in U, and all such variables are present throughout
the connecting fan. Variables outside t keep their old
connected subtrees, and variables in t but outside U
are not needed along this group. The number of bags grows
linearly, local width does not increase, and no variable,
constraint or summand of the global algebra is duplicated.
Thus every node has at most \(g=2^{w+1}\) children (the
new fan nodes have at most two). Empty U is permitted.

Use [E, §5] to get the pruned geometric diagram: the viable
bag label algebras \(B_t\), the reduced join algebras \(F_t\),
and the reduced message algebras \(E_t\) representing
(boundary character, inside additive value). The same
construction of [E, §5] works with at most g children
at once, taking the tensor with one factor per child.
There is no need to copy any bag further. At the root
\(E_t=\mathbb F_p[Z]/(C)\) with C square-free of degree r.
For every viable separator label an outside completion
can be fixed, which shows by additive injectivity that
there are at most r inside values over that label.
The join dimension is at most the viable bag dimension
times the dimensions of its at most g child messages.
Since g depends only on w, this is polynomial in L and
\(1+r\).

## 4. Thick transfer through curvilinear separators

For the subtree at t, let \(R_t\) be its original algebra
with its own tests, before attaching anything outside.
Let \(P_t\) denote its ambient separator to its parent,
with \(P_t=\mathbb F_p\) at the root. Over the algebraic
closure decompose \(R_t\) into its Artin local factors
and group them by the corresponding separator character s
and inside value a. A viable \((s,a)\) is exactly a state
of \(E_t\); any inside solution at its s can be pasted
to an outside completion because the separation is genuine.
Thus we do not lose the true inside module by using only
the labels supplied by the support pass.

For the fixed group \((s,a)\), consider its vector space as
a module over the geometric local factor of \(P_t\) at s.
This ring is \(\bar k[\pi]/(\pi^d)\), so the module
decomposes into cyclic blocks
\(\bar k[\pi]/(\pi^j)\) for \(1\le j\le d\).
This is ordinary nilpotent Jordan decomposition of
multiplication by \(\pi\) on the module; it does not
make any Jordan assertion about \(\eta\). These
multiplicities \(W_{t,j}(s,a)\) are ordinary nonnegative
integers. The actual choice of generator \(\pi\) does
not affect them, because its powers generate the intrinsic
powers of the maximal ideal. We build their reduced
integer diagram, not the modules themselves. Pad the
possible j to \(\dim P_t\) with zero when necessary.

Let \(L_t=A_{B_t^{\rm scope}}/J_t\) be the **local** thick
bag quotient (with only this bag's tests); call its reduced
label algebra \(L_t^{\rm red}\). This includes some labels
not globally viable, which may later be ignored. Let
\(S_i\) be the original ambient separator to child i.
For each tuple of child lengths \(\ell_i\in[1,\dim S_i]\)
and for each \(j=0,\ldots,\dim P_t+1\), form the small
local quotient
\[
 D_{\ell,j}=L_t\bigg/
       \left(\sum_i\mathfrak n_{S_i}^{\ell_i}L_t+
                              \mathfrak n_{P_t}^{j}L_t\right).       \tag{2}
\]
Here each ideal is pulled through its given ambient map
into the local bag and then extended. For \(j=0\) the
entire quotient is zero; for the top j the last term is
zero. With no children the first sum is absent. Every
quotient is explicit, of size at most that of the local
bag, whether or not any map is flat or injective.
The coefficient-algebra section \(L_t^{\rm red}\to L_t\)
makes it a module over the local reduced labels. Apply
Section 2 to compute the exact dimension
\(d_{\ell,j}(b)\) over each geometric local label b, as
integer decorations on \(L_t^{\rm red}\).
Set
\[
   c_{\ell,j}(b)=2d_{\ell,j}(b)-d_{\ell,j-1}(b)-d_{\ell,j+1}(b).
                                                                  \tag{3}
\]
For \(1\le j\le\dim P_t\) this is the multiplicity of
cyclic length j over the parent separator in the
b-factor of \(L_t/\sum_i\mathfrak n_{S_i}^{\ell_i}L_t\):
a size-k cyclic block contributes \(\min(j,k)\) to the
j-th quotient dimension. These are nonnegative **integers**,
not their residues in \(\mathbb F_p\).

Over the algebraic closure the gluing is tensor product
over the original separators:
\[
   R_t\simeq L_t\otimes_{S_1} R_1\otimes_{S_2}R_2
                  \otimes_{S_3}\cdots
                                                                  \tag{4}
\]
using only its present children. This follows from the
universal property of the tensor quotient, since any
overlap between subtrees is contained in the bag by
running intersection. In a compatible tuple of geometric
bag and child labels in \(F_t\), taking the corresponding
sections of (4) matches exactly the same separator
character. For fixed child module sizes \(\ell_i\), tensoring
\(S_i/(\pi_i^{\ell_i})\) with the bag is precisely quotienting
the bag by the image of \(\pi_i^{\ell_i}\); no freeness
assumption is needed. The image ideal is the extension of
\(\mathfrak n_{S_i}^{\ell_i}\) on this geometric component.
With more than one child separator the image ideals are summed,
even if their images overlap. The construction respects
direct sums of modules, so for each tuple \(\ell\) every
copy contributes \(c_{\ell,j}(b)\) parent cyclic blocks,
and the number of copies is the product of its child
multiplicities. The additive value is constant on the
geometric labels in this tuple, regardless of the
nilpotent parts of their observables, so summing over
the projection to \(E_t\) is legitimate.

## 5. Integer diagram and output

Use \(F_t\to E_t\) to denote the map on states (the
associated algebra map goes in the opposite direction).
Pull the functions \(c_{\ell,j}\) from \(L_t^{\rm red}\)
to the viable bag and then to \(F_t\). Pull each child
function \(W_{i,\ell_i}\) back from its message algebra.
The induction described above is exactly the formula
\[
 W_{t,j} = \sum_{\ell} (F_t\to E_t)_*
                \left(c_{\ell,j}\prod_i W_{i,\ell_i}\right).
                                                                  \tag{5}
\]
Empty child products are 1. Decorations and subtraction
in (3) are legitimate uses of ordinary integer constants
and arithmetic in [E]. At no point do we count by a trace
directly in characteristic p or try to lift all constraints
in (4). Only (5) and the finite étale state diagram
are lifted.

At the root the separator is the base field, so only j=1
is present and \(W_{t,1}(\lambda)=m(\lambda)\), the
total geometric length in that fibre. Every used
geometric point of a nonzero finite algebra has positive
length. Each root value therefore has positive weight.
A bound for this final integer function is
\(\prod_v\dim A_v\). Its binary length is polynomial, even
when the actual total dimension is exponential.
Apply the diagram theorem of [E] to get the distinct
ordinary integer values and their indicator idempotents
\(e_m\) in the root algebra. Then \(C_m=\gcd(C,e_m-1)\)
as in the reduced case. This gives (1).
For the characteristic polynomial, multiplication by \(\eta\)
on a geometric local factor with residue value \(\lambda\)
is \(\lambda I\) plus a nilpotent, so contributes \((Z-\lambda)\)
to the power of that factor's dimension.

At fixed width the local quotient dimensions and separator
length bounds are polynomial in L. The fixed arity bound g gives only
polynomially many local \((\ell,j)\) possibilities.
The support join dimensions are polynomial in \(L,1+r\),
independent of thick lengths. The decoration operations,
finite fields, polynomial square-free multiplicity decompositions
and diagrams use arithmetic on explicit polynomial-size
tables and have polynomial bit cost. No direct sum with
an exponential number of copies is built. This finishes
the theorem on the original supplied decomposition.

## 6. Consequence for Jordan data at reduced separators

For clarity the distinction from full Jordan data can also
be made exact in this characteristic. If the **original**
separators are reduced, apply the following consequence of
the length theorem. Split every local observable into its
component in the coefficient algebra from Section 2 and
its nilpotent remainder. These sum to commuting
\(\sigma,N\) with \(\eta=\sigma+N\), and multiplication by
\(\sigma\) is semisimple. If \(n_t\) is the local nilpotent
remainder, \(n_t^{\dim A_{B_t^{\rm scope}}}=0\).
A sufficient common bound for the index of every partial
sum is
\[
                    M=1+\sum_t(\dim A_{B_t^{\rm scope}}-1).
\]
Indeed in every multinomial term of a power of order M,
some local exponent reaches its nilpotence bound. This
argument works also in small characteristic.

Use the reduced-only fan construction of [J, §3] (proved
there over the rationals but valid over every perfect field)
to give at most two children without creating nonreduced
old separators. A variable with nonreduced ambient algebra
can occur in only one original bag under the reduced
separator hypothesis. So one may duplicate just the reduced
variable subset of a bag and put its full payload in one
attached leaf. For each node put one variable
\(T_t\) with algebra \(\mathbb F_p[T_t]/(T_t^M)\) in that
bag and its parent. Add the local equations telling \(T_t\)
to be \(n_t\) plus the sum of child accumulators. All
partial sums satisfy the truncations. Imposing \(T_{\rm root}^j=0\)
makes the resulting algebra exactly \(R/(N^j)\), by
substitution in the two directions, not just on geometric
points. The new ambient separators are old reduced
algebras tensored with a one-variable truncated ring;
these are geometrically curvilinear. The width increases
by at most three.

Apply the theorem to each \(R/(N^j)\) with observable
\(\sigma\), writing \(m_j(\lambda)\) for its exact grouped
integer lengths. These all have the original support C
because quotient by a nilpotent removes no geometric
points. As usual put \(m_0=0,m_{M+1}=m_M\).
At \(\lambda\), a size-b nilpotent Jordan block contributes
\(\min(b,j)\) to \(m_j\), so the exact size-j block count
is \(2m_j-m_{j-1}-m_{j+1}\). The counts are not subtracted
in the finite field. To realize the integer function,
refine the three successive group partitions using gcds
of their square-free group polynomials, perform the
ordinary integer difference for each group, and multiply
groups with equal answer. There are polynomially many
such intersections and calls. This is a full Jordan
profile over all geometric visible labels for reduced
original separators in arbitrary prime characteristic.
It is not a claim for nonreduced curvilinear original
separators, even though their total-length problem was solved
above.

## 7. Limits

This proof counts the sums of Artin lengths by visible
value; it does not distinguish individual points sharing
that value and it does not determine the Jordan type
of the additive observable itself without the additional
reduced-separator assumption in Section 6. In particular the
curvilinear separator is used for child **module types**,
not for any presentation of the whole global algebra.
The same-scope fan in Section 3 only duplicates allowed
separator algebras; it is not an arbitrary thick bag
duplication claim. All derivations
are in the commutative finite algebra model and do not
address geometric counting on an arbitrary positive
dimensional variety.
