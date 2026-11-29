# Finite images of rational multilinear tree observations

We use finite, sorted tree grammars over \(\mathbb Q\). Each sort \(a\)
has a finite-dimensional rational vector space \(V_a\). A production
with output sort \(a\) and ordered child sorts \(a_1,\ldots,a_r\)
is labelled by a specified multilinear map
\(\prod_i V_{a_i}\to V_a\). A nullary production supplies a fixed vector.
Every closed, well-typed term is evaluated from its leaves upward.
A specified start sort \(s\) has a linear output map
\(\rho:V_s\to \mathbb Q^m\). Terms are actual finite production trees;
child occurrences are chosen independently according to their sorts.
There is no assumption of nonnegative coefficients.

This covers ordinary weighted tree automata over \(\mathbb Q\) by
taking the vector of state weights at a node and the usual bottom-up
multilinear transition. A regular tree-language restriction can be
included in the sorts. It also covers products of arbitrary rational
matrix letters selected by an arbitrary context-free grammar: use
matrix multiplication at binary productions and the letter matrix
at a terminal production. Output semantics in that instance is the
value of the word, not a sum over its parses.

**Theorem A (finite-image criterion).** For a given rational sorted
multilinear tree grammar and output map, it is decidable whether the
output image is finite. In the finite case one can enumerate its
entire image and construct a finite tree automaton describing the
fibre of each output. An ordinary weighted tree automaton of finite
image consequently has an effectively constructible equivalent
crisp-deterministic weighted tree automaton. In the infinite case the
algorithm can return one genuine self-context, one genuine inner
term, and one genuine exterior context such that iterating that
single self-context yields infinitely many values of one output
coordinate.

The exact criterion is that every genuine self-context of each sort
act by a matrix with eventually periodic powers on that sort's
reachable observable quotient, described below. There is a computable
bound on the height needed to represent every value when the image
is finite. It depends only on the number of sorts and the maximum
dimension of the spaces, not the numerical coefficients or the size
of the finite image. The algorithm does not claim polynomial time.

**Theorem B (order-preserving deletion).** For every \(d\ge1\) there
is a computable \(C(d)\) with the following property. Let
\(M\subseteq M_d(\mathbb Q)\) be a monoid in which every element has
eventually periodic powers. From any finite sequence of elements of
\(M\) one can delete entries, without reordering or repeating any
retained entry, to obtain a subsequence of length at most \(C(d)\)
with precisely the same full matrix product. The monoid need not be
finite or finitely generated. One valid choice is
\[
 C(d)=(2d)^{3(2d+1)^{d^2}}.                                      \tag{1}
\]
The empty sequence has the identity as product.

**Theorem C (all finite-valued linear observers).** For a fixed
sorted multilinear grammar, without a choice of start output form,
the linear forms on its reachable start space that have finite
image constitute a computable vector space. The joint observation
by a basis of that space has finite image; one can list its exact
values with genuine representative terms. For any supplied degree
bound the analogous subspace of polynomial observations of bounded
degree is also computable.

A diameter bound for a finite matrix monoid does not supply the
ordered-subsequence conclusion. Repetition or reordering can
prevent a grammatical shortening, where the retained entries are
specific nested portions of a given parse. Below, the new step is
an exact deletion identity within an idempotent fibre of the
semisimple quotient; a standard factorization forest then lifts it
to arbitrary sequences.

## 1. A uniformly finite trace quotient

Write \(A=\operatorname{span}_{\mathbb Q} M\), a unital subalgebra of
\(M_d(\mathbb Q)\). Its Jacobson radical \(J\) is the kernel of the
pairing
\[
                       (x,y)\longmapsto\operatorname{tr}(xy).
 \tag{2}
\]
The trace is that of the given faithful representation on
\(\mathbb Q^d\). Here is a justification of both this fact and the
nilpotence bound we need. After extension to an algebraic closure,
take a composition series for the faithful module. Elements
annihilating every simple composition factor strictly lower the
filtration, so form an ideal of nilpotence index at most \(d\).
The quotient acting on the direct sum of the simple factors is
semisimple: it acts faithfully on a semisimple module, so its
radical annihilates that module and is zero. Hence the ideal just
described is precisely the radical. Each simple matrix block of
the quotient occurs in at least one of the composition factors,
since that semisimple action is faithful. On the quotient, the
pairing (2) is the sum of the usual trace pairings of those simple
matrix blocks, each multiplied by its positive integer
multiplicity. It is nondegenerate in characteristic zero. The
radical is therefore the full trace kernel over the algebraic
closure. Trace kernels commute with scalar extension, so the
rational kernel has \(d\)-th power zero and the stated equality
over \(\mathbb Q\) follows as well (or use semisimplicity under
extension in characteristic zero). In particular \(J^d=0\).

