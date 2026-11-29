# Universal character observations under context-free control

Changing the representation of the selected words from an explicit
finite automaton to a context-free grammar introduces exponential
compression. For a single exact multiplicative observation this
change has a precise complexity consequence. The two universal
questions become equivalent to checking whether an integer arithmetic
circuit evaluates to zero. The cofinal version uses a bounded
**interval** of derivation heights, not a truncation in written
word length. Bounded derivation rank recovers deterministic
polynomial-time character tests and permits computation of
the full and cofinal binomial hulls.

An arithmetic circuit here has constants 0 and 1, binary addition,
subtraction and multiplication, and one integer output. Write
\(\mathsf{EqSLP}\) for deciding whether its output is zero.
It is important that this is the constant-output problem,
not polynomial identity testing with formal indeterminates.
The two usual circuit problems are polynomial-time interreducible,
but the construction here produces one constant-only circuit.

**Theorem.** Fix the following input model:
finitely many affine monomial maps of an algebraic torus by
integer exponent matrices and nonzero algebraic multipliers,
a nonzero-coordinate algebraic starting point, a context-free
grammar \(G\) of selected words, and a finite explicit list
of character equalities with nonzero algebraic targets.
All algebraic atoms are encoded by their rational minimal
polynomials and certified isolating roots; matrix entries and
character exponents are binary integers.
Each of the following problems is \(\mathsf{EqSLP}\)-complete
under deterministic polynomial-time many-one reductions:

1. Every selected word satisfies all the character equalities.
2. Every sufficiently long selected word satisfies all the
   character equalities.

The length threshold in the second question is existential,
not supplied. For the lower bounds just one equality of two
fixed coordinates is enough. One may fix the entire system
other than \(G\): six positive monomial generators of dimension
six with entries 1 or 2, and a starting point with only \(1/2\)
and \(1/4\) as coordinates. For the first question the lower
bound uses a singleton language compressed by a straight-line
grammar. For the second it uses the same singleton prefix
followed by an arbitrary number of an identity-on-observation
letter. Both problems are therefore in coRP, but no equality
between coRP and deterministic polynomial time is asserted.

## 1. Reduction to a linear observation

Let the alphabet specify maps \(\Phi_a(x)_i=c_{ai}\prod_j
x_j^{B_{a,ij}}\). Generate one multiplicative group \(\Gamma\)
from the starting coordinates, all multipliers, and all the
observed target constants. Its relation lattice is computable
in deterministic polynomial bit time by the multiplicative
part of Combot's theorem: form the squarefree product of
the separate minimal polynomials, match each labelled atom
to its certified isolated root, and restrict the homogeneous
relation lattice to the given labelled atoms. In particular
this is the product-**equals-one** lattice, not just relations
up to unspecified roots of unity. Duplicated roots can be
retained by a linear map on their formal exponent vectors.
Smith normal form gives the coordinate presentation
\(\Gamma\cong\mathbb Z^h\oplus\mathbb Z/m\), the second factor
cyclic since a finite subgroup of \(\mathbb C^\times\) is
cyclic. No common large splitting field of the atoms is needed.
For positive rational data one can instead use a gcd-free
basis and integer lattice operations.

Each letter acts as an integer affine update on the free
exponents with a corresponding update modulo \(m\) on
each of the \(s\) torsion exponents. Homogenize with a
constant coordinate 1. For the free update let \(M_a\)
be the integer matrix, \(v\) the seed vector and \(R\)
the integer matrix reading all observed exponent mismatches
against their target exponents. Reading the letters in time
order means \(M_{uv}=M_vM_u\) on column states. The free
part of all equalities is exactly \(R M_w v=0\).
For the torsion part the analogous matrices over \(\mathbb Z/m\)
give congruences. The dimensions and all matrix entry lengths
are polynomial in the written inputs. When \(m=1\) omit
the torsion test; if the free rank is zero its test is
automatically true. No expanded orbit values are used.

## 2. Two finite-height results for matrix sets

