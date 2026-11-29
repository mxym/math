# Closing one hidden scalar of a finitely marked context-free matrix image

Let \(K\) be an explicitly presented number field, with affine algebraic
geometry taken over its algebraic closure \(k\). Fix a finite context-free
grammar whose admitted words have the form
\[
             w_0\#_1w_1\cdots \#_h w_h,                       \tag{1}
\]
with the specified markers exactly once, in order. This form can be
enforced by intersection with a finite automaton. Each phase \(i\)
has a matrix morphism \(\mu_i\) into \(M_{d_i}(K)\). Write
\(X_i=\mu_i(w_i)\). Some phases are visible; their letters have
invertible matrices. The other phases are hidden and their matrices
are arbitrary. Let \(Z=(X_i:i\text{ visible})\) and let \(f(X_0,\ldots,X_h)\)
be one specified polynomial with coefficients in \(K\).

**Theorem 1.** One can compute the ordinary affine Zariski closure of
the actual pairs
\[
                    (Z,f(X_0,\ldots,X_h)).                    \tag{2}
\]
One can also compute its cofinal analogue, obtained by intersecting
all closures for words of length at least \(b\), \(b=0,1,\ldots\), as
well as the linear Zariski hulls of both. A subsequent supplied
polynomial map or open algebraic condition on (2) is also effective
for these closure problems. Neither joint closure of several
arbitrary hidden scalars nor selection by a closed condition is
asserted.

**Theorem 2.** For an arbitrary context-free language and a square
matrix morphism over \(K\), the entire ordinary affine Zariski
closure, and all the cofinal and linear variants of Theorem 1, are
computable if each singular letter has rank at most one. In particular,
all rational \(2\times2\) letter matrices are allowed, with no bound
on the number of singular letters in the word. The result concerns
raw values, not values closed under extra scalar multiplication.

The principal mechanism is to isolate the base points at which a
genuine local substitution already gives an infinite observation
fibre. One scalar then fills a whole algebraic line. Elsewhere a
finite menu of actual hidden representatives suffices; we never
try to recognize the complement of the exceptional set as a
language. The procedures assert computability, not a bit-time bound.

## 1. Grammar phases and two effective subroutines

Color ordinary terminals by phase and intersect with the deterministic
automaton of (1). This operation preserves the lengths of the marked
words; it just distinguishes copies of the same terminal used in
different phases. Use binary productions, single-letter and empty
productions, and unit productions if convenient. A nonterminal
\([A,i,j]\) represents a fragment that starts in phase \(i\) and ends
in phase \(j\). If \(i=j\), it is **pure** and its yield contains no
marker; if \(i<j\), it is **active** and contains precisely the
intervening markers. Discard unproductive types. The bounded number
of active leaves, counted by the markers, implies at most \(h-1\)
binary nodes with two active children. All other nonleaf active
nodes have one active child and, when binary, one pure sibling.
An active-path segment between branching nodes and marker leaves has
a fixed pair of boundary phases \((i,j)\). We will call a pure child
attached directly to an active node a pure slot. The yield of each
phase is the concatenation, in order, of the yields of the pure
slots of that phase. Thus pure slots are disjoint maximal pure
subtrees, not every pure descendant. If \(h=0\), the start is pure.

We use two exact, effective subroutines. We state their needed forms
and the reason each applies.

* **Visible pure closures.** An arbitrary CFG with invertible letter
  matrices over an explicit number field has computable ordinary
  Zariski closure. For rational letters this was already publicly
  announced in Worrell's Aachen 2025 talk (attributing the result
  to Ait El Manssour, Naraghi, Shirmohammadi and Worrell). The
  independently documented number-field proof in the companion
  supplies an effective implementation: for each context-free
  nonterminal, use the paired one-hole monoid, add inverses by
  closed group generation, and enumerate genuine word-context
  witnesses outside the candidate subgroup whenever some defining
  equation fails. Finite tensor spans decide such universal
  polynomial identities; the algebraic-group ascending-chain
  theorem over a fixed number field terminates the augmentation.
  The deepest-occurrence decomposition then eliminates one
  nonterminal at a time. Every pure visible language here has
  precisely these assumptions. The same input produces equations
  for the affine closure, including any singular boundary points.
* **Finite-observer menu.** For any pure grammar, even with singular
  matrices, use the finite-observer theorem of the periodic-context
  companion. Given an arbitrary multiplicative finite-dimensional
  rational or \(K\)-linear lift of the matrix state, the linear
  observations with finite value sets on genuine pure derivations
  form an effective vector space. A basis of these observations
  has an effective finite joint value set, with one genuine word
  for each value.

