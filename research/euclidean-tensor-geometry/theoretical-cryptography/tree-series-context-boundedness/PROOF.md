# Local boundedness of tree series and an actual one-hole witness

## 1. Statements

Let Σ be a finite ranked alphabet. A finite-dimensional rational
multilinear tree representation consists of a vector space V over Q,
a k-linear operation F_σ:V^k→V for each symbol σ of positive rank k,
a designated vector for each nullary symbol, and a linear readout
u:V→Q. All the data can be given by explicit rational tables. A tree t
has its usual bottom-up vector x(t) and scalar value f(t)=u x(t).
A **true context** is a finite tree with exactly one occurrence of a
hole instead of a subtree. Its endomorphism A_C is obtained by
putting a vector in the hole, with all other subtrees actual trees.
The hole alone acts as the identity. Contexts compose by insertion.
No synthetic state supplied as a side tree is an actual context.

On the rational reachable space, quotient by the subspace
annihilated by all u A_C, so that actual tree vectors span V and
the actual context readouts span its dual. We refer to this as the
minimal representation. The zero function is allowed and is trivial
after this quotient.

**Local theorem.** In the minimal representation the following
are equivalent for any prime p:

1. The numbers f(t), over all actual trees, are p-adically bounded.
2. The actual tree vectors x(t) are p-adically bounded.
3. The operators A_C of all true contexts are p-adically bounded.
4. Every true context has trace in Z_p.

Here bounded means a single finite bound, not necessarily 1.
Equivalently there is no true context with a p-adic eigenvalue of
absolute value greater than 1. If boundedness fails, there are fixed
true contexts P,C and an actual tree t, with C not the identity
context, such that the scalar repetition

    a_n = f(P[C^n[t]])

has a minimal monic recurrence π of degree k≤dim V with maximal
p-adic root norm ρ>1. In all windows, at every n≥0,

    max_(0≤i<k) |a_(n+i)|_p ≥ ρ^(n−k+1) / ||H^−1||_p,          (1)

where H=(a_(i+j))_(0≤i,j<k) is the invertible initial Hankel block
and the matrix norm on the right is maximum entry norm. Thus a
single actual one-hole spine with fixed side trees suffices after
choosing a fixed outer context and inner tree. It is not required for
the same phase i to maximize every window, or for the pumping
spine to be built from a preassigned finite list of contexts.

**Effective arithmetic corollary.** Given explicit binary rational
tables there is a terminating deterministic algorithm, with no
integer factorization, to compute an integer B whose prime support
is exactly the primes at which the tree series is unbounded, the
least positive integer D with D f(t)∈Z[1/B] for every actual t,
and a finite list of actual plugged-context recurrence certificates
covering the bad prime support as in (1). It can also compute a
minimal representation of D f over Z[1/B]. No polynomial bit
complexity is asserted here. Indeed D itself in binary can already
have superpolynomial bit length. This differs from the finite-word
case, where linear transfer closures have a polynomial-bit bound.

## 2. True context reachability and the trace algebra

The minimal reduction is well-defined and effective. The set of
finite rational linear combinations of actual tree vectors is the
smallest subspace closed under all F_σ and containing the nullary
vectors. One may choose a true-tree basis by saturation: test
operations on tuples of the currently selected actual basis vectors
and add a genuinely new tree vector whenever rank increases. When
nothing can be added, multilinearity supplies closure. This uses
only exact rational computations; a chosen tree may be large.

Choose a finite family of true elementary contexts by using for
all side subtrees the previously chosen true-tree basis, and using
every possible slot for the hole. An arbitrary elementary context
operator is a rational linear combination of these matrices, by
expanding all side subtree vectors. Closing the row span of u under
composition on the right by these elementary context matrices thus
gives the span of all actual context readouts, with actual context
representatives. If a vector lies in their common kernel, replacing
one argument of a local operation by that vector gives a vector in
the same kernel: all other arguments are linear combinations of
actual subtree vectors, and each outer context followed by an
elementary true context is still a true context. Thus the kernel is
an ideal in every argument of every multilinear operation. All
operations descend to the quotient, and computations on true
trees and contexts are unchanged. A set of actual tree vectors and
actual outer readouts gives two bases after projection.