Put the grammar into binary Chomsky normal form. A possible
start production for the empty word is handled separately,
and the start symbol can be taken not to occur on right
sides of that production's grammar. The nonempty derivations
have terminal leaves and binary productions \(X\to Y Z\).
Their height is the number of binary production edges on
a longest root-to-leaf path, with a terminal production
at height zero. A derivation with word length \(\ell\)
therefore has height between \(\log_2\ell\) and \(\ell-1\).
This is why a bound on height and a bound on length give
equivalent eventual-universal conditions; no claim is made
that the two numerical bounds are the same. In particular
there are no unbounded empty or unit-production derivations
for a fixed nonempty word in this normal form.

Consider first \(D\times D\) matrices over \(\mathbb Q\),
using the linear span of product matrices in the full
matrix algebra. Let \(N\) be the number of nonterminals.
Write \(V_X^{\le h}\) for the span of matrices of all
derivations rooted at \(X\) of height at most \(h\).
The initial spans at \(h=0\) use the terminal
productions. Each next height adds the products of the
two child spans for each binary production.
Here and below a product of two spans denotes the
span of all matrix products; bilinearity means
one may use products of basis elements, and for
a production \(X\to YZ\) the order is \(Z\) then
\(Y\) on the left-to-right matrix multiplication
convention above.
The tuple of spaces ascends. Each strict step increases
some dimension, so after at most \(N D^2+1\) steps
it stabilizes; a single equality propagates by the
same grammar operator. Write \(V_X\) for the resulting
full span of all derivation matrices.

Let \(W_X^{\ge h}\) be the span using all derivations
at height at least \(h\), with \(W_X^{\ge0}=V_X\).
For \(h\ge0\) the exact recurrence is
\[
 W_X^{\ge h+1}
   = \sum_{X\to YZ}
       \left( W_Z^{\ge h} V_Y + V_Z W_Y^{\ge h}\right).
                                                               \tag{1}
\]
A tall binary tree has at least one tall child,
so both sides agree by bilinearity; derivations
with both children tall may occur twice in this
span and this does not change it.
The tuple descends and again stabilizes after
at most \(N D^2+1\) steps, with an equality
propagating. Let \(H=N D^2+1\).
We also have the exact **height window**
\[
 W_X^{\ge h}=
 \operatorname{span}\{ M_w:\text{there is an }X
       \text{ derivation of }w\text{ with height in }[h,H+h]\}.
                                                               \tag{2}
\]
The case \(h=0\) follows from the increasing
span computation. Inductively select representative
derivations for the tall child with heights at
most \(H+h\), and for the unrestricted child
with height at most \(H\). Their product
derivations have height between \(h+1\) and
\(H+h+1\). Their spans generate the right
side of (1), proving one inclusion in (2);
the opposite inclusion follows from the
definition. Thus **all** heights are tested
by \([0,H]\), and the **cofinal** span is
tested by \([H,2H]\).
These statements concern matrix spans, not a
pumping lemma preserving individual weights.

In a finite module over \(\mathbb Z/m\), the same
argument gives the increasing and decreasing
submodules with exactly the same recurrences:
matrix multiplication is bilinear over this ring
as well. The tuple has at most \(N D^2\log_2 m\)
strict steps in either direction since a proper
inclusion changes the size by at least a factor 2.
Compute sums and products from module generators
and compare them by lifting the generators to
\(\mathbb Z^{D^2}\), adjoining \(m\mathbb Z^{D^2}\)
and taking integer normal forms. The lifted lattices
are exactly the submodule preimages, and generators
can be reduced modulo \(m\) between computations.
This is deterministic polynomial bit time and
does not require factoring \(m\). Compute the
starting nonterminal's full and cofinal module
and apply the torsion readout to its generators.
This decides the torsion part of both assertions.
If the empty word was accepted, test it separately
for universal validity, not for eventual validity.

## 3. One circuit, no large matrix expansions

Computing the rational spans directly would not
justify polynomial bit time: the actual words at
even the first useful height can have exponential
length. Instead use their height windows to build
a single zero-test circuit.

