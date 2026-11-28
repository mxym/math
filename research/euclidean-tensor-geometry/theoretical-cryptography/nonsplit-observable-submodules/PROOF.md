# Exact contextual compilation with nonsplit coefficient algebras

An exact observation compiler should not have to construct the number
field of an invisible intermediate quantity. We show this for finite
tree evaluations with nonsplit local variable domains, even over the
complex numbers and even when observation maps are singular. The
computation is deterministic. A formal-weight argument is used only to
prove bit bounds for canonical subspace tables; it is not an algorithmic
randomness assumption.

## 1. Scope and statement

Each input variable v is described by a finite commutative unital rational
algebra A_v with explicit vector-space basis and multiplication table.
Its choices are the complex characters A_v -> C. A supplied tree of bags
covers variable scopes and has the running-intersection property. A local
constraint tests that one assigned tensor-algebra element vanishes at the
chosen tuple of characters. Local observation data are tensors of elements
of such bag algebras. In the main example these data are the entries of
square matrices; the observed value is their ordered product. Within a
bag, fix a sequence of its local factors and the products exported by its
children, with each child occupying one uninterrupted slot. This order
allows arbitrary noncommuting and singular matrices. Matrix entries need
not be real.

More generally the product at a bag can be prescribed by an explicit tree
of linear and bilinear operations whose coefficients are elements of its
bag algebra. The leaves are local vectors or imported child vectors; each
child export is used exactly once. A constant extra coordinate can be used
if it is desirable to ignore some numerical child coordinates while still
counting that child's choices. No work is
compressed into a shared circuit that can repeat an occurrence exponentially
many times. A configuration specifies all variable choices, and has one
deterministic evaluation. Every configuration counts once, whatever its
observation is.

Let A be the maximum dimension of a reduced bag algebra, d the maximum
coordinate dimension of a vector occurrence, and L the total explicit input
bit length, including all bases, tensor tables, and supplied occurrence data.
Write r for the actual number of distinct full observations, not an input
promise. A computable integer h<=d will be the largest observable subspace
dimension at a globally live boundary character. There is a deterministic
algorithm of bit cost poly(L,A,d,max(1,r^h)) which outputs all exact
observation fibres as a disjoint, product/union DAG, with exact counts and
ranked retrieval. In particular fixed d gives an output-sensitive bound
without any bound on the reachable partial supports or any supplied common
splitting field. For k by k matrix products one may use d=k^2. We treat an
empty feasible set separately. If r>0 and h=0, the convention r^0=1 applies.

The statement strengthens the earlier contextual-quotient result, in which
arbitrary singular operations required one explicit common number field,
and the nonsplit complex version required invertible matrix products. Here
the small canonical intermediate is a quotient **signature**, not a
representative actual product; the actual product need not belong to a
small number field.

## 2. Stage algebras and live states

Replace each A_v by its reduced quotient, preserving the characters. The
trace pairing radical is the nilradical: after scalar extension each
local factor contributes its nonzero dimension times the product of its
character values. If a variable has no character, return empty. Form
the reduced bag tensor algebras and the separator embeddings. A constraint
mask in a reduced algebra is the identity of the ideal ker M_q for the
constraint q=0; the mask is found by solving for an identity on a vector
basis of that ideal. It takes only 0 and 1 as character values.

A stage uses either the bag boundary or the exported separator boundary.
Choose binary groupings of local products. We may use explicit typed
unary stages for projections (a bag label is forgotten down to a separator)
and pullbacks (a separator label is read at its compatible bag labels).
These have the following semantics: projection takes a disjoint union over
compatible child labels, keeping the vector unchanged; pullback simply
uses the child set at the restricted label. A binary stage at a fixed
bag label pairs the children independently. Local constraints act once,
and counting choices introduced at a bag is precisely the disjoint
projection there. By running intersection variables shared by the two
sides of a separator or a bag product boundary have their labels fixed.
Each configuration corresponds to one run of this expanded occurrence tree.

By ordinary existence messages in both directions, find every live
boundary label (ones that have an inside run and an outside completion).
For example compute integer counts by trace pushforward at unions,
pullback at label refinements, product at independent joins and applying
local masks; the mask of nonzero counts is the complement of the identity
of the corresponding zero ideal. Combining inside and outside supports
gives live masks. One can also list all local labels and perform the two
finite-state Boolean passes explicitly. At every step below all states and
edges refer to realizable interior/exterior choices. Algebraically this
trim is represented by coordinate idempotents; extend matrices by zeros
on dead coordinates. Thus a state with all-zero evaluation is not confused
with a dead state.