Here is the defect formulation of the second subroutine for clarity.
For each useful type \(a\) of this pure grammar, take its reachable
span \(V_a\), an actual exterior map \(E:V_a\to V_D\) to the
pure start type \(D\), an actual same-type context map \(H:V_a\to
V_a\), and a genuine term \(v\in V_a\). Over \(\mathbb Q\), take
\(n\ge1\) the largest vector dimension and
\[
 P_n(t)=t^n\!\!\prod_{\substack{j\le2n^2\\\varphi(j)\le n}}\Phi_j(t).
\]
The finite-observer space is the annihilator of the span of the
vectors \(E P_n(H)v\). One-hole and closed-term span saturation
compute it after the context tensor lift to degree \(\deg P_n\);
the three maps/values are independent actual choices at their
types and compose legally. To recall why the criterion is sound,
a finite output forces all observed Hankel quotient context
matrices to have eventually periodic powers. Conversely, for
rational context matrices that are individually eventually
periodic, the finite trace-radical quotient and ordered deletion
of successive contexts in an idempotent fibre give a uniform
subsequence compression. Applying it on any long repeated-type
path bounds the height of a shortest representative for every
root value. The zero set of \(P_n\) encodes precisely such
eventual matrix periodicity in dimension at most \(n\).
Enumeration up to the resulting height yields the actual menus.
The companion gives the full ordered deletion and matrix proof.
Over \(K\) use restriction of scalars in this calculation: the
input vector spaces and term/context maps are rational in a
specified basis of \(K\), and a \(K\)-valued observation is
finite if and only if all its rational coordinate observations
are finite. The intersection of these rational linear equations
on the coefficients of a \(K\)-linear form is \(K\)-linear
because sums and \(K\)-scalar multiples of finite observations
remain finite. Recover a \(K\)-basis by exact linear algebra.
Thus the later geometric tests are polynomial over \(K\); they
do not impose coordinate equations depending on other embeddings.

For a finite degree \(t\), the lift
\[
           T_t(X)=\bigoplus_{j=0}^t X^{\otimes j}             \tag{3}
\]
is multiplicative even when \(X\) is singular. The \(j=0\) block
is 1. Every polynomial of total degree at most \(t\) in the
entries of \(X\) is a linear functional on the entries of
\(T_t(X)\); one selects an ordered tensor coordinate for each
monomial. If a polynomial depends on several phases, separately
choose such a lift for each relevant phase, using its degree
in that phase's coordinates. The polynomial is then separately
linear in those lifted matrices, or separately linear with
coefficients polynomial in the unlifted visible phases.
Similarly the vector-space span of all reachable lifted values
of a pure type is computable by binary multiplication and finite
span saturation, retaining genuine words for the basis rows.
This is the full linear span, rather than the smaller list
of joint finite-observer values.

## 2. Computing joint phase closures when hidden slots use finite menus

For each hidden pure type \(D\), suppose we restrict its occurrences
as pure slots to a specified finite menu of actual matrices from
that type, retaining a genuine word for each menu entry. The
restricted model imposes no constraint on the number of active
nodes or their individual branch lengths. We can compute the
ordinary joint closure of all **full raw phase tuples**
\((X_0,\ldots,X_h)\) of restricted derivations.

First take \(h>0\). Choose the finite branching shape of the
active skeleton, the rules and types at the forks, the marker
rules at the leaves, and the types at the endpoints of the
remaining path segments. There are finitely many choices: every
unary chain is contracted to one segment and there are at most
\(h\) active leaves. Ignore inconsistent choices. An individual
segment is a path in a finite graph of active types, keeping the
same interval \((i,j)\). Each edge is an actual production with
one active child; it contributes a pure sibling product \(U\)
on the left or \(V\) on the right (with the identity on the
opposite side), or two identity factors for a unit rule.
For two nested edges,
\[
 (U,V)\cdot(U',V')=(UU',V'V).
\]
Encode the pair multiplicatively by
\(\operatorname{diag}(U,V^{\mathsf T})\), in the fixed size
\(d_i+d_j\). The label set of an edge is a polynomial image of
a pure sibling set and identities. Replace any visible sibling
set by its computable ordinary closure, and use the exact
finite menu for any hidden sibling. Each edge label is now
constructible with effective equations and inequations. The
replacement does not change the closure of the label products
of a fixed path: actual labels are dense and the choices at
distinct sibling occurrences are independent. Polynomial
evaluation on any finite Cartesian product preserves density
of its image in that image's closure. The closures of arbitrary
unions of these fixed-path images also agree before and after
the replacement, since any closed set containing all actual
images contains every individual enlarged image.