For each \(X\) let \(A_X(h)\) be the sum of
\(M_w\otimes M_w\) over all \(X\)-rooted
derivation **trees** of height at most \(h\).
Each such set of trees is finite. At height zero
this is a sum over terminal productions.
At the next height use
\[
 A_X(h+1)
    = A_X(0)+\sum_{X\to Y Z} A_Z(h) A_Y(h).
                                                               \tag{3}
\]
Every tree counted at height at most \(h+1\)
is either terminal or has a particular binary
production and two trees of height at most \(h\).
Conversely these choices give the exact trees
in that set. Multiplication of tensor powers
agrees with the tensor of the matrix product.
Distributivity gives (3) without enumerating
the trees. Grammar ambiguity simply counts
the same word a positive number of times.

Build the entries of (3) as arithmetic circuits,
sharing all lower-height entries, up to height
\(2H\). Each matrix has size \(D^2\), there
are polynomially many products and levels,
and each entry is constructed by a polynomial
number of gates. Input integer constants can
be constructed from 0 and 1 in a number of
gates linear in their binary lengths. These
are statements about circuit size, not the
size of the integers computed.

Let \(S\) be the start variable. Use \(A_S(H)\)
for universality and \(A_S(2H)-A_S(H-1)\) for
eventual universality. The subtraction leaves
the exact sum of tensors of the trees in the
height interval, not an alternating approximation.
For each row \(r\) of \(R\), multiply the chosen
tensor matrix on the left by \(r\otimes r\) and
on the right by \(v\otimes v\), and add the
result over \(r\). This single integer is exactly
\[
            \sum_{\text{trees in the chosen interval}}
                              \|R M_w v\|_2^2 .
\]
It vanishes if and only if every represented
tree has zero free mismatch. The equivalence
with the appropriate full or cofinal problem
is (2) and finite-dimensional linearity.
For the first question add \(\|Rv\|_2^2\) if
the start also accepts the empty word. If
the torsion part has already failed, output
the fixed arithmetic circuit 1 instead.
Thus the transformation is one deterministic
polynomial-time many-one reduction to
\(\mathsf{EqSLP}\), for each question.
It does not call a rank or equality oracle
to choose hidden basis words.

The standard modular zero test for an integer
circuit gives coRP. For completeness, the
binary logarithm of the output's magnitude
is at most exponential in the circuit length,
by induction on addition, subtraction and
multiplication gates. A nonzero integer
with that bound has at most exponentially
many distinct prime divisors. Uniformly
sampling a prime of sufficiently large
polynomial bit length and evaluating gates
modulo it detects nonzero with constant
probability. Exact primality with a
polynomial rejection cutoff preserves the
one-sided bound, and zero always accepts.
This is the usual straight-line program
zero test, not an extra deterministic
claim for it.

## 4. Hardness with all dynamics fixed

Here is a fixed-size reduction using elementary integer
matrices. This is the commutator mechanism behind the
classical compressed-word lower bound for matrix
groups; the argument below adapts it to two-coordinate
equality and to both context-free selection quantifiers.

In dimension three write \(T_{ij}(c)=I+cE_{ij}\),
where \(E_{ij}\) is an elementary matrix with \(i\ne j\).
For an integer arithmetic gate with value \(a\), build a
straight-line word \(W(a)\) evaluating under ordinary matrix
product order to \(T_{12}(a)\).
Use the fixed alphabet consisting of \(T_{12}(1)\),
its inverse, a permutation matrix \(P\) for the
cycle \(1\mapsto2\mapsto3\mapsto1\) and its inverse,
a permutation matrix \(Q\) exchanging 2 and 3,
and the identity letter \(I\). All entries of these
six matrices are in \(\{-1,0,1\}\).
The identity word letter and \(T_{12}(1)\) give
constants 0 and 1 respectively.
Concatenation of two \(T_{12}\) words adds
their parameters, and inverse words negate them.
Build the inverse word of each already named gate
simultaneously by reversing concatenation order
and replacing each terminal by its inverse.
All words are represented by references to earlier
nonterminals, not expanded as strings.

For multiplication, the commutator of
\(T_{12}(a)\) and \(T_{23}(b)\) is \(T_{13}(ab)\):
indeed \(E_{12}E_{23}=E_{13}\) and all reverse
and repeated products needed in this calculation
vanish. The second factor \(T_{23}(b)\) is a
conjugate of \(T_{12}(b)\) by \(P\).
Conjugate the commutator by \(Q\) to turn
\(T_{13}(ab)\) back into \(T_{12}(ab)\).
Written with references to the existing forward
and inverse words, this takes only bounded
additional straight-line grammar size per gate.
The same is true for subtraction by using the
inverse word of the second summand.
Thus any integer circuit is represented by a
single compressed word over the fixed six-letter
alphabet.