For a unital embedding iota:E -> F of reduced finite rational algebras,
write T:F -> E for the trace adjoint:
Tr_E(z T(u)) = Tr_F(iota(z)u).
Over C this is the sum over all extending labels, without normalization.
Its inputs may be vectors or matrices of elements. We compute it by the
nondegenerate trace pairing. Distinct label copies are actual choices only
at the projection, never a new choice at a pullback.

## 3. Submodules for the two spans

Fix a live label x at a stage t. Let U_t(x) be the complex span of all
inside evaluation vectors X under x. For each outside completion there is
a linear map C from the stage coordinate space to the root observation
space: substitute an arbitrary vector for the inside input, with all
other choices fixed. This is linear since the missing subtree is used only
once. Let V_t(x) be the span of the individual rows of all these maps.
Use a complex bilinear row-column pairing (no complex conjugation).
Our first goal is to calculate U and V simultaneously over each stage
algebra E, without ever listing the inside values or outside maps.

For an E-submodule N of E^d, its complexification decomposes as the direct
product of its character fibres, one subspace of C^d per label. This follows
from the coordinate idempotents of E tensor C. Submodules can be represented
by their rational vector-space bases in E^d. Products with all basis elements
of E implement module generation when needed. The key operation is:
\[
  (T(N))(x)=\sum_{y:\, y\circ\iota=x}N(y).
\]
Indeed after scalar extension inputs in different character coordinates of N
are independent, so the image of their sum is the sum of their subspaces.
This is not the span of the trace of one chosen section. In particular it
does not cancel conjugates. Extension of scalars, computed by taking the
F-span of the coordinate pullback, gives at y exactly N(y restricted to E).
Masks kill unwanted coordinates before applying these operations.

Compute the U modules bottom-up:
- a local feasible constant generates its one vector at the label;
- a linear operation takes the linear image;
- at a bilinear operation f at a common label, take the span of f(U_left,U_right);
- use T at a projection, and extension of scalars at a pullback.

These operations are exact. At one label bilinearity lets us replace actual
sets of child vectors by their spans, and a local bag label makes all
Cartesian combinations legal. Parent spans after projection really are
sums over compatible inside states. In implementation use all pairs of
basis vectors and reduce their span; since the maps are E-linear or
E-bilinear, images defined this way are modules (or take the module
generated by them). The calculations involve polynomially many vectors of
polynomial ambient dimension; the bit bound is addressed below.

Compute the V row modules top-down. At the root all coordinate rows are
available. For a linear map pull back the parent rows. For a bilinear map
f, every parent row g and sibling vector Y gives the child row
X -> g f(X,Y), or X -> g f(Y,X). Take the span of these using the already
computed sibling U. The exterior of the parent and the sibling are
independent conditional on the bag label, giving exactly the required
span. Reverse the state operations: pull back the parent V across a
projection, and apply T across a pullback. Indeed a fixed separator
label's outside choices include every compatible live bag refinement,
whereas a fixed finer label's outside map only sees the restriction.
These operations are justified by the same module-image identity. Thus
we have obtained the correct rational submodules, provided the elimination
has polynomial bit size.

## 4. A polynomial bit bound via separating marks

Naively bounding the increase in RREF numerator and denominator length one
stage at a time would not suffice. Instead we prove, uniformly at every
stage, the existence of a small rational spanning table for its canonical
modules.

Give each input variable v independent formal rational-coordinate
parameters z_{v,i}; set w_v=sum_i z_{v,i} e_i in the reduced A_v. At the
distinct labels of v, the evaluations w_v(chi) are an invertible linear
change of variables over the algebraic closure, because the reduced
character matrix is nonsingular. In those character coordinates the weights
are independent indeterminates for distinct values of v. Assign each
variable's mark to its highest bag, as a separate scalar weight of the
configuration (it is not part of the observation). Put it inside the
bag product subtree, before its final separator projection. On any stage
use the product of the marks on its inside or outside, respectively.
For a fixed stage label, different inside runs differ on a variable
not fixed by that label, whose highest bag is inside. For a proper bag
product block the state fixes all the bag variables, so this assertion
still holds. The same applies to outside choices. Thus, within either
of these two conditional collections, the marking monomials of distinct
assignments are distinct. Any marks on fixed label variables only supply
common factors, and each variable has at most one mark in a product.

