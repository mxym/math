# Erasing singular phases in context-free matrix observations

All matrices and input polynomials are rational. Zariski closures in this
article are ordinary geometric closures in affine space over
\(\overline{\mathbb Q}\), unless explicitly called linear. The linear hull
is the smallest finite union of rational linear subspaces containing the
set, with the empty union permitted. A tail is a tail in the number of
terminal letters, including the fixed markers.

A **marked phase language** is supplied by a context-free grammar and is
contained in
\[
 \Sigma_0^*\,\#_1\,\Sigma_1^*\,\#_2\cdots
 \#_k\,\Sigma_k^* ,
\]
where the phase alphabets are disjoint and the markers are distinct.
This shape can also be enforced by regular intersection. Phase \(i\)
has a matrix morphism \(\mu_i:\Sigma_i^*\to M_{d_i}(\mathbb Q)\).
A subset \(J\) of the phases is visible. All letter matrices in visible
phases must be invertible; the hidden phase matrices are arbitrary.
For \(w=w_0\#_1\cdots\#_kw_k\), put \(X_i(w)=\mu_i(w_i)\).
A guard is a supplied Zariski-open condition on the **whole** matrix
tuple \((X_0,\ldots,X_k)\). In particular, it can depend on hidden and
visible entries together.

**Theorem A (marked erasure with an open guard).** One can compute
the ordinary Zariski closure of
\[
 \left\{(X_i(w))_{i\in J}: w\in L,\quad
       (X_0(w),\ldots,X_k(w))\text{ satisfies the guard}\right\}.
 \tag{1}
\]
The same is true of the intersection of the closures obtained by
restricting to words of length at least \(b\), for every \(b\). Any
supplied polynomial map of the visible tuple can be applied before
taking either closure. The number of markers is finite and given
with the instance; no fixed-parameter or runtime claim is made.

**Theorem B (rank-one singular letters).** Let \(L\) be an arbitrary
context-free language and let \(\mu\) assign to each letter a square
matrix that is invertible or has rank at most one. One can compute
\[
 C(L)=\overline{\{\lambda\mu(w):\lambda\in\mathbb Q^\times,\ w\in L\}}^Z,
 \qquad
 C_\infty(L)=\bigcap_{b\ge0} C(L\cap\Sigma^{\ge b}).
 \tag{2}
\]
Consequently the full and cofinal linear hulls, and all homogeneous
polynomial identities, are computable. This includes arbitrary
\(2\)-by-\(2\) rational letter matrices. For arbitrary \(d\)-by-\(d\)
rational letter matrices with \(d\ge2\), it also computes these
objects for the cofactor matrix of \(\mu(w)\), regardless of the ranks
of the original letters. More generally it applies to the \(r\)-th
compound matrix when all noninvertible letters have rank at most \(r\).
This is not an algorithm for the ordinary affine closure of arbitrary
rank-one-singular products without scalar saturation.

**Theorem C (uniform cofinal cutoff, all ranks).** For every rational
matrix morphism and arbitrary CFG, the sequence of ordinary affine
Zariski closures of its length tails is eventually constant at an
explicitly computable cutoff. This statement does not compute the full
ordinary closure for arbitrary singular matrices. It makes cofinal
computation reduce to full computation on a regular length restriction.

The main algorithm uses finitely many marked parse-tree spines; the
branching subtrees that carry singular, hidden phases are replaced by
finitely many actual test words chosen by tensor linear algebra. The
replacement preserves, for each visible tuple, existence of a word
with a nonzero guard. The full matrix tuples are not preserved.
The stable-factor theorem of Ait El Manssour et al. supplies the
cofinal argument and is not reproved here.

## 1. Effective operations used in the proof

For a matrix morphism with a CFG selector, the linear span of the
actual products can be computed over \(\mathbb Q\), even when the
matrices are singular. Put the grammar in binary form and keep one
basis per variable. Terminal and empty productions give the initial
samples. For a binary rule \(A\to BC\), include every product of a
current basis element for \(B\) and one for \(C\), then keep an
independent subset of the old and new samples. Unit rules, if any,
give inclusions. Every sample is the matrix of an actual derived
word. The process stops when the spaces stabilize, since every
strict increase raises the total dimension. The resulting closed
system contains every genuine matrix by induction on the parse tree;
the other inclusion holds throughout. Keeping the word with each
basis member, possibly by pointers to its child words, gives
actual representatives, not formal linear combinations.

In particular, for \(t\ge0\) and a morphism \(\nu\), one can compute
such a basis for the lifted morphism
\[
 T_t(\nu(a))=\bigoplus_{j=0}^{t}\nu(a)^{\otimes j}.
 \tag{3}
\]
The zero-th block is \(1\), and the lift is multiplicative. Every
polynomial of degree at most \(t\) in the entries of \(\nu(w)\) is a
linear function of entries of the lift. This also yields a universal
polynomial-zero test on a CFG, with witnesses, for each fixed supplied
polynomial. It makes no claim of a uniform degree bound on the ideal
of all such tests.

We use an effective ordinary closure for arbitrary CFG images with
invertible rational letters, from the companion method. For
completeness, its essential steps are as follows. For a start
variable \(A\), the terminal pairs \(u,v\) of contexts \(A\Rightarrow^*
uAv\) form a context monoid. Their one-hole context language is
context-free after adjoining \(A\to\#\) and intersecting with a
regular one-marker language; distinct tags can record the two sides.
The invertible operators \(X\mapsto\mu(u)X\mu(v)\) form a matrix
submonoid, whose closure inside the general linear group is a group.
Indeed, if \(x\) is in that closed submonoid \(H\), the closed chain
\(H\supset xH\supset x^2H\supset\cdots\) stabilizes. Translating back
gives \(H=xH\), hence \(x^{-1}\in H\). Close a finite sample of
context operators as a finitely generated rational matrix group.
Test all one-hole contexts against equations for that subgroup by the
tensor test above: the operator is \(\mu(v)^T\otimes\mu(u)\), the
two tagged side products are read from separate diagonal blocks,
and equations for the group in inverse-determinant coordinates can
be cleared on the invertible locus. Add a witnessed counterexample
context whenever the test fails. Nosan et al., Theorem 11, bounds
strict chains of rationally generated algebraic groups in that
dimension, so this procedure halts at exactly the entire contextual
closure. Finally, choose a deepest \(A\) in a parse: the subtree
below it starts with an \(A\)-rule whose remaining children use
the grammar with \(A\) deleted. This is the earlier
Bertoni–Choffrut–D'Alessandro Proposition 20 and Benso et al.
Propositions 8–9 decomposition. It reduces the ordinary closure
of the \(A\)-language to the closure of the polynomial action of
the contextual group on a finite union of seed products. Thus
recursive calls strictly decrease the number of variables.
The empty-language case gives the empty closure. This short
recall uses the effective finite group algorithm, not ordinary
Noetherianity as an ascending-chain assertion.

We also need regular paths with **independent constructible menus
of matrices on edges**, not just a fixed matrix per edge. A path may
choose one matrix from each menu, independently on every traversal.
The ordinary closure of all products from a designated source to a
designated terminal is effective. Eliminate the finite states to
get a regular expression. Union, concatenation and star are
evaluated on algebraic closures: use finite union, take the
closure of the polynomial product image, and use the
constructible-generator matrix-semigroup closure algorithm of
Hrushovski–Ouaknine–Pouly–Worrell (LICS 2018, Theorem 16) for star,
adjoining the identity. This theorem allows singular generators.
Nothing here assumes the underlying constructible menus themselves
form a finite alphabet of actual matrices.

The justification for using only closures at each stage is that
Cartesian products of Zariski-dense subsets are dense in the
corresponding product, as is seen by fixing all but one argument of
a vanishing polynomial. Under a polynomial map the image of a dense
set is dense in the image. For star apply this fact separately
to each finite number of factors and then take the closure of the
union. This also proves that replacing an edge's actual menu by its
known closure leaves the final path closure unchanged. Polynomial
image closures are taken by elimination on graph equations; images
need not be closed. A constructible restriction \(f\ne0\) can be
represented using one auxiliary coordinate with \(zf=1\).

## 2. Exact erasure at a fixed visible observation

It suffices to treat a principal open guard \(f(X_0,\ldots,X_k)\ne0\).
The complement of a common zero locus of finitely many polynomials
is a finite union of such opens, and the closure of a finite union
is the union of the individual closures. For each hidden phase \(i\)
choose \(t_i\) at least the degree of \(f\) in the entries of \(X_i\)
(take \(0\) if that phase is absent from the polynomial). Term by
term \(f\) can be written as a function
\[
 F\big((X_j)_{j\in J},\, (T_{t_i}(X_i))_{i\notin J}\big)
 \tag{4}
\]
that is separately linear in the lifted block variables of each
hidden phase. In a monomial, use the matrix entry of the tensor
power corresponding to the list of entry factors from that phase;
if there are none, use the degree-zero entry. Coefficients are
polynomials in the visible blocks. This gives an honest extension to
all lifted block matrices, including their linear combinations.

Intersect the grammar with the DFA for the marked shape. In a
binary grammar the resulting variables can be typed
\([A,i,j]\): their yields carry the DFA from phase \(i\) to phase \(j\).
A binary production with middle state \(m\) has children typed
\(i\to m\) and \(m\to j\). A pure variable (type \(i\to i\))
generates letters only in phase \(i\). A terminal marker advances
the state once. This familiar product construction uses distinct
alphabet tags; it does not filter words by the algebraic guard.
One may start from Chomsky normal form and ignore the exceptional
empty start yield for \(k\ge1\). Every pure subtree occurs wholly
within a single phase interval of the word.

Fix any actual derivation tree. Call a node active if it has a
marker among its descendant terminal leaves, and call a pure
subtree attached directly to an active node an off-spine subtree.
When \(k\ge1\), the active nodes form a connected rooted tree and
the maximal pure subtrees are precisely these off-spine subtrees.
For each hidden pure variable precompute actual representative
words whose matrices (3) form a basis for that variable's lifted
image span. At every off-spine subtree with such a variable,
permit only one of these finitely many representatives.

We claim that the possible **visible tuples with the open guard**
are exactly the same before and after this replacement. The
restricted set is a subset of the original, because representatives
are actual words of the indicated pure variable and may be
substituted at that occurrence. For the converse fix a witnessing
tree of the original grammar and hold all its visible subtrees and
active productions fixed. Within each hidden phase, the lifted
matrix in (4) is the ordered product of the lifted matrices of
that phase's pure subtrees (or the identity if there are none).
Thus the value of \(f\) is a multilinear function of the separately
indexed hidden off-spine slots. Expand each of the original lifted
values in the chosen basis. A nonzero total implies that at least
one term of this finite expansion is nonzero. For that term, use
the corresponding genuine representative word in each slot.
These choices leave the visible words unchanged. Context-free
substitution at different occurrences is independent, even when
two labels are the same variable; they have no shared
derivation obligation. Consequently the modified tree is legal
and still has a nonzero value of \(f\). This proves the claim
without attempting to approximate the guard by a finite language,
and without falsely interchanging a zero test and a span.

## 3. The finite marked skeleton

In the active tree there are exactly \(k\) terminal marker leaves
and, after ignoring unary chains, exactly \(k-1\) binary forks.
Suppress the chains of active nodes with one active child. The
remaining finite ordered tree, augmented by an initial spine from
the root if necessary, is drawn from finitely many shapes with
at most \(2k-1\) spines. Fix the active types at the endpoints of
all spines, the production at every fork, and the marker production
at every leaf. These data form a finite collection of panels. An
empty path is permitted when its endpoint types match. Unproductive
panels simply contribute an empty set.

On a spine the allowed edges are the actual binary grammar
productions having exactly one active child. The variables, with
their DFA endpoint types, are finite states. A unary active-tree
edge has one pure sibling, on its indicated left or right side.
Let \(D=\sum_{i=0}^k d_i\). Use block matrices of size \(D\) to
store the raw phase products: a symbol of phase \(i\) acts in
block \(i\) and as identity elsewhere; a marker acts as identity.
For a pure visible sibling, the menu of its raw block products
has computable ordinary closure by the invertible observer
algorithm of Section 1. For a hidden sibling, the menu is the
finite set of raw matrices of the selected actual representative
words. The tensor lift was used only to choose those words, and
need not be stored in the spine products.

Encode an edge by the sandwich \((U,V)\), with the sibling
menu in \(U\) and \(V=I\) for a left sibling, or \(U=I\) and the
menu in \(V\) for a right sibling. The outer-to-inner product is
\[
 (U,V)(U',V')=(UU',V'V);
\]
hence use the ordinary matrix representation
\(\operatorname{diag}(U,V^T)\). This reversal on the right is
necessary: it accounts for the order of suffix siblings in the
word when the spine is followed upward. By the constructible
regular-path procedure, compute the closure of the products
of these paired menus for every spine in the panel. The empty
spine gives \((I,I)\). At a fork concatenate the two child
yields by multiplication of their phase blocks; at a marker
leaf use the identity. Above each fork or marker apply the
specified sandwich. These are polynomial maps of the separate
spine products.

Every parse of the restricted grammar occurs in some panel.
Conversely, any selected genuine paths and sibling words in a
panel glue to a genuine parse: every spine finishes at the
specified endpoint type, every fork uses its specified production,
and all DFA interval endpoints agree. Finite panels fix the
synchronization, not independent marginal observations of each
phase. With the panel fixed the remaining choices are indeed
independent across the spines and pure siblings. Thus the
polynomial-image closure of the product of spine closures is
exactly the ordinary closure of the actual **joint raw tuple**
from that panel. Taking the finite union gives an effective
closed set \(Z\), the closure of the restricted joint raw tuple.

For an open \(U\) and any dense subset \(S\) of \(Z\),
\(S\cap U\) is dense in \(Z\cap U\) in its relative topology.
So intersect \(Z\) with \(f\ne0\), then project to the visible
phase blocks and take the closure. By Section 2 this is exactly
(1). If \(k=0\) and the lone phase is visible, use the invertible
closure and the same open restriction. If the lone phase is
hidden, the output is empty or a single point indexed by the
empty tuple; the tensor zero test suffices to decide which.
This proves the full part of Theorem A. The same computation
with a polynomial map after the projection proves its
observation-map assertion.

## 4. Uniform cofinal stabilization

Here an auxiliary alphabet can be any finite list of rational
matrices: there is no admissible-rank assumption. We recall the
part of the matrix factorization theorem needed from Ait El
Manssour, Naraghi, Shirmohammadi and Worrell, arXiv:2507.09373v2,
Propositions 3 and 4(i). Put
\[
 \eta(D)=2^{D(D+3)}+1.
\]
Any sequence of exactly \(\eta(D)\) matrices of size \(D\) has a
nonempty consecutive subsequence whose product \(h\) is stable:
\(\operatorname{rank}(h)=\operatorname{rank}(h^2)\).
Indeed give the sequence positions distinct alphabet labels,
give each label weight \(1\), and apply Proposition 4(i) to that
word. Equivalently a factorization tree of their bounded height
must have a nonbinary node when there are more than \(2^{D(D+3)}\)
leaves. The stable-powers mechanism is also in their Lemma 10.

To see the particular consequence needed, a stable \(h\) gives a
direct sum of its image and kernel. In a suitable basis it is
\(\operatorname{diag}(g,0)\), with \(g\) invertible (rank zero is
allowed). For \(n\ge1\), \(h^n=\operatorname{diag}(g^n,0)\).
The closure of the nonnegative powers of \(g\) in a general linear
group is a closed subgroup by the chain argument in Section 1,
and translating the powers preserves that group. In particular
every tail of positive powers has closure containing \(g\).
Inserting the zero block and conjugating are polynomial
operations, so the affine Zariski closure of every positive-power
tail of \(h\) contains \(h\) itself. This assertion need not hold
for an unstable \(h\), e.g. a nonzero square-zero matrix.

Now let the letter matrices of the CFG have size \(d\). Use
Chomsky normal form with \(N\ge1\) variables, all nonstart
subtrees having nonempty terminal yield. Put \(D=2d\) and take
\(B_0=2^{N\eta(D)}\). A parse tree of a word of length at least
\(B_0\) has a root-to-leaf path with at least \(N\eta(D)+1\)
nonterminal nodes, since a binary tree whose paths have at most
\(h\) such nodes has at most \(2^{h-1}\) terminal leaves. Some
variable \(A\) occurs at least \(\eta(D)+1\) times on that path.
Use \(\eta(D)\) adjacent same-\(A\) contexts between those
occurrences, following the path from outside to inside. Each
step from one occurrence to the next contains a binary
production, so contributes a nonempty terminal yield in its
two side words combined. Encode the sequence of contexts as
\(D\)-by-\(D\) matrices \(\operatorname{diag}(U,V^T)\) in their
nested order. The cited result gives a nonempty consecutive
block of these contexts with stable product \(h\).
The corresponding composed segment is a legal \(A\)-context
in the original tree, with positive combined side length.

Replace this context segment by \(n\) nested copies for any
\(n\ge1\). The resulting terminal word remains in the grammar
and its length tends to infinity. Its observed matrix is a
polynomial function of \(h^n\), inserting the fixed inner
matrix between the two blocks and multiplying by the fixed
external prefix and suffix. At \(n=1\) it is the original
word's matrix. The stable-powers argument proves that this
original observation lies in every ordinary length-tail
closure. Thus all words of length at least \(B_0\) already
belong to the cofinal closure, and the tail closures are equal
for every \(b\ge B_0\). This proves Theorem C. Using a
\(d^2\)-dimensional operator on vectorized matrices instead of
paired blocks is also possible.

For Theorem A apply Theorem C to the raw block morphism on
all phases and markers of the original marked language,
before any representative replacement or guard restriction.
The combined matrix size is \(\sum_i d_i\), so the cutoff is
explicit even for singular hidden phases. On every length-tail
the closure of actual tuples satisfying the open guard and
then observed is obtained by restricting the raw tail closure
to the open and taking the polynomial projection closure.
Since the raw closures stabilize, these guarded closures
stabilize as well. The full marked-erasure procedure on the
original grammar intersected with the regular condition
\(|w|\ge B_0\) therefore computes the cofinal answer. No
factorization theorem for the projected or filtered language
itself is required; in general that language need not be
context-free. This completes Theorem A.

## 5. Rank-one endpoints, cones and cofactors

Partition the given words into those with no singular letter,
exactly one singular letter, or at least two singular letters.
These are regular conditions. For the first panel use the
ordinary invertible theorem, then take scalar multiples and
their closure. For the one-singular-letter panel, fix the
letter \(a\) of rank one and tag the two visible invertible
phases before and after it. Use Theorem A with one marker and
the guard identically true, then apply \( (A,B)\mapsto A\mu(a)B\).
A rank-zero letter contributes only the zero matrix.

For the remaining panels fix the types \(a,b\) of the first
and the last singular letters. The two occurrences are
distinct, although their types may agree. Words in that panel
are \(u a x b v\) with \(u,v\) containing only invertible
letters and \(x\) arbitrary. This is enforced by regular
tagging and inverse erasure, so the tagged language is
context-free. If either selected singular matrix has rank
zero the whole panel contributes only zero. Otherwise choose
rational decompositions
\(\mu(a)=p_a q_a^T\), \(\mu(b)=p_b q_b^T\) with all four
vectors nonzero, for example using a nonzero pivot in each
rank-one matrix. Then
\[
 \mu(u a x b v)=
     \big(q_a^T\mu(x)p_b\big)
       \big(\mu(u)p_a q_b^T\mu(v)\big).                 \tag{5}
\]
The phase \(x\) is hidden. Its single polynomial guard is
\(q_a^T X p_b\ne0\); the visible endpoints are invertible.
Theorem A gives the ordinary closure of the normalized
directions \(Y=\mu(u)p_a q_b^T\mu(v)\) on exactly those
nonzero products, by a polynomial map of the two visible
blocks. Because the scalar in (5) is a nonzero rational for
these words, \(\mathbb Q^\times\mu(u a x b v)=
\mathbb Q^\times Y\). The direction \(Y\) is never zero before
closure, because the endpoints are invertible.

The closure after taking scalar multiples is computed by
applying the multiplication map on \(\mathbb A^1\) times the
computed direction closure, and taking the image closure;
\(\mathbb Q^\times\) is dense in \(\mathbb A^1\). Include the
singleton zero whenever the original language is nonempty,
which is decidable. This either accounts for zero-only
outputs or adds a point already in the cone closure of a
nonzero output. For an empty language return the empty set.
A word with a zero letter, or with a zero middle guard,
is never counted as a nonzero direction. There is no need to
decide the existence of a zero product in a panel already
having a nonzero product.

For cofinal computation apply Theorem C to the original
matrix morphism, then the scalar multiplication image closure.
The latter operation and taking the linear hull do not change
the established common cutoff. Equivalently run the full
algorithm on the regular length restriction at the cutoff.
A finite language can have full cone \(\{0\}\) but empty
cofinal cone; one must not add zero unconditionally to the
empty tail language.

Every homogeneous polynomial vanishing on the observed
matrices vanishes on the cone, and conversely. More generally
a polynomial vanishes on the cone if and only if each of its
homogeneous parts vanishes on the original observations,
by testing all nonzero rational scalars. Thus a defining ideal
for this cone computes all homogeneous identities. For the
linear hull, take the linear span of each geometric
irreducible component of the computed ordinary cone.
Any finite cover by linear spaces contains the cone and
must contain each irreducible component in one of its spaces.
Conversely their spans cover it. These spans are rational:
after discarding its intersections with other components,
each component has a dense set of rational points from the
scalar-multiple sample, and a finite basis of its span can be
chosen from these points. Effective geometric decomposition
and computing the linear equations vanishing on each component
give the claimed answer.

Finally the \(r\)-th compound representation
\(\wedge^r\) is multiplicative, and
\(\operatorname{rank}(\wedge^r A)=
\binom{\operatorname{rank}(A)}{r}\), with zero when the upper
entry is smaller than \(r\). Thus rank at most \(r\) becomes
rank at most one, and invertible letters stay invertible.
For \(r=d-1\), every singular letter has rank at most \(r\);
the compound entries are precisely the cofactors up to the
fixed sign and index identification from the chosen exterior
basis. Apply the same algorithm to the compound letter
morphism. For \(d=2\) the original assumption is automatic
with \(r=1\), without applying any coordinate change.
This proves Theorem B and its cofactor assertion.

## 6. Scope controls

Here is a useful rational example of exact synchronization.
Let \(P\) be the matrix with \(P_{11}=1\) and all other entries
zero. Put
\(a=\begin{pmatrix}1&0\\1&1\end{pmatrix}\),
\(b=a^T\), and
\(x=\begin{pmatrix}0&1\\1&0\end{pmatrix}\).
Use letter \(p\) with value \(P\), and the union of the two
context-free panels
\[
 a^i p\,x^{2j}p\,b^i,\qquad
 a^i p\,x^{2j+1}p\,b^{i+1}\qquad(i,j\ge0).
\]
The even panel gives the matrix with rows \((1,i)\) and
\((i,i^2)\). The odd panel gives zero. Before the guard, the
odd directions have upper-right minus lower-left entry
equal to \(1\); simply keeping all directions would create
spurious non-symmetric outputs. The true cone is
\(\left\{\begin{pmatrix}s&t\\t&u\end{pmatrix}:su=t^2\right\}\):
the values of \(i\) are Zariski dense in the affine line;
scalar multiples cover the \(s\ne0\) chart densely and the
remaining line \(s=t=0\) lies in its closure. Its linear hull
is the three-dimensional symmetric space. Increasing \(j\)
shows the same cone cofinally.

Closed equality guards cannot replace the open hypothesis in
Theorem A. For Post's correspondence problem on two letters
encode a string \(w\) by \((3^{|w|},c(w))\), where \(c(w)\)
is the base-three value using digits \(1,2\) from
least to most significant in written order. The invertible
matrix
\(\begin{pmatrix}3^{|w|}&c(w)\\0&1\end{pmatrix}\)
is multiplicative under concatenation and recovers the string.
For tile \(i\) use the diagonal pair of the two tile-string
matrices, in a single hidden phase whose tile language is all
nonempty words. The visible phases may be empty, separated by
two fixed markers. Equality of the two hidden blocks is
a closed polynomial guard. Existence of a kept word is exactly
the original correspondence decision problem, which is
undecidable. This argument does not address the unrestricted
ordinary or linear closure problem without equality guards.

Finally scalar erasure in (5) is real loss of information.
With \(\mu(p)=P\), \(\mu(x)=2I\), the words \(p x^j p\) have
actual matrices \(2^jP\), whereas words \(p y^j p\) with
\(\mu(y)=I\) have the single matrix \(P\). Both have the same
saturated cone. The marked method computes directions, not
the ordinary affine closure of the radial coefficients.