Work in the nonzero minimal V and let A⊂End_Q(V) be the unital
algebra spanned by all true context matrices. It is an algebra
since composition is true. Let J be its Jacobson radical.
As usual, the trace form (X,Y)↦tr_V(XY) is nondegenerate on A/J.
For the relevant proof, extend scalars to an algebraic closure
and consider a composition flag of the faithful defining
module. The kernel of the action on its simple quotients consists
of operators which lower the flag; it is a nilpotent ideal. It
therefore equals the radical, which annihilates every simple
module. Every simple matrix block of the quotient then occurs in
the defining semisimplification with a positive multiplicity,
and the trace form is the sum of these positive-integer
multiples of the usual matrix trace forms. In characteristic zero
each is nondegenerate. This trace-kernel description descends to Q.
In particular J is nilpotent and the flag

    V_i=J^i V  (i≥0)

ends at zero. Every V_i is stable under every true context. By
expanding other arguments in actual tree vectors, stability implies
that each V_i is an ideal in every argument of every F_σ. This also
holds after scalar extension. Consequently the tree operations can
be evaluated directly in V/V_i.

## 3. The bounded-section lemma

We prove the key implication in a form that treats all noninverted
primes at once. Let R be either Z[1/b], b a positive integer, with
fraction field Q, or Z_p with its fraction field Q_p, in which case
use the same representation and flag after scalar extension.
Call a set in a finite-dimensional fraction-field space **capped**
if it lies in a finitely generated R-submodule. In rational fixed
coordinates this means common denominators outside b; over Q_p
it means a uniform p-adic bound.

**Lemma.** If every true context trace is in R, then the set
of actual tree vectors is capped over R.

Indeed, choose actual contexts B_1,…,B_h whose classes are a basis
of A/J over Q. For every true C, the pairings tr(A_C B_j) are in R,
because these products are again true contexts. The coordinates of
its class are obtained from a fixed rational inverse Gram matrix.
On each W_i=V_i/V_(i+1), the action factors through A/J, since
J V_i⊂V_(i+1). For each i the R-module

    K_i = span_R { the restriction of A_C to W_i : C true }

is contained in a fixed finitely generated module by the Gram bound.
It is itself finitely generated, since R is Noetherian, and is an
algebra under composition because true contexts compose. This
bounds **products** of arbitrary R-combinations, not just the
individual matrices in an ambient bounded set.

We induct on the cappedness of actual vectors in V/V_i, beginning
with the zero quotient. Suppose it holds in V/V_i, and let L_i be
the R-span of these actual projected vectors. By the hypothesis
L_i is finitely generated; over these principal rings it is free.
It spans the quotient over the fraction field. Choose an R-basis of
L_i, lift each basis vector to the very same finite R-linear
combination of actual tree vectors in V/V_(i+1), and extend
linearly. This gives a section S of the projection, with

    S(L_i) contained in the R-span of actual lifted trees.

This last property is essential. An arbitrary rational splitting
would allow coefficients with repeated nonunit denominators along
a path and need not yield a uniform bound.

In V/V_(i+1), for each actual subtree t write its value as
S(q_t)+z_t, where q_t is its value in V/V_i and z_t∈W_i. At a node
t=σ(t_1,…,t_k), multilinear telescoping, replacing one child at a
time by its section value, gives

    z_t = E_t + Σ_(j=1)^k L_(t,j) z_(t_j),

where E_t = F_σ(S(q_(t_1)),…,S(q_(t_k)))−S(q_t). This is in W_i
because F_σ respects the lower quotient. For all nodes all E_t
lie in a fixed finitely generated R-submodule E of W_i: the section
module S(L_i) is finitely generated, and multilinear evaluation
on tuples of any of its finite generators suffices to span all
the expressions before subtraction. Intersect the resulting finite
module with W_i, if necessary. At a leaf, include its finitely
many possible z_t in E, with no child terms.