Consider, for integer-specialized parameters, the marked matrices
\[
 H_t=\sum_{\text{inside }X} w(X)\, X X^{\mathsf T},
 \qquad
 G_{t,i}=\sum_{\text{outside }C} w(C)\, C^{\mathsf T} e_i e_i^{\mathsf T} C
 \quad(1\le i\le d_{\rm root}).
\]
The sums are over runs and outside choices, not distinct vectors and maps.
The separate root coordinates in G are essential: a nonzero complex vector
can have zero raw sum of squared coordinates. No claim of positive
semidefiniteness is made here. The H columns lie in U; the G columns,
identified as rows by transpose, lie in V.

All these matrices have polynomial-size rational coordinates in the stage
algebra when the parameters are polynomial-bit integers. One can see their
membership in the algebra from doubled inside and outside recursions:
linear maps take H to LHL^T, bilinear combinations apply f in both copies
to H_left tensor H_right, and union operators apply T. Insert each mark
once, not twice. For G, start with the selected coordinate square at the
root and descend by contracting the parent double form with the sibling H
and both copies of the rule; reverse projection/pullback as in Section 3.
For example fixing a sibling Y transforms a parent form G to
f_Y^T G f_Y; summing this with marks contracts it with H of that sibling.
Multiplying by weights at the owner variables and keeping live masks gives
the indicated conditional sums. These formulas also follow from the
Galois-equivariance of the full defining sums.

For the size estimate, clear denominators of every multiplication matrix
of supplied local factor and map coefficients, weights, and basis vectors
in its own algebra. An integral multiplication matrix ensures integral
character values; its largest eigenvalue modulus is bounded by the
largest row sum. Use the product of those denominators as a common scale.
Every coordinate of H or G is a sum over at most exponentially many
configurations, whose logarithmic count is polynomial in L. Every term
has at most a constant number of copies of each occurrence (two
observation copies and one marking copy). Thus at a uniform scale of
polynomial logarithmic size, its character values are algebraic integers
of polynomial logarithmic magnitude, including all conjugates. The same
estimates allow the coordinate dimensions d to be part of the input:
each contraction accounts for at most a polynomial factor per occurrence.
To convert into rational table coordinates, fix an integrally scaled
basis of the stage algebra, using the multiplication matrices to clear
denominators. The traces of the scaled element times each such basis
element are rational algebraic integers, hence ordinary integers; all have
polynomial logarithmic magnitude. Solve using the fixed nonsingular trace
Gram matrix of that basis. Its minors give a polynomial bound on rational
coordinates, independent of the total depth or a common splitting field.
This is a bit certificate for the mathematical H/G values, not a
requirement to calculate them in the algorithm.

Here is why a polynomial-size list of bounded integer specializations of
these matrices spans the modules. At a fixed label, if the accumulated H
column span is properly smaller than U, choose p orthogonal to the former
but not the latter (using the bilinear pairing). Then p^T H p, as a
polynomial in the formal parameters, is nonzero: some coefficient is
(p^T X)^2 != 0 in the character indeterminates, and the monomials are
distinct. Its total degree is at most the variable count n. A fresh
independent uniform choice of every scalar coordinate in {1,...,B} with
B sufficiently larger than n gives failure probability <=n/B by
Schwartz--Zippel. On nonfailure at least one new column is outside the
current span. The same reasoning for V uses a C with Cp!=0, then the
appropriate i for that C; accumulate all G_{t,i} columns for a given
specialization. Fixed-with-the-past choices of p are allowed in this
conditional estimate. If a span is already full it cannot lose rank.
After d trials, a union bound over the two span families, all stage labels
and all trials shows positive probability that every span is full, with
B=1+4ndM, where M is the total number of possible stage labels (take
B>=2). This argument supplies an **existence bound over small integers**;
no random choice needs to be found or used by the algorithm.

For each stage, take those d specialized columns and all their products
by stage algebra basis elements. They span the desired rational module:
after complexification they span each character fibre, and multiplication
by the full algebra separates the coordinates. The resulting rational
generating family has polynomial size and bit length by the preceding
paragraphs. Therefore its unique rational reduced row-echelon basis (as
a subspace of the fixed rational coordinate model) has polynomial bit
length by determinant bounds. This is the same RREF basis that the
deterministic recursions in Section 3 compute, by uniqueness of RREF.
At each step these recursions apply maps and Gaussian elimination to
polynomially many currently bounded rational vectors; temporary matrices
in that one step have a polynomial bit bound as well. This proves the
uniform deterministic polynomial bit cost of both module passes.

## 5. The exact observable quotient and its effective coordinates