To use time order for column vectors, reverse
that compressed word, which takes the same
linear-size grammar operation on the shared DAG.
Let \(C\) be the corresponding three-row signed
matrix for each fixed letter. Replace it by
\[
   \widetilde C=
   \begin{pmatrix}C^++J&C^-+J\\ C^-+J&C^++J\end{pmatrix},
\]
where \(C=C^+-C^-\) with nonnegative parts
and \(J\) is the all-ones \(3\times3\) matrix.
All entries are 1 or 2, and the difference
between the two three-coordinate blocks evolves
by the signed matrix \(C\).
Interpret \(\widetilde C\) as a monomial
exponent matrix on the positive torus.
Use the fixed initial point with exponents
\((\mathbf1+e_2,\mathbf1)\) in base \(1/2\).
The two first coordinates, one in each block,
of the resulting torus point are equal exactly
when the first coordinate of their exponent
difference is zero. After the compressed
reversed word this difference vector is
\(T_{12}(a)e_2=e_2+a e_1\). Thus the observation
tests precisely whether the circuit output is zero,
despite the positively contracting map at every
individual step.

For universality the grammar can select just this
one compressed word. For eventual universality,
append an arbitrary number of copies of the
fixed letter for the signed identity matrix.
Its positive lift still contracts in the original
torus, but preserves the exponent difference.
The resulting grammar describes the prefixed
unary-star language with only polynomial additional
size. At every accepted length its same mismatch
is zero exactly when the circuit output is zero,
and accepted lengths are unbounded. These restricted
languages are regular as sets, but given by their
compressed grammar rather than by an explicit
possibly enormous automaton. They can also be
written with unambiguous grammars. This proves
both lower bounds.

## 5. Scope for nonlinear Laurent observations

The height-window mechanism gives an effective extension
for any **particular** finite Laurent equality under
context-free selection, though not the bit complexity
claimed for character tests. In a fixed multiplicative
torsion panel the integer free exponent points where the
Laurent equality holds form the trace of a finite union
of rational affine spaces, with a computable bound \(K\)
on their number. This follows by splitting a vanishing
sum into minimal subsums and applying the explicit unit
equation bound to their ratios, as proved in the
regular-selection companion. A point outside the union
can be separated from it by a polynomial of degree
at most \(K\), a product of affine separators for its
individual components. The positions of those
components need not be computed.

Use the \(\le K\) homogeneous polynomial features on
the exponent vectors, or equivalently \(K\)-fold
tensor powers of the homogeneous matrix updates.
The height-window proof in Section 2 applies to
these larger finite-dimensional matrix spaces.
Thus finitely many derivation trees suffice for
each of the two universal questions, even without
a direct algorithm for the entire affine hull of
the context-free exponent observations. For general
algebraic atoms, split the context-free language
into its finitely many torsion panels by intersecting
with the regular torsion-state automaton. Within
each panel the fixed torsion factor only modifies
the coefficients. The standard grammar/automaton
product gives the panel grammar, and there are
finitely many panels so the eventual thresholds may
be maximized. Direct exact evaluation of each
finite set of words is effective.
We do not assert coRP for this nonlinear extension:
a polynomial-height compressed word can have
exponential written length, and expanding a rational
power at its endpoint can cost much more than the
arithmetic-circuit computation of the integer
exponent mismatch in Sections 1–3.

These are universality statements on abstract grammars
and matrices, not algorithms for existence or avoidance
of an observation, or equivalence of context-free
languages. The next section gives full binomial
closures in a bounded-derivation-rank regime.

## 6. Bounded derivation rank and synchronized linear hulls

Use the Horton--Strahler rank (tree dimension):
a terminal leaf has rank zero; a binary node has the greater
of its two child ranks if they differ, or one more than their
common rank if they agree. This is a property of the derivations
of the supplied grammar. Given a bound \(r\), take the sublanguage
of words that have at least one derivation of rank \(\le r\).
If every word has such a derivation this is the whole language,
even if some other parses have unbounded rank.