Compute the closure of path products between chosen endpoints
by regular-expression elimination on the finite graph. Finite
union and matrix product are constructible operations, and a
star is handled by the effective Zariski closure of the semigroup
generated by a constructible matrix set (Hrushovski–Ouaknine–
Pouly–Worrell, LICS 2018, Theorem 16), adjoining identity. It is
valid to replace a star by its algebraic closure in a larger
expression, because each finite product has the same closure
and the whole star is the union of the finite products. The
calculation is in algebraic geometry over an explicit field
extension of \(K\). It uses no compactness of matrix sets.
Assemble the independently chosen path labels and the fixed
fork/marker rules by polynomial products in their correct
yield order. One obtains the joint closure by projection and
ordinary algebraic closure of the constructible images, and
then finite union over skeleton choices. No independence
between the left and right product of the same path has
been assumed. If \(h=0\), the range is either an ordinary
pure visible closure or the supplied finite pure hidden menu
for the root type. This proves the finite-menu assertion.

## 3. Erasing hidden slots for an open test

For a polynomial \(q\) of the full raw phase tuple, let
\[
 B_q=\{Z(w):w\text{ is admitted and }q(X(w))\ne0\}.
\]
The ordinary closure of \(B_q\) is computable. In fact for this
step there is an exact equality of actual visible sets after
a finite restriction.

Lift each hidden phase only to the degree needed for \(q\).
For each hidden pure type choose a basis of the full linear
span of its actual lifted products, with genuine word
representatives, as in Section 1. Apply this finite menu
to every pure hidden slot. Fix an original derivation and
all its visible slots. With the active skeleton also fixed,
the value of \(q\) is multilinear in the lifted values of
its pure hidden slots: within a phase, multiply these values
in their original order and perform the separately linear
contraction (3). If the actual value is nonzero, expanding
each hidden value in its finite basis shows that at least one
combination of basis representatives also gives a nonzero
value. This combination is a legal actual derivation and
keeps exactly the same visible tuple. Conversely each
restricted term is actual. With no markers and a hidden root,
the same argument has just the root as a single slot.
Thus the two actual projected sets for \(q\ne0\) are equal.

Compute the full phase closure for these menus by Section 2.
Intersect it with the principal open \(q\ne0\), project to
the visible coordinates, and take ordinary closure. This
gives precisely \(\overline{B_q}^{\,Z}\): for any set \(S\)
and open \(O\), \(S\cap O\) is dense in \(\overline S\cap O\)
as a relative subset, and a polynomial image of a dense set
is dense in the image of that subset. Finite unions and finite
intersections of principal opens are also allowed, by handling
each branch separately and taking a product for an intersection.
This step does not give a test selecting equality loci from a
closure or from the lifted full-span menus.

## 4. Exceptional fibres and finite replacements

Now lift each hidden phase to the degree bound for \(f\).
For each hidden pure type \(D\), let \(V_D\) be the span of
its reachable lifted values and \(F_D\subseteq V_D^*\) the
finite-observer subspace. Fix a finite menu of actual words
having one representative for each joint signature of a basis
of \(F_D\). It exists and is effective by Section 1. In
particular an original word assigned to a slot has an available
representative on which every element of \(F_D\) agrees.

For a genuine marked derivation, choose one hidden pure slot
of type \(D\). Freeze all other parts of the derivation.
The scalar \(f\), as a function of the chosen lifted product
\(M\), is a linear functional \(\ell(M)\) restricted to \(V_D\).
The coefficients of \(\ell\) are polynomial in all the other
phase products and in the two fragments of the chosen phase
before and after this slot. To see this, the phase's lift is
\(T_t(L)M T_t(R)\), where \(L\) and \(R\) are those actual
fragment products. Use (3) and the linear contraction for
\(f\). Any term not depending on the chosen phase is handled
by the zeroth tensor coordinate.