Now list just the labels of each reduced stage algebra, not the global
configurations. This is deterministic polynomial time in the explicit
table size: take the first small integer t such that the basis combination
sum_j t^j e_j has squarefree characteristic polynomial. There are at most
(b-1)binom(b,2) bad t in a b-dimensional reduced algebra, since each
difference of character values of that combination is a nonzero polynomial
of degree at most b-1. Use its power basis, rational factorization and
complex root isolation to label the embedded fields of the characters
and evaluate the separator embeddings exactly. Work with exact algebraic
numbers throughout; an isolating disk only identifies the chosen
embedding, never substitutes for a zero or equality test.

For a fixed stage and label, evaluate the canonical bases of U and V from
Section 3. Select from the evaluated V rows a maximal list Gamma whose
restrictions to U are linearly independent, in the order induced by the
rational basis. Write h_t(x) for its length, and take h=max_{t,x} h_t(x).
For a part-evaluation X store only the signature Gamma X. A formal lift
of a signature z is any u in U with Gamma u=z. It can be chosen by a
precomputed linear solver on U in the embedded boundary field: choose
independent evaluated U columns, solve on a maximal square minor of
the matrix Gamma times those columns, and set unused variables to zero.
The actual X might lie in a much larger field. It is not computed, and
formal lifts need not be actual values.

Two actual values at the label agree in signature exactly when every
outside context gives the same root vector. Indeed each outside row
belongs to V and all rows of V have restrictions in the selected row
span on U. Conversely equivalence means annihilation by all these rows.
Moreover, one can choose h_t(x) **actual** outside coordinate rows as a
basis of these restrictions (only for the following proof). On reachable
values each such row has at most r distinct scalar outputs, since it is
one coordinate of a full observation in a fixed legal completion. Their
joint tuple identifies the same classes. The number of signatures at a
label is therefore at most r^{h_t(x)}, despite possible exponential size
of the raw part-evaluation support. We do not need to find the actual
rows for this bound.