In the j-th telescoping term the operator L_(t,j) on W_i has one
argument left open and the other side arguments chosen either as
actual subtree values or as section values. The section values
are R-linear combinations of actual subtree values, so by
multilinearity this operator is an R-linear combination of
restrictions of true elementary contexts. Hence every L_(t,j)
belongs to K_i. All products of these operators along a descent
are still in K_i. Expanding the recurrence to the leaves shows
that every z_t belongs to the R-module K_i E generated by the
products of elements of K_i and E. This module is finitely
generated, by taking products of their finite generator lists.
The number of terms in the unfolding has no effect on module
containment. In the p-adic formulation this is exactly where the
ultrametric bound avoids a factor for the number of leaves.
The induction proves the lemma through the whole flag.

The reverse implication also holds. If actual tree vectors are
capped, their R-span L is finitely generated free of full rank.
Every true context maps a true tree to a true tree, and hence
preserves L. In an R-basis it has trace in R. Moreover its matrix
entries over that basis are in R. Thus the trace condition is
an exact boundedness criterion, not just a sufficient test.

## 4. Physical outer and inner contexts, and every window

In the minimal representation over Q_p, choose actual tree vectors
v_j=x(t_j) spanning V, and rows u A_(P_i) spanning its dual with
P_i actual contexts. Then the entire matrix of a true context in
these two systems is observed by the genuine numbers
f(P_i[C[t_j]]). Bounded observable values imply bounded actual
tree vectors by the dual rows. Bounded tree vectors imply bounded
context matrices by applying them to the basis v_j. If context
matrices are bounded, then all powers of each fixed one are
bounded (C^n remains a true context); an eigenvector in a
splitting extension shows every eigenvalue has norm at most 1.
That implies integral trace. The converse follows from the lemma,
proving the equivalences in Section 1.

In particular if boundedness fails, the lemma yields a true
context C with trace not integral at p. It has an eigenvalue of
norm bigger than 1. Fix this very C. For each of the above outer
and inner basis pairs, let π_(i,j) be the minimal monic recurrence
of u A_(P_i) A_C^n v_j. Their monic lcm is the minimal polynomial
of A_C: one direction follows from matrix annihilation, the
other from applying a common recurrence at n=0 to all spanning
pairs. Thus some π_(i,j) has p-adic root norm ρ>1. This gives
fixed true P_i and t_j, not a rational linear combination of
contexts or trees. The monic recurrence has a coefficient not
integral at p precisely when one of its roots has norm greater
than 1, by the highest-term ultrametric argument and the
elementary symmetric polynomials. This support is intrinsic to
the corresponding scalar periodic sequence.

For completeness, the window argument is elementary. For the
selected recurrence of minimal degree k, let U be the companion
acting on a consecutive-state column, v_0=(a_0,…,a_(k−1)).
The columns U^j v_0, 0≤j<k, are linearly independent: otherwise a
linear combination of shifts of smaller degree would vanish on
the first k entries and satisfy the same recurrence, hence vanish
identically. Their matrix H is the indicated Hankel block.
Choose a left eigenvector ℓ of U over a p-adic splitting extension
at a maximal eigenvalue λ, and normalize its maximum-entry norm
to 1. Then ℓH=(ℓv_0)(1,λ,…,λ^(k−1)) and
1≤||ℓH||_p ||H^−1||_p. The norm of ℓH is
|ℓv_0|_p ρ^(k−1). Pairing with U^n v_0 gives (1) for every n.
This applies even when infinitely many individual terms vanish.
It uses the same linear-recurrence bound as in the previous
word-series arithmetic result, not a new pumping calculation.

## 5. Effective arithmetic with no factoring

After the effective minimal reduction, fix b≥1 and let
R=Z[1/b]. Repeated gcd removal tests membership of a rational
number in R and extracts the part of its denominator supported
on primes not dividing b; it does not factor b or any denominator.

There are two terminating alternatives, implemented by interleaving
finite steps of the following searches. On the negative side,
enumerate actual contexts and test their traces on the minimal
representation for membership in R. On the positive side,
enumerate full rational basis matrices H for a candidate lattice
L=H R^d. Test inclusion of all nullary vectors and whether every
F_σ applied to all tuples of basis elements lies in L. These are
finite tests by multilinearity and exact rational arithmetic. If one L passes, all actual tree vectors lie in L and their
true contexts preserve the true reachable submodule. Conversely
if all actual context traces are in R, the lemma and the reverse
implication give a finitely generated full-rank stable R-span of
the actual tree values, so a rational basis for one such lattice
will be enumerated. If not, a true offending context will be
enumerated. If the function is zero or the term model has no
nullaries, handle separately by returning the trivial outputs.