Every element of \(M\) has eigenvalues either zero or roots of
unity: equality of two positive powers forces this on the
nonzero eigenvalues. Its trace is consequently a rational
algebraic integer and all its summands have absolute value at
most one. The trace belongs to
\(\{-d,-d+1,\ldots,d\}\). Choose a rational basis
\(b_1,\ldots,b_t\) for \(A\) from elements of \(M\);
\(t\leq d^2\). For \(x\in M\), each \(\operatorname{tr}(xb_i)\)
belongs to the same palette since \(xb_i\in M\).
By (2) these traces jointly distinguish the images \(x+J\).
Thus the quotient monoid image \(\bar M\) has at most
\((2d+1)^{d^2}\) elements. This is the classical trace-counting
method for finite irreducible matrix semigroups applied to the
faithful semisimple quotient; finiteness of \(M\) was not used.

## 2. Deleting the middle of an idempotent fibre

Fix an idempotent \(e\in\bar M\). There is an idempotent
\(P\in M\) lying over \(e\): take a sufficiently late power,
with exponent a multiple of the eventual period, of any
\(x\in M\) over \(e\). Work in the decomposition
\(\mathbb Q^d=\operatorname{im}P\oplus\ker P\).
For any \(x\in M\) over \(e\), \(PxP-P\in J\), so on the
first summand \(PxP\) is the identity plus a nilpotent.
It also belongs to \(M\) and has eventually periodic powers.
An invertible unipotent matrix with eventually periodic powers
has finite order and must be the identity in characteristic
zero. Thus \(PxP=P\). The bottom-right block
\((1-P)x(1-P)\), viewed with zeros on the other coordinates,
belongs to \(J\): its image is \((1-e)e(1-e)=0\).
Writing the blocks of \(x\) as
\[
                              x=\begin{pmatrix}I&b\\c&D\end{pmatrix},
 \tag{3}
\]
we see that any product of \(d\) bottom-right blocks \(D\)
from the fibre is zero. The same assertions hold for any
nonempty product of elements of this fibre, since \(e^2=e\).
If \(\operatorname{im}P=0\), the whole fibre lies in \(J\)
and the statements below on such products follow immediately.

For an ordered sequence \(x_i\) in the fibre, all **completed
excursions** from the first block to the second block and back
vanish individually:
\[
                 b_iD_{i+1}\cdots D_{j-1}c_j=0
                        \qquad(i<j).                             \tag{4}
\]
To see this, apply the top-left identity
\(P x_i\cdots x_j P=P\) to the indicated subproduct.
Expand the top-left block by block multiplication.
The term using only first-block identity entries is \(I\).
Any other block path contains an excursion from the first to
the second block and back. If an excursion uses fewer than the
full \(j-i+1\) factors then that block path is zero by
induction on length. The only remaining nonconstant path is
the full excursion in (4), so subtracting \(I\) proves it.
The argument starts with two factors; no division is used.

For a product of \(n\) factors, its top-right block is the
sum over a final exit at index \(i\) of
\(b_iD_{i+1}\cdots D_n\). It depends on the last \(d\) factors.
The bottom-left block is the reverse entry formula and
depends on the first \(d\). The bottom-right block is
\[
 D_1\cdots D_n
 +\sum_{i<j}D_1\cdots D_{i-1}c_i b_jD_{j+1}\cdots D_n .
 \tag{5}
\]
Indeed, a surviving block path from the second block back to
itself can make at most one visit to the first block, since a
second visit would contain a completed excursion (4).
For \(n\ge2d\) the pure \(D\)-term is zero; a summand in (5)
can be nonzero only if \(i\le d\) and \(j\ge n-d+1\).
These ranges are disjoint. Comparing the four block
formulas for the original sequence and the sequence reduced
to its first and last \(d\) factors gives identical products.
Thus one may delete every intervening factor. This holds for
every idempotent fibre, even when that fibre is infinite.
It does not require the matrices in the fibre to commute.