**Bounded-rank theorem.** For fixed \(r\), both character tests
in the main theorem have deterministic polynomial bit algorithms
on this sublanguage. For arbitrary supplied finite \(r\), the full
and cofinal ordinary torus Zariski closures of its monomial
observations are computable finite unions of binomial cosets.
A further regular filter is allowed, and the algebraic atom
model is unchanged. No polynomial bound is asserted for the
full coset list and no full-hull algorithm is asserted with
unbounded derivation rank.

To select the trees, annotate each nonterminal \(X\) by an
exact rank \(j\le r\). A binary rule
\((X,j)\to(Y,k)(Z,l)\) is retained just if
\(j=\max(k,l)+\mathbf 1_{k=l}\); terminal rules have rank zero.
Take the finite union over allowable start ranks, with the
empty word handled separately. This standard annotation has
polynomial size for fixed \(r\).

A rank-\(\le r\) tree of height \(\le h\) has at most
\[
                         \sum_{i=0}^r\binom hi                    \tag{4}
\]
leaves. Indeed both children have rank at most \(r\) and at
least one has rank at most \(r-1\); Pascal's identity gives the
induction on height. Rank zero consists of one leaf.
Choose actual representative matrices for bases in the span
recurrences of Section 2, retaining independent products of
child representatives instead of changing those products to
echelon rows. In the increasing span computation their
heights are at most \(H\); for \(W_X^{\ge h}\) they can be
chosen in \([h,H+h]\) by (2). Equation (4) gives polynomial
word lengths for fixed \(r\), hence polynomial matrix entry
lengths and deterministic exact rational elimination. The
torsion procedure is unchanged. In particular this works for
linear grammars: binarize their single-spine rules by adjoining
terminal leaves one at a time, keeping ranks at most one.

For clarity it is possible to test whether **all** productive
start derivations of a given binary grammar have bounded
rank. Trim nonproductive or inaccessible nonterminals.
If \(X\to YZ\) has both children in the strongly connected
component of \(X\), productivity lets each child return to
an \(X\)-hole along a spine. This produces a context with
two \(X\)-holes, whose iteration and filling give arbitrary
ranks. Conversely without such a production, there is at
most one same-component child at each step; if all child
components strictly below it have rank at most \(t\), the
spine and its termination can have rank at most \(t+1\).
Induct over the acyclic component order and finite trees.
This tests a property of the supplied grammar, not whether
its language has another grammar of bounded rank.

### Linear product closures and the same-rank spine

Use the rational linear Zariski topology, whose closed sets
are finite unions of rational linear subspaces. It is
Noetherian and its subspaces are irreducible, by the same
finite-union argument as for affine subspaces in the
regular-selection companion. If \(S\subset V\) and \(T\subset W\)
are dense in linear subspaces for this topology and \(b\) is
bilinear, then
\[
             \overline{b(S,T)}^{\,\mathrm{lin}}
                          =\operatorname{span} b(V,W).            \tag{5}
\]
Indeed, if a finite union of linear spaces \(H_i\) covers
\(b(S,T)\), for any fixed \(s\in S\) the linear preimages of
the \(H_i\) under \(b(s,\cdot)\) cover \(T\). Density and
irreducibility put \(b(s,W)\) in some \(H_i\). The set of \(s\)
satisfying this for a fixed \(i\) is linear. Density and
irreducibility now put \(b(V,W)\) in some \(H_i\). The reverse
containment in (5) follows because the span is closed.
For arbitrary finite-union hulls this says that the product
hull is the union of the spans of the products of all
component pairs. Each original set is dense on its
irreducible components: otherwise replace a component by
the proper closure of its share of the set. Equation (5)
does not say that an individual bilinear image is itself a
linear subspace.

Let the homogeneous update matrices have size \(D\), so
their vector-space dimension is \(d_0=D^2\).
Compute the finite-union linear hull of actual word-product
matrices for each annotated nonterminal, by induction on
rank. Rank zero gives finitely many terminal matrices; its
linear hull is the union of the lines spanned by those
matrices (and a possible zero subspace). Linear topology
is not the ordinary point-closed polynomial topology.