Call a visible value \(z\) **exceptional** if it is realized by
at least one actual derivation with a chosen hidden slot at
which the resulting \(\ell\) is not in \(F_D\). Let \(B\) be
the set of exceptional values. This is an existential condition
on all actual derivations with \(Z=z\), not a condition on one
particular representation of \(z\). For every \(z\in B\), fix
its witness. Replacing just that slot by all its genuine
words leaves the visible tuple unchanged, and the readout
has infinitely many values by the definition of \(F_D\).
Over \(k\) an infinite subset of the affine line is Zariski
dense. The closure of (2) therefore contains
\[
                              \overline B^{\,Z}\times\mathbb A^1 .
                                                               \tag{4}
\]
Indeed a polynomial vanishing on (2) vanishes as a univariate
polynomial in the last coordinate at each \(z\in B\); each
coefficient consequently vanishes on \(\overline B^{\,Z}\).

Here is the constructive computation of \(\overline B^{\,Z}\).
There are finitely many types and oriented active-parent rules
at which a hidden pure slot can be chosen. For one such rule
\(A\to DB_0\) or \(A\to B_0D\) (where \(B_0\) is active),
make a copy of the typed grammar with a one-bit variable
indicating whether a distinguished replacement occurs below
that node. The ordinary rules propagate that bit by addition
with total at most one. At the chosen rule allow the whole
\(D\)-subtree to be replaced by a fresh marker, carrying bit
one, and require the other child bit zero; the start has
bit one. All original marker leaves have bit zero. The copy
enforces exactly one distinguished rule application. Because
the deleted \(D\) is productive, its position can be completed
to a genuine original tree with any word of \(D\). This copied
language is not required to reconstruct the removed word.
It leaves all visible products unchanged and splits only its
hidden phase into its \(L\) and \(R\) fragments. Add that
marker to the fixed ordered marker pattern and retag the
fragments by their new phases, with the same matrix morphism.
No order information about the other slots is lost.

A basis \(b_1,\ldots,b_e\) of the annihilator of \(F_D\)
in \(V_D\) is effective. The condition \(\ell\notin F_D\)
is precisely the finite union of principal opens
\(\ell(b_j)\ne0\). These are polynomial conditions on the
raw matrices of the newly marked word, by the expression for
\(\ell\). Section 3 computes the closure of their projections
to the original visible tuple; it retains that tuple exactly
at the word level before closing. Take the union over the
finitely many rules and sides. This algorithm computes
\(\overline B^{\,Z}\).

Let \(S_{\rm menu}\) be the set of pairs (2) from genuine
derivations in which all hidden pure slots use the joint
\(F_D\)-menus. Its ordinary closure is computable by Section
2, followed by the polynomial evaluation of \(f\) and
projection. Now consider any actual pair \((z,u)\) with
\(z\notin B\). In any genuine derivation of it, replace the
hidden pure slots one at a time by their same-signature words.
The visible value remains \(z\), and the tree after each
replacement is a genuine tree; active types and the other
maximal pure slots are unchanged. Therefore in every
intermediate tree the current coefficient at any next
chosen slot is in \(F_D\), by \(z\notin B\). Its next
replacement does not change \(f\). After finitely many
replacements the pair \((z,u)\) belongs to \(S_{\rm menu}\).
It is important to use the global definition of exceptionality:
merely checking that the starting derivation has no infinite
single-slot fibre need not remain true after a replacement.

We obtain the exact formula
\[
 \overline{\{(Z(w),f(X(w))):w\text{ admitted}\}}^{\,Z}
   =(\overline B^{\,Z}\times\mathbb A^1)\ \cup\
      \overline{S_{\rm menu}}^{\,Z}.                            \tag{5}
\]
Both terms on the right are contained in the left, by (4)
and because menu words are actual. For the other inclusion,
actual pairs over \(B\) lie in the first term and all other
actual pairs lie in \(S_{\rm menu}\). The union is closed.
This proves the main ordinary closure claim for \(h>0\).
For \(h=0\) and a visible root take the polynomial image of
the pure visible closure. For \(h=0\) and a hidden root,
the scalar finite-observer decision after lifting says
whether its closure is an exact finite set or the full line;
the empty grammar has empty closure. One may alternatively
treat the sole pure root as the hidden slot in (5).