Apply Simon's factorization forest theorem to the sequence
under its morphism to \(\bar M\), using the height bound
\(3|\bar M|\) of Kufleitner's formulation. Use a finite
alphabet consisting only of factors of the given sequence,
or label positions separately. Leaves are sequence entries.
An internal node is binary or else the images of all its
children are the same idempotent. In the latter case retain
at most \(2d\) children by the preceding deletion identity.
Do this recursively; each retained child represents exactly
its original full matrix product. The resulting tree yields
an original subsequence with unchanged product, has branching
at most \(2d\), and has height at most \(3|\bar M|\).
This gives (1) and Theorem B. The argument selects a
subsequence; it never inserts the idempotent \(P\) into
the output sequence.

## 3. Reachability and observable quotients of the typed algebra

For each sort \(a\), let \(R_a^0\) be the set of genuine
closed-term values and let \(T_a=\operatorname{span}R_a^0\).
These spaces and bases consisting of actual values are
effective. Initialize with the nullary productions, and
for each production apply its multilinear map to all tuples
from the current child bases. Add the resulting actual
values and retain a basis. The finite-dimensional iteration
stabilizes, and multilinearity and induction on terms show
that it gives exactly the desired spans. A basis term can
be recorded using pointers to child terms.

An exterior context at sort \(a\) is a well-typed term
with one hole of sort \(a\), root sort \(s\), and all other
branches closed. Since the hole occurs once, its effect
followed by one coordinate of \(\rho\) is a linear form on
\(T_a\). Let \(W_a\subseteq T_a^*\) be the span of these
forms, allowing the identity exterior context at the start
sort. Define
\[
                U_a=T_a/\operatorname{ann}_{T_a}(W_a),
        \qquad R_a=\{\text{images of }R_a^0\text{ in }U_a\}.       \tag{6}
\]
The duals \(W_a\) are computable by reverse span propagation.
Start with the coordinates of \(\rho\) at sort \(s\).
For a production and one chosen child slot, pull back
the current parent forms through that slot, fixing every
other slot to an actual term basis element of its
reachable span. This produces genuine exterior-context
forms and hence actual witness contexts can be retained.
Stop when the spaces stabilize. Conversely, an arbitrary
genuine exterior context decomposes along its unique hole
path, and replacing sibling values by their linear
expansions in the bases generates its form. Thus this is
exactly \(W_a\), not a larger synthetically defined dual.

Every production induces a well-defined multilinear map on
the quotients (6). For a change of just one child value by
a vector in its annihilator, test the parent difference
against any form of \(W_a\). When the other child values
are genuine representatives, the induced form at the changed
slot is a genuine exterior-context form, or a linear
combination of them if the parent form is a combination.
It therefore kills the change. Multilinearity extends this
to all other values in the reachable spans. Changing several
slots one at a time proves the assertion. In particular a
self-context (root and hole both of sort \(a\)) acts
linearly on \(U_a\), preserving \(R_a\). These actual
operators form a monoid \(M_a\), since contextual composition
is legal and the empty hole gives identity. A sort with
\(U_a=0\) presents no periodicity constraint. Testing
periodicity merely on the raw spaces \(V_a\), or merely
on one-step contexts, is not the criterion.

For a single-sorted formal tree series, (6) is the familiar
reachable syntactic or residual quotient. We give the typed
proof to retain genuine term and exterior-context witnesses;
no novelty is claimed for the syntactic quotient itself.

## 4. Finiteness is equivalent to periodicity

Suppose first that the output image is a finite set \(F\).
For each sort, choose a basis of \(W_a\) consisting of
genuine exterior-context coordinate forms. Each basis
coordinate evaluated on \(R_a\) lies in the corresponding
finite coordinate projection of \(F\). The joint basis
coordinates separate \(U_a\), so \(R_a\) is finite.
It spans \(U_a\) by construction. Since \(M_a\) acts
on this finite spanning set, two operators agreeing as maps
of that set are identical; \(M_a\) is finite and its
elements have eventually periodic powers.