A tree of rank \(j>0\) has a unique rank-\(j\) spine
until its final split into two rank-\(j-1\) children.
At that split choose one component of each child hull,
and take the span of their products by (5). These give
finitely many initial subspaces at the bottom of the spine.
Moving upward along the spine, choose the grammar rule and
one component of the lower-rank side-branch hull.
Its matrices supply left- or right-multiplication operators,
according to the position of the branch in the word.
For a fixed upward path with these choices, its actual
product set has linear closure equal to one subspace
\(V_{\rm path}\), by repeated application of (5).
That subspace is equivalently the span of the products
obtained by choosing only basis operators at each step
and basis matrices at the bottom, by multilinearity.
The different occurrences of a lower-rank branch have
independent choices of their trees.
All trees arise along some such path, so the desired
closure is the closure of the union of the \(V_{\rm path}\)'s.

### Preserving each path with synchronized lanes

It is not enough to find the closure of all basis products
with their paths forgotten. Instead use \(d_0\) matrix lanes,
following the same grammar path and the same component
choices. At each step, freely choose a separate basis
multiplication operator in each lane from the common
operator subspace, and at the bottom independently choose
a basis matrix in each lane from the common initial
subspace. For a zero subspace use the singleton basis
\(\{0\}\) in this procedure. These are finitely many
rational block-diagonal updates with a finite-state path
filter; no word or product length bound is assumed.
The finite automaton records the current annotated
nonterminal and the selected finite grammar alternatives.
It accepts a path when it has reached the queried
nonterminal, including empty upward paths at a valid base.

For every fixed path, a basis of \(V_{\rm path}\) uses
at most \(d_0\) endpoint products and can be selected
together in the lanes, padding with duplicates. Every
reached tuple also lies in some \(V_{\rm path}^{d_0}\).
Hence the union of the linear spans of reached tuples
is exactly the union of the \(V_{\rm path}\)'s.
In particular different paths may not be selected
independently in different lanes.

Compute the linear hull of the tuple orbit with this
regular path filter by Bell--Smertnig. For each possible
seed tuple, use the one-hot linear automaton lift and
project onto accepted states as in the regular companion.
A rejecting word projects to zero. If there is no
accepting path, detected by ordinary finite graph
reachability, that seed contributes nothing; otherwise
adding zero does not change any nonempty linear hull.
Take the finite union of these hulls over the seed tuples.

For each irreducible tuple component \(K\), return the
sum of its \(d_0\) coordinate projections as one subspace.
This gives the exact desired hull: a finite closed union
\(\bigcup_i H_i\) contains the span of every reached
tuple precisely when every tuple lies in
\(\bigcup_i H_i^{d_0}\), since each tuple span is
irreducible. Containment in that closed union holds
for the reached set precisely when it holds for
its hull. Then each component \(K\) lies in some
\(H_i^{d_0}\), equivalently its coordinate-projection sum
lies in that \(H_i\). This proves the claim for all
finite closed unions, not just a single containing
linear subspace. It completes the bounded-rank
induction using only effective rational operations
and the regular-orbit hull computation.

For the cofinal matrix hulls, start from these full
hulls, and use (1) with finite unions in place of
span sums and the rule (5) for product closures.
This is an exact recurrence for the closures of
all trees having at least a specified height.
The tuple descends, stabilizes by Noetherianity, and
stays constant after the first equality. Word length
and derivation height are cofinal, so it also gives the
stabilized word-length hull.

Finally compute each torsion panel separately by the
finite product of the grammar and the torsion automaton,
and an optional regular filter. The product labels
nonterminals by start and end states, preserving the
binary tree shape and rank. Map the free matrix hull
by \(M\mapsto Mv\); this linear map is closed and
continuous for the linear topology. Intersect with
the chart of homogeneous coordinate 1, since the actual
vectors all have that coordinate. The induced chart
topology is finite unions of affine rational subspaces,
giving precisely the free-exponent hull needed by the
regular companion's multiplicative shadow theorem.
The fixed panel multiplier supplies the corresponding
torsion gauge. Add the empty-word observation if present
for the full case only. This proves the full and cofinal
binomial closure statement without computing the ordinary
polynomial Zariski closure of the full matrix image.