The distinction between (5) and closing the set under every
scalar multiplication is substantial. Consider
\[
 T\to S t,\qquad S\to a S c\mid s,\qquad
 \mu(a)=\operatorname{diag}(2,1),\quad \mu(c)=2I,\quad
 \mu(s)=\mu(t)=\begin{pmatrix}0&1\\0&1\end{pmatrix}.
\]
The grammar gives \(a^n s c^n t\), \(n\ge0\).
The raw matrices have only the second column, equal to
\((4^n,2^n)^{\mathsf T}\). Their ordinary closure is exactly
the parabola \(x=y^2\) in that column space: the values of
\(y\) are infinite, and \(y\mapsto(y^2,y)\) is a closed
isomorphism onto its graph. Scalar saturation instead gives
a dense set in the whole column plane, since it contains
infinitely many distinct lines. In the marked proof, the
hidden word \(c^n\) is not independently selectable from
\(a^n\); only its pure slots are. Each such slot in this
example is a single fixed \(c\), so replacing its finite
signature does not destroy the parabola.

For a simple nontrivial exceptional fibre, choose the
visible phase value \(z=1\) or \(z=-1\), and independently
choose the hidden product \(X=\operatorname{diag}(2,-1)^n\).
Use \(f=(z-1)X_{11}+X_{22}\). The section over \(z=1\)
is exactly \(\{1,-1\}\), whereas over \(z=-1\) its closure
is the entire line. Replacing the hidden pure type by
one representative for each sign handles the first
section but, without (4), would lose most of the second.
Both examples use the same principal-open detection.

## 5. Rank-one barriers and all two-by-two matrices

Separate words containing a zero letter by a regular
restriction. Each such word evaluates to the zero matrix;
include the zero point exactly when the restricted language
is nonempty. The remaining words with no singular letter
are the invertible pure case of Section 1. With exactly
one singular letter \(a\), remark its position; the two
surrounding phases are visible invertible. On their joint
ordinary closure apply the polynomial map
\((X,Y)\mapsto X\mu(a)Y\).

For words with at least two singular letters, choose the
first and last singular letters \(a,b\) (the letters may
have the same label). Mark those two occurrences and keep
the preceding and following phases visibly invertible, and
the interval between them hidden and arbitrary. This
is a regular annotation of the language; preserve the
original grammar correlations. Factor each fixed rank-one
letter as \(p_a q_a^{\mathsf T}\) and \(p_b q_b^{\mathsf T}\)
over \(K\), by any nonzero pivot. If the visible matrices
are \(X,Y\) and the hidden matrix is \(W\), the raw product is
\[
                    \bigl(q_a^{\mathsf T}Wp_b\bigr)
                      Xp_a q_b^{\mathsf T}Y.                   \tag{6}
\]
The one hidden scalar is exactly \(q_a^{\mathsf T}Wp_b\).
Theorem 1 computes its joint closure with \(X,Y\), not
separate marginals. Apply (6), take ordinary closure of
its image, and union over all choices of the first and
last letters and the zero/one-singular cases. Empty hidden
words are permitted and have product \(I\). We never divide
by the hidden scalar, so actual zero values arising from
contraction as well as separate zero letters are covered.
This proves Theorem 2. In dimension two every nonzero
singular letter has rank one. The same argument also covers
an alphabet of higher rank singular interior letters when
the permitted words' first and last singular occurrences
are rank-one barriers (handled by the same regular restriction).

For dimension larger than two, replacing all letters by
their exterior powers gives a further exact consequence:
if \(1\le r<d\) and each letter is invertible or has rank at most \(r\),
then the ordinary closure of the observed \(r\)-th compound
matrices is computable, because every singular \(r\)-th
compound in that situation has rank at most one. In
particular for arbitrary \(d\times d\) letters one obtains
the ordinary closure of the \((d-1)\)-st compound, i.e.
cofactors up to a fixed change of coordinates when \(d\ge2\).
This is not the ordinary raw closure for unrestricted
higher-dimensional alphabets.

## 6. Effective cofinal and linear versions

For completeness, an effective tail cutoff can be
imposed before the above computation. We use the stable
factorization bound of Ait El Manssour–Naraghi–
Shirmohammadi–Worrell, SODA 2026, §2.3 Proposition 3
and Proposition 4(i). The argument below applies to
an arbitrary finite CFG and an arbitrary fixed raw
matrix morphism, even when it is not known how to
compute that morphism's full closure.