Conversely assume that each \(M_a\) is periodic in this
elementwise sense. Let \(N\) be the number of sorts and take
\(d=\max(1,\max_a\dim U_a)\). Formula (1) is nondecreasing
in positive dimension, so it is a uniform upper bound for
the positive-dimensional sorts. For a desired genuine root
output choose a representative term of minimum node count.
If a root-to-leaf path has more than \(N(C(d)+1)\) nodes,
some sort \(a\) occurs at least \(C(d)+2\) times there.
These occurrences give \(C(d)+1\) actual nonempty
same-sort contexts between successive occurrences on that
path. Their effect on \(U_a\) is the ordered product of
their operators. Use Theorem B to preserve the product
while deleting some of these contexts (when \(U_a=0\)
one can delete them all). Glue the retained contexts in
their original order between the unchanged outer and inner
parts of the tree. Because all intermediate hole/root types
are \(a\), the resulting term is legal. It has the same
\(U_a\) value at the replaced occurrence, hence the same
root output; it has fewer nodes because each deleted
context contains at least one production node.
This contradicts minimality. Therefore every output has a
representative of root-to-leaf node depth at most
\[
                              N(C(d)+1).                          \tag{7}
\]
There are only finitely many terms of bounded depth in the
given finite ranked production alphabet. The output is finite.
This proves the criterion and the explicit cutoff.

For a matrix word grammar one can take Chomsky normal form.
Its terminal word length is at most the number of leaves
and is bounded by \(2^{N(C(d)+1)}\) for the representatives,
with \(N\) counting the normalized grammar variables.
The cutoff does not assume a fixed derivation rank or a
bound on the number of singular letters. It is a
conditional statement on finiteness of the **observed
image**, not a uniform bound on every possible finite
matrix-semigroup cardinality at fixed dimension.

## 5. The effective periodicity test and its witnesses

For \(d\ge1\) put
\[
 Q_d(T)=T^d\prod_{\substack{1\le n\le2d^2\\\varphi(n)\le d}}
                      \Phi_n(T),                                \tag{8}
\]
where \(\Phi_n\) is the \(n\)-th cyclotomic polynomial.
A rational square matrix of dimension at most \(d\)
has eventually periodic powers if and only if \(Q_d\)
annihilates it. In one direction, an equality of
positive powers gives a minimal polynomial dividing
\(T^j(T^k-1)\), so its nonzero irreducible factors are
distinct cyclotomic polynomials; the zero part has exponent
at most the dimension. If \(\Phi_n\) can be a factor,
\(\varphi(n)\le d\) and \(n\le2d^2\) by
\(\varphi(n)^2\ge n/2\). The latter inequality follows
prime-power by prime-power from
\(\varphi(p^a)^2/p^a=p^{a-2}(p-1)^2\), each factor at
least one except \(p^a=2\), where it is \(1/2\).
In the reverse direction the polynomial (8) divides
\(T^d(T^k-1)\) for the least common multiple \(k\) of the
listed orders, giving equal powers. Its degree is at most
\(d+2d^3\); it is not necessary to tensor-lift up to that
possibly much larger common period.

We can test \(Q_d(H)=0\) simultaneously for all genuine
self-context matrices at a given sort. Fix the hole sort
\(a\). Closed terms are evaluated as above. A term with one
hole whose root has sort \(b\) instead carries the map
\(H:U_a\to U_b\). A production with exactly one
contextual child acts on that child's map by substituting
it in the chosen slot and fixing genuine closed values in
the other slots. This operation is multilinear in the
child map and those sibling values. A hole alone is the
identity at sort \(a\). The finite sorted grammar with
closed sorts and these one-hole sorts generates exactly
the actual maps, with exactly one hole throughout a
contextual derivation. In particular no unproductive side
subtree is allowed.

To test entries of a polynomial in \(H\) of degree \(t\),
send a closed value \(v\) to
\(\bigoplus_{j=0}^t v^{\otimes j}\) and a context map \(H\)
to \(\bigoplus_{j=0}^t H^{\otimes j}\), with zeroth block
\(1\). At every production, the \(j\)-th output block is
obtained by the \(j\)-fold tensor of the same multilinear
operation, grouping equal child positions. Using only
the same \(j\)-th blocks of the child lifts defines a
multilinear operation on the direct sums. Consequently
the same finite span computation used in Section 3 gives
the span of the actual lifted maps with witness contexts.
Each entry polynomial is a linear functional on this
span, as every coordinate monomial is a tensor entry.
It vanishes universally precisely when it kills the
computed basis. Failure of a linear form gives an actual
counterexample context from the witness basis. Use
\(t=\deg Q_d\) and test the entries of \(Q_d(H)\).
Thus the criterion is decidable without guessing a finite
output alphabet or iterating an unbounded sequence of
candidate polynomial degrees.