Synthetic lifts compose correctly. At a common-label bilinear operation,
let X,Y be actual children and u,v their chosen lifts. Then
u-X lies in the first child's U and annihilates its entire V. Fix any
actual parent outside row and any actual sibling Y'. Composing these
with the operation gives an actual first-child outside row, so the
parent row vanishes on f(u-X,Y'). This holds for every actual Y' and
therefore for every vector in the second child's U, including v.
Similarly it vanishes on f(X,v-Y). Thus the parent observations cannot
distinguish f(u,v) from f(X,Y). Both lie in the parent U, so their
signatures agree. The linear, projection and pullback cases follow from
their first-order row inclusions in Section 3. A child's live state and
valid completion are never inferred from a synthetic value. State
compatibility is checked independently.

Combine legal labels and child signature classes bottom-up, applying a
local operation to the selected formal lifts, and group by its resulting
signature. For each group store the disjoint alternatives of its legal
child tuples; each alternative is a product of disjoint occurrence-run
sets. Projection retains the chosen child label, so distinct bag
assignments are never collapsed as duplicate runs, even if their values
agree. Pullback does not create an additional choice. By the preceding
congruence each group represents exactly its corresponding internal run
set. At the root all coordinate rows are present: one can use the full
observation (identity) as the stored signature there. Counts are obtained
by disjoint sums and products and have logarithmic size bounded by the
logarithm of the number of possible complete configurations. Any rank in
a fibre selects a union branch by the exact counts, and at a product
splits the rank by quotient/remainder. This supplies singletons,
two different witnesses when the count exceeds one, and polynomial-delay
enumeration (after compilation), with a polynomial number of arithmetic
operations per requested run. The ranks refer to that fixed compilation
order.

## 6. No hidden field or bit-size blowup in signature arithmetic

The canonical rational module bases from Section 4 have polynomial bit
length. Evaluating at a stage label of degree at most A preserves that
bound in an explicit power basis by polynomial-time rational linear
algebra. The rank tests defining Gamma involve only whether minors
vanish, and the order in which candidates are considered does not depend
on the complex embedding. Hence the chosen Gamma at a Galois-conjugate
label is the conjugate Gamma (the length is unchanged). The true reachable
signatures, what the compiler stores, are equivariant under the absolute
Galois group: all defining constraints, evaluated maps and basis rows
are rational algebraic data before choosing the label. Every reachable
signature has at most A r^h distinct conjugate tuples, since its conjugates
lie among the reachable signatures of the at most A labels of the stage.
In characteristic zero the degree of the field generated by a full tuple
equals the number of its conjugate tuples. This bounds the degree of the
whole signature, not just each coordinate, and does not bound the
degree of its (unstored) raw X.

There is a uniform polynomial bound on the logarithmic height of the
signature at an integral scale. Every actual X is the result of at most
one copy of each explicitly occurring local tensor and table, so its
coordinate expansion has at most d^{O(L)} terms, and products contain
at most O(L) coefficient factors. Clear denominators of the local
multiplication matrices exactly as in Section 4; do the same for the
finitely many rational module basis rows in stage tables now known
to have polynomial bits. One positive scale of polynomial log size
makes all Gamma X coordinates algebraic integers with polynomial
log magnitude for every conjugate. Since Gamma only selects available
rows, taking minors to *test* its independence changes no coordinates.
Formal solves for the lifts, on the other hand, are done in the small
boundary field and only their local outputs are used to compute a
signature; there is no iterative height estimate for retained lifts.

For completeness, standard exact computations realize this uniform
representation bound. Given two embedded fields with primitive elements
xi_1,xi_2, form their tensor algebra; its dimension is the product of their
degrees. Find a separating xi_1+t xi_2 by the integer small-t test on
pairs of embeddings, use rational polynomial factorization, and select
the factor and embedding with the prescribed roots using deterministic
complex root isolation and refinement. This gives the actual compositum
as a quotient of that small tensor algebra. A stage uses only a bounded
number of such fields: its children’s signature fields and its local
boundary field, whose degrees are at most A r^h and A, respectively.
All temporary field coordinates, including formal lifts obtained by
linear solves, cost polynomial bits in those inputs and degrees.

After computing an output tuple, recompress to the field of that tuple,
not the larger work field: scale the tuple to algebraic integers and
select a separating integer combination of its entries using the
same finite-bad-values argument in the work field. The maximal degree
of such a combination, found by power-basis rank tests on a polynomial
list of small integers, equals the degree of the field generated by
the tuple. Express each entry in that power basis by exact linear
algebra, and isolate the chosen embedding of the new primitive element.
The minimal polynomial of the new generator has bounded coefficients
by its bounded conjugate count and log magnitude. For the basis
coefficients of the scaled entries, the trace Gram matrix for its powers
and all trace right sides are integral and have polynomial bit size
under the same conjugate bounds; their minors bound the coordinate
bit length independently of previous work fields. The factorization,
isolation and refinement used here are standard polynomial-bit
algorithms on dense rational univariate polynomials. An equality test
handles just two current tuples, by the same work-field procedure;
pairwise merging is already sufficient. Equalities and embedding tests
requiring refinement have polynomial precision bounds by ordinary
root separation.

There are polynomially many stages, at most A labels per stage,
and at most r^h classes per live label. A binary stage uses at most
r^{2h} pairs per applicable label; unions and refinements have at
most polynomially many incidences between explicit labels. All bit
costs of one operation are polynomial in L,A,d,max(1,r^h), including
exact coordinates of output labels and their counts. The algorithm
does not need r in advance: it just deduplicates the computed
signatures. Neither it nor the proof assumes all intermediate
values lie in the same small field.

## 7. A singular example with exponentially large raw intermediate fields

Take independent variables with choices x_j=+sqrt(p_j),-sqrt(p_j) for
distinct rational primes. Each has a two-dimensional rational algebra.
Form the ordered product of I+x_j E_12 and then multiply on the right by
E_11. Before the last factor the value is I+(sum_j x_j)E_12. Its 2^n
possible scalar entries are distinct and each has joint degree 2^n:
the square classes of the distinct primes are independent, giving
all sign automorphisms, and their individual square roots are linearly
independent. In every legal outside completion the last factor kills
the E_12 component, so the sole final observation is E_11 with exactly
2^n runs. The quotient keeps one class there and never constructs a
degree-2^n raw product. Replacing one variable by a choice of square
root of -1 gives a nonreal version. This isn't a general runtime lower
bound or a reason to choose this small example algorithmically over its
direct simplification. It shows why storage of actual representative
products, common-field input, or invertible cancellation cannot simply
be assumed in the general theorem.

Ordinary unweighted transpose Gram has a genuine complex limitation:
for the inside vectors 1 and i it is 1+i^2=0 though the span is nonzero.
Similarly a context may produce both 1 and i at once, with zero sum of
squared coordinates. The marked, coordinate-separated argument proves
the bit bound without imposing a real or normal field, and the actual
deterministic algorithm uses module spans, not that invalid transpose
rank test.