Put the phase-decorated grammar in Chomsky normal form;
write \(N\) for its number of nonterminals. Only the
start's optional empty word needs a separate convention.
Combine all raw phase products in one block diagonal
matrix morphism of dimension \(D_0=\sum_i d_i\), letting
each colored ordinary letter act only in its phase and
each marker act as the identity. For the unmarked problem
use the original matrix morphism. The paired context
representation is \(\operatorname{diag}(U,V^{\mathsf T})\)
with dimension \(2D_0\) over \(K\); represent it rationally
by restriction of scalars in dimension \(D=2D_0[K:\mathbb Q]\).
Let \(\eta=2^{D(D+3)}+1\). Every word of length at least
\[
                           b_0=2^{N(\eta+1)+1}                \tag{7}
\]
has a parse with a branch having more than \(N(\eta+1)\)
nonterminal nodes (indeed every such binary parse does).
Along it some nonterminal repeats at least \(\eta+2\)
times. Every segment between two consecutive repetitions
is a genuine same-type nonempty one-hole context. In
Chomsky normal form each traversed binary parent has
a nonempty side yield, so each such segment lengthens
the terminal word. Consider \(\eta\) consecutive such
segments and regard them as letters in a temporary
alphabet, all of weight 1, in their actual nested order.
The paired-matrix product is their correct composition.
Proposition 4(i) supplies a nonempty contiguous factor
whose product \(H\) is stable: it has the same rank as
all its positive powers. This holds also over \(K\),
since dimensions scale by \([K:\mathbb Q]\).
The factor itself is a genuine same-type context,
so one may replace it by arbitrarily many nested
copies in the original parse, leaving all other
subtrees unchanged. Grammar and phase constraints
are still satisfied. The lengths tend to infinity.

A stable square matrix decomposes as an invertible
map \(A\) on its image and zero on its kernel, since
image and kernel are complementary. The closure of
the positive powers of \(H\), and of any sufficiently
late tail of those powers, is the same. Indeed a
polynomial evaluation on \(H^j\), \(j\ge1\), is a
linear evaluation of a finite tensor-power lift
of \(A^j\) with a constant block. This lift has
invertible evolution. If the polynomial vanishes
eventually, its recurrence with nonzero constant
coefficient propagates zero backward through all
\(j\ge1\); the trivial zero-image case is constant.
Consequently the original raw tuple using one copy
of this context belongs to the closure of the tuples
using arbitrarily many copies. Its expression as
a polynomial in the paired context is obtained by
fixed external products and the fixed inner word.
The argument never replaces \(H\) by a nilpotent
power with lost rank.

Every raw tuple from the language with length at
least \(b_0\) therefore lies in every tail closure.
The reverse inclusion of their intersection in the
\(b_0\)-tail closure is immediate. In fact all tail
closures for \(b\ge b_0\) coincide. Computing the
closure once for the regular length restriction
\(|w|\ge b_0\) by the earlier sections yields the
cofinal result. Polynomial images, and restrictions
to open tests on the resulting observable tuple,
respect this stabilization by the density argument
of Section 3. If the original words were annotated
by replacing individual positions by markers, their
lengths are unchanged; any fixed extra separators
can equivalently be counted or not for cofinality.

For the linear Zariski variant, compute the
irreducible components of the ordinary closure and
take the linear span of each, then union the spans.
In any finite union of linear spaces containing the
ordinary closure, irreducibility forces each
component to lie in a single member. Conversely
the union of its spans contains the closure. These
spans are defined over \(K\), because each component
contains dense actual \(K\)-points away from the
other components. The same construction applies to
the stabilized tail. All algebraic computations
use finite equations over effective number fields.

## 7. Limit of the one-slot argument

Two arbitrary hidden scalars require more information
than the presence of an infinite fibre. For example,
with no visible state and a single hidden type
admitting \(\operatorname{diag}(2,4)^n\), the reading
of both diagonal entries gives \((2^n,4^n)\). Its
closure is a parabola, not the affine plane, though
both individual readings have infinite image. This
already happens for a regular language. Formula
(5) uses that a proper algebraic subset of an
affine **line** is finite; it does not assert that
a rank-one local substitution is adequate for an
arbitrary vector fibre. The pair \((Z,f)\) retains
everything visible, without assuming any actual
fibre independent of its visible observation.

As distinct contexts, take two arbitrary independently
chosen scalar-valued slots with available value 1 and
infinitely many alternatives. The polynomial
\((x-1)(y-1)\) is insensitive to a one-slot change at
\((1,1)\), yet sensitivity can appear after changing one
slot. This explains why (5) recognizes exceptional
visible values using all actual derivations, not a
marker in just one selected witness tree. The theorem
computes a closure and nonemptiness of open conditions;
it does not recognize general equality fibres or solve
matrix membership.