For a failed test, choose an actual term value \(v\)
from a reachable basis and an actual exterior coordinate
form \(\ell\) from a \(W_a\)-basis such that
\(\ell Q_d(H)v\ne0\), possible since the two bases span
and separate \(U_a\). The rational sequence
\(z_j=\ell H^j v\) is one observed root coordinate from
the specified pumping family. It cannot have finite
image. To see this, Cayley–Hamilton gives it a linear
recurrence with leading coefficient one and order at
most \(d\). A recurrence taking values in a finite set
eventually repeats its tuple of consecutive states, hence
is eventually periodic. Its shift cyclic space has dimension
at most \(d\); on that space the shift then has eventually
periodic powers (its generator is annihilated by
\(T^h(T^k-1)\) for suitable \(h,k\)).
By (8) the shift would be annihilated by \(Q_d\), implying
\(\ell Q_d(H)v=0\) in its zeroth position. This proves
the claimed effective infinitude witness.

## 6. Computing the entire space of finite observers

The preceding algorithms can be made independent of the final
linear form. Use the original reachable spaces \(T_a\), without
passing to the kernels depending on a proposed readout.
Set \(d=\max(1,\max_a\dim T_a)\). If \(H:T_a\to T_a\) is an
actual self-context, \(E:T_a\to T_s\) is an actual exterior
context before applying an output form, and \(v\) is an actual
closed \(a\)-value, consider the defect
\[
                                E Q_d(H)v .
 \tag{9}
\]
Let \(D\subseteq T_s\) be the span of all these defects over
all sorts. The three choices in (9) are independent within that
sort: the two contexts and the term always compose legally.

This span is effective. Use the one-hole computation from
Section 5 on the raw reachable spaces to compute a genuine
basis of \(\operatorname{span}\{E\}\) and a genuine basis of
the span of the lifted self-context maps
\(\bigoplus_{j=0}^{\deg Q_d} H^{\otimes j}\).
Use the genuine reachable basis for \(v\). The map in (9)
is multilinear in these three slots after this lift:
\(Q_d(H)\) is a linear map of the lifted coordinates.
All products using these three bases are actual defects;
by multilinear expansion they span every defect.
No enumeration of candidate readout forms is needed.

For any \(\ell\in T_s^*\), a finite observed image implies
\(\ell(D)=0\): every actual rational scalar sequence
\(\ell E H^j v\) is finite-valued, so the shift argument in
Section 5 gives \(\ell E Q_d(H)v=0\). Conversely if
\(\ell(D)=0\), form the observable quotient for \(\ell\).
For each actual \(H\), its polynomial \(Q_d(H)\) has image
annihilated by every genuine outside form \(\ell E\).
It is therefore zero as an operator on that quotient.
By (8) all its self-contexts are periodic there, so the
image is finite by Theorem A. Thus the exact finite-observer
space is
\[
                                  D^\perp\subseteq T_s^*.
 \tag{10}
\]
In particular, if \(F\) denotes this space, the quotient
\(T_s/\operatorname{ann}(F)\) has finite **reachable** image:
its coordinates in a dual basis are individually finite
and there are finitely many coordinates. Apply the output
algorithm to that joint tuple to obtain its exact values
and an actual term representing each. The entire vector
space need not be finite, nor must every vector in it be
reachable. A prescribed degree bound is handled by first
lifting the closed representation by its finitely many
tensor powers. Degree-bounded coefficient polynomials give
linear forms on that lifted start space; taking the inverse
image of (10) by this linear coefficient map gives exactly
the desired subspace. This proves Theorem C.

## 7. Exact images, tree fibres and scalar closures

In the finite case, the whole image can be listed by
enumerating terms through (7). Alternatively compute all
reachable quotient values \(R_a\) by bottom-up saturation
of the induced production operations, storing actual
representatives. These sets are finite by the argument
in Section 4, so this process terminates when no more
states appear. Use these quotient values as finite
bottom-up states, with the induced production maps as
transitions. At the root accept precisely the states
producing the desired value. This recognizes the
fibre on typed production trees. For an ordinary
unrestricted weighted tree automaton there is one evaluation
sort and the resulting system is a deterministic bottom-up
automaton, with weight one on each transition and final
weight equal to the state's output (or viewed as a
finite-valued output label). This is a crisp-deterministic
weighted tree automaton. For a CFG word image the same
value states refine its nonterminals into finitely many
new ones; the fibre of a root value is therefore an
effectively given context-free language. In a general
nondeterministic typed grammar we do not claim that
different production trees describing the same unlabelled
tree must give the same output.