Start at b=1. Whenever the negative search supplies a context,
form the scalar recurrence candidates in Section 4 using the
known actual basis trees and contexts. The recurrence over Q
is found from the first 2d terms by solving the shift equations
at the first d positions; Cayley–Hamilton then forces a residual
vanishing there to be identically zero. Its denominator
coefficients describe the exact bad prime support of that
sequence. The lcm argument ensures at least one newly offending
prime is covered. Retain only needed certificates and adjoin to
b the not-yet-supported parts of their recurrence denominators,
using gcd removal. Each discovered prime is actually bad, by
(1), and all bad primes already divide a denominator of one of
the original finitely many scalar, nullary or operation entries:
evaluation outside those primes uses only locally integral sums
and products. Thus the process has finitely many negative rounds
and eventually a positive alternative. Its final b is B, with
exact bad support and no primes extracted from any composite
marker. With a positive lattice basis in hand, the certificate
already supplies a minimal representation over R after multiplying
the readout by some common denominator outside B.

To obtain the **least** such denominator, work in coordinates
of a passing lattice. All actual tree values now lie in R^d.
Take finitely many independent actual tree vectors spanning over
Q, together with the finitely many nullary values, and normalize
each by an R-unit (its B-supported common denominator) to become
integral. Starting with their integer span, close step by step
under all F_σ on basis tuples, each time normalizing every new
candidate by an R-unit to make it integral, and retaining all
old vectors. These integer lattices lie in Z^d and start full
rank, so the integer index strictly decreases at any strict step.
One can use integer HNF. At the stable step their R-span is
exactly the stable R-span of actual tree values: one inclusion
uses that it never left that span, and the other that it contains
all nullary vectors and is stable under the multilinear maps.
For this R-basis apply u, and take the lcm of the parts of
its reduced denominators outside B. This gives precisely the
least D, since the basis spans and the same module is generated
by actual trees. It also supplies the promised minimal
representation of D f over R. There is no time bound implied by
this finite search or by the binary encoding of its outputs.

## 6. Scope, examples and an output-length separation

The unary word case allows degree-bounded linear closures and
polynomial bit complexity. Here the exact output D may already
prevent that complexity. Let d≥1 and take states e_0,…,e_d,
one constant x=(1/2)e_0, one binary operation with
F(e_i,e_i)=e_(i+1) for i<d and all other basis pairs zero, and
read out e_d. A direct induction shows exactly one tree has
nonzero value: the full perfect binary tree of height d,
with value 2^(-2^d). Hence all primes are good but D=2^(2^d)
requires 2^d+1 bits. The explicit table size is polynomial
in d. One can also see the trace condition directly: every
nonempty true context is strictly grade-raising on basis
elements, so it is nilpotent. This is an output-length
argument, not a hardness result about decision-only variants
or succinct encodings of D.

As a caution, checking just elementary contexts whose side
children are nullary is inadequate. Take x=e_0, a unary U
with Ue_0=e_1, Ue_1=0, and a binary map with only
F(e_1,e_1)=e_1/p nonzero on basis pairs. The nullary-side
binary contexts are zero and U is nilpotent. The true
context F(U(x),hole) acts by 1/p on e_1 and gives
exponential growth when started on the true inner tree
U(x) and read out on e_1. This illustrates why the full
context monoid is part of the trace criterion.

Hankel reduction, standard context composition, recognition
over PIDs where defined, and nonzero-support tree pumping
are classical. This result concerns p-adic unboundedness
of the **full** rational value and actual periodic windows,
not merely nonvanishing or ambiguity of accepting runs.
The contribution is the radical/section boundedness
equivalence for an infinitely generated true context
monoid, and the resulting exact arithmetic decisibility.
It makes no claim about arbitrary nonlinear recursions,
algorithmic polynomial time, or concrete cryptographic
implementations.