A supplied polynomial map of any finite-dimensional observed
tuple can be handled beforehand by the direct-sum tensor
construction on closed term values: its coordinates become
linear forms. This includes every rational scalar polynomial
of a context-free matrix product. Its ordinary affine
Zariski closure in \(\mathbb A^1\) is its explicit finite
image if finite, and all of \(\mathbb A^1\) otherwise.
Thus arbitrary singular matrices cause no obstruction to
computing **each scalar closure**. Similarly one can decide
whether the full ordinary closure of a vector-valued
observation is zero-dimensional (with the empty case separate)
and output that closure when finite. These facts do not
compute arbitrary positive-dimensional joint closures.

**Finite projective directions.** There is one useful joint affine
case in addition to finite images. Suppose that a finite collection
of rational lines through zero is given and contains the whole
observed vector set. Empty and singleton-zero cases are covered by
the finite-image test. Pick a nonzero rational generator \(v_j\)
for each distinct line \(j\). For every \(i\ne j\) choose a linear
form vanishing on line \(i\) but not on \(v_j\), and let \(g_j\)
be their product (an empty product is \(1\)). Choose a linear
form \(\ell_j\) with \(\ell_j(v_j)=1\). On other lines and at
zero both polynomials \(g_j\ell_j\) and \(g_j\ell_j^2\)
vanish. At \(t v_j\) with \(t\ne0\) they give respectively
\(g_j(v_j)t^k\) and \(g_j(v_j)t^{k+1}\), where \(k\) is the
number of lines. In particular their ratio gives \(t\).
The scalar-image decision on \(g_j\ell_j\) detects whether the
actual values on line \(j\) are infinite, since a nonconstant
univariate polynomial has finite fibres. If they are infinite
their affine Zariski closure is the whole line. Otherwise
the joint image of the two polynomials is finite, and listing
its values and taking the ratios recovers the exact nonzero
values on line \(j\). If every line is finite, the whole
output image is finite and can be listed directly, including
zero when present. If any line is infinite then zero is
already in its closure. This computes the ordinary closure
without an equality guard on the language. A supplied
finite-line promise can also be verified by the universal
polynomial-zero test, using a sum of squares of rational
linear equations per line and multiplying those sums.

For a CFG with only invertible or rank-at-most-one letter
matrices, the marked-erasure companion computes its
scalar-saturated cone. When that cone is at most
one-dimensional, its nonzero irreducible components are
rational lines: the cone contains the line generated by
each of its points, and a one-dimensional irreducible
component cannot properly contain one. Rationality follows
from dense original rational scalar multiples. Thus the
finite-line construction applies effectively in that
subclass. It makes no claim for a general conic family of
infinitely many directions.

All assertions also extend to explicitly given number
fields by restriction of scalars. Treat each coordinate
space as a rational space, and record the output in an
explicit rational basis of the field. Multilinearity is
preserved, and finiteness of the output tuple is unchanged.
For an infinite scalar image the ordinary closure is still
the whole affine line over the algebraic closure.
The characteristic-zero proof of (4) uses that a
nontrivial unipotent matrix cannot have finite order;
we assert no corresponding criterion for arbitrary rings
or positive characteristic.

## 8. Scope examples

Reachability alone is not the relevant notion of finite state:
with a leaf of value \((1,1)\), unary operator
\(\operatorname{diag}(-1,2)\) and readout the first coordinate,
the raw reachable vectors are infinite but the output image
is \(\{-1,1\}\). Its observable quotient is one-dimensional
and every context acts periodically. In the other direction,
the two elementary context operators
\[
  \begin{pmatrix}1&1\\0&-1\end{pmatrix},\qquad
  \begin{pmatrix}1&0\\0&-1\end{pmatrix}
\]
are involutions, but their product is a nontrivial unipotent.
With inner vector \((0,1)^T\) and first-coordinate readout,
that composed context produces all nonpositive integers by
iteration. It is essential to test the full self-context
language, not only its visibly periodic primitives.

Finiteness of a matrix monoid is not assumed in Theorem B.
For example the matrices
\[
                   R(a,b)=\begin{pmatrix}
                     1&b&0\\0&0&0\\a&ab&0
                   \end{pmatrix},\qquad a,b\in\mathbb Q ,
\]
together with the identity, form an infinite periodic
monoid. Their products obey
\(R(a,b)R(c,e)=R(a,e)\); both endpoints can matter.
This also illustrates why replacing the trace-quotient
cardinality bound by a bound on the full monoid would
be false.
