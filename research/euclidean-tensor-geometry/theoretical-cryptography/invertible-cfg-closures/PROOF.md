# Closing arbitrary context-free images of invertible matrices

Let \(G\) be an arbitrary context-free grammar over a finite alphabet \(\Sigma\).
A matrix morphism \(\mu\) is defined by its letter matrices, with multiplication
in the written order. A tail here means all words of length at least \(b\),
not merely derivations having many steps. Write \(L_{\ge b}=\{w\in L:|w|\ge b\}\).

**Theorem A.** Given \(G\) and invertible \(d\)-by-\(d\) matrices over an
explicit number field \(F\), one can compute defining equations for the
Zariski closure of \(\mu(L(G))\) in affine matrix space over
\(\overline{\mathbb Q}\). One can also compute its cofinal closure
\[
             \bigcap_{b\ge0}\overline{\mu(L(G)_{\ge b})}^{\,Z}.
\]
Both computations also give the corresponding linear Zariski hull
(the smallest finite union of \(F\)-linear subspaces containing the
observed points, or the intersection of these hulls over the tails).
Affine observation maps, or finite tuples of polynomial observation maps
for the ordinary topology, can be applied effectively. No bound on grammar
index, derivation dimension, number of nonterminals on a branch, or length
of the accepted words is imposed.

**Theorem B.** If the given matrices are orthogonal over a real number
field (or unitary with algebraic entries in an explicit embedding), both
the full Euclidean closure and the intersection of the Euclidean tail
closures admit effectively computable semialgebraic descriptions. For a
nonempty full closure the supremum and infimum of any supplied real
polynomial observation with algebraic coefficients are computable real
algebraic numbers. Intersection with any supplied open semialgebraic
condition is decidable, both for some accepted word and for accepted
words of arbitrarily large length. In particular, for the rational
measure-once quantum automata of Benso–D'Alessandro–Papi, the strict
cutpoint intersection problem with an arbitrary context-free language
is **decidable**, answering their Section 7 [beta] affirmatively. This
does not cover non-strict cutpoints or measure-many automata.

**Theorem C.** The ordinary and linear conclusions of Theorem A also
hold in the following two settings allowing singular letters:

1. A fixed finite upper bound on the number of singular letters in
   every admitted word is supplied with the instance.
2. A finite coordinate block decomposition is supplied. For each
   letter, each source block maps either to zero or *onto a single*
   target block, so that the dimension of an individual surviving
   block path is nonincreasing. Different source blocks may merge.
   There need be no bound on the number of singular letters in a word.

These are computability statements, not polynomial-time bounds.
We do not settle the unrestricted problem for arbitrary singular
letters, in either topology. The bounded-derivation-rank theorem for
linear hulls in the previous paper is not an ingredient: the new
method concerns invertibility of contextual actions instead.

## 1. The one-hole language, and the exact seed decomposition

Fix a grammar \(G\) on alphabet \(\Sigma\) and a start nonterminal \(S\).
For each \(S\)-context put
\[
 {\cal C}_S=\{(u,v)\in\Sigma^*\times\Sigma^*: S\Rightarrow^* uSv\}.
\]
The displayed derivation must leave exactly the shown nonterminal;
all side subtrees are fully derived. Its product is
\((u,v)(u',v')=(uu',v'v)\); the empty context is the identity.
Let \(E_S\) be the language of yields of the \(S\)-rooted trees having
no strict descendant labeled \(S\). Then
\[
                     L_S=\{u w v:(u,v)\in{\cal C}_S,\ w\in E_S\}.       \tag{1}
\]
Indeed, choose an occurrence of \(S\) of maximal depth in any derivation
tree. Its subtree has no further \(S\), and replacing it by a hole
yields the contextual derivation. Conversely substitute any seed
tree into any context. No choice of simultaneous normal forms or
uniqueness of the chosen deepest node is needed. This is the earlier
decomposition of Bertoni–Choffrut–D'Alessandro (2014, Proposition 20)
and Benso–D'Alessandro–Papi (2025, Proposition 8); its effective use beyond their supplied
grammar classes is the task here.

Delete \(S\) and all productions mentioning it to obtain \(G^{-S}\).
Each production \(S\to\alpha\) with no \(S\) in \(\alpha\) gives one
seed product: substitute the independent \(G^{-S}\)-languages for the
nonterminal occurrences in \(\alpha\) and keep all explicit terminals
in order. The seed language is the finite union of these products;
\(\alpha=\varepsilon\) gives the singleton empty word. In particular
every recursive call to compute a child language uses a grammar with
strictly fewer nonterminals. We do not call the algorithm on an
artificial start symbol that restores the old nonterminal count.

The context code \(u\#v\) is an effective context-free language:
add the single production \(S\to\#\), and intersect with the regular
language containing exactly one separator. Any such parse uses this
production once and removing it displays the original hole. To tag
all symbols to the left and right, take the inverse image by erasure
of the two tags, then intersect with
\(\Sigma_{\mathrm L}^*\#\Sigma_{\mathrm R}^*\).
Both operations are effective. This construction uses ordinary CFGs;
it does not require computing language intersections between two CFGs.
Nontrivial context length means \(|u|+|v|>0\), and existence of a
positive-length context is decidable by regular restriction and CFG
emptiness.

## 2. Polynomial containment for a matrix image

We will use the following effective recognition subroutine. Let
\(A_a\) be explicitly given square matrices over \(\mathbb Q\), let
\(K\) be a context-free language of words on their alphabet, and let
\(f_1,\ldots,f_t\) be polynomials in entries of a matrix. One can test
whether every \(A_w\), \(w\in K\), satisfies every equation \(f_i=0\),
and if not return a product from an actual counterexample word.

For a polynomial of total degree at most \(k\), the matrix
\[
                     B_w=\bigoplus_{j=0}^k A_w^{\otimes j}                 \tag{2}
\]
linearizes its evaluation. Indeed each coordinate monomial is an
entry of a tensor power; the degree-zero entry is one. Use the
morphism \(B_a=\bigoplus_j A_a^{\otimes j}\). It suffices to compute
the linear span of \(\{B_w:w\in K\}\), and test the indicated linear
forms on that span. For completeness, work with a binary grammar,
using products for binary rules, inclusion for unit rules, and
\(I\) for empty productions. Start each variable with the span of its
constant/terminal yields. Repeatedly add products of basis elements
from the two child variables, along with any unit-rule contributions.
The ascending collection stabilizes after finitely many dimension
increases, and the least fixed collection is the actual family of
spans: every basis product is in the correct span, while induction
on derivation heights gives the other inclusion. At each step pick
a basis of actual newly produced and old vectors, not arbitrary
linear combinations. Each basis element then carries an actual
word, recordable as a straight-line word grammar. A failure of a
linear form on the final span occurs on some basis element and returns
the promised counterexample. One may re-evaluate the original
matrix morphism on that word by its compressed product. This uses
only effective rational arithmetic, with no time bound in terms of
a succinct polynomial representation.

For the context problem use operation
\[
                       X\longmapsto\mu(u)\,X\,\mu(v)
                  \quad\text{with matrix }M(u,v)=\mu(v)^T\otimes\mu(u)
                                                                        \tag{3}
\]
(column-vectorization). This respects contextual composition, not
ordinary concatenation of two separator words. To apply (2), encode
a tagged left letter by a block diagonal matrix
\(\operatorname{diag}(\mu(a),I_d,\det(\mu(a))^{-d})\)
and a tagged right letter by
\(\operatorname{diag}(I_d,\mu(a),\det(\mu(a))^{-d})\).
The separator is identity. A tagged product has two \(d\)-dimensional
blocks \(U,V\), with unmodified right word order, and a scalar
\(s=\det(U)^{-d}\det(V)^{-d}\).
From it the pair \((V^T\otimes U,s)\) is obtained by a polynomial
map; it represents (3) in the standard affine model of
\(\mathrm{GL}_{d^2}\) with \(s\det(M)=1\), since
\(\det(V^T\otimes U)=\det(U)^d\det(V)^d\).
Thus testing all context operators against equations for a closed
subgroup in this model is exactly the preceding polynomial
containment test after a finite polynomial substitution. This
keeps the inverse-determinant coordinate explicit and does not
replace the group by a possibly singular affine closure.

## 3. The effective contextual group

For now all given matrices are rational. The actual context
operators (3) form a submonoid \(C_S\) of \(\mathrm{GL}_{d^2}(\mathbb Q)\).
Its Zariski closure \(H_S\) in \(\mathrm{GL}_{d^2}\) is a group.
For clarity, closure is a submonoid by density and multiplication.
If \(x\in H_S\), then
\[
                  H_S\supseteq xH_S\supseteq x^2H_S\supseteq\cdots
\]
are closed sets in the group variety. The descending chain stabilizes;
left translation backwards yields \(H_S=xH_S\). The identity is
in \(H_S\), so \(x^{-1}\in H_S\).

The following loop **computes** \(H_S\), not merely successively
more constraints on it.

1. Start with the finite sample consisting of the identity.
   Compute the Zariski closure \(J\) of the group generated by
   this sample using the finitely generated matrix-group algorithm
   of Derksen–Jeandel–Koiran (or Nosan et al.).
2. Test whether \(J\)'s defining polynomial equations vanish on
   all context operators, by Sections 1–2. If so, return \(J\).
3. Otherwise add one witnessed context operator outside \(J\)
   and repeat.

Every iterate is inside \(H_S\) and every iteration of step 3
strictly increases the closed group. The rationally generated
ascending-chain bound of Nosan–Pouly–Schmitz–Shirmohammadi–Worrell
(2022 v4 PDF, Section 6, Theorem 11) guarantees that only finitely many
strict increases occur at this fixed matrix dimension. At termination
the closed group contains all actual contexts, hence is exactly
\(H_S\). In particular a finite subset of context operators always
topologically generates \(H_S\); it need not generate \(C_S\) as a
discrete group or monoid. Merely enumerating contexts until two adjacent
closures happen to agree would not give a stopping rule. Step 2
is what certifies agreement with *all* contexts.

This simultaneously proves effectivity for any monoid contained in
rational invertible matrices whose generator-image containment in
a supplied algebraic subset is decidable and which can supply an
actual witness outside it. The grammar and the two tagged positions
are the concrete finite-dimensional certificate enabling it here.

## 4. Assembling ordinary and linear closures

All ordinary algebraic operations below are over
\(\overline{\mathbb Q}\). Independent sets dense in their respective
Zariski closures are dense jointly in their product: if a polynomial
vanishes on the original Cartesian product, fix one coordinate at
a time and extend its vanishing by density. For a polynomial map
\(g\), the closure of the image of a dense subset is the closure of
the image of the whole set, by continuity. The latter closure is
computed by elimination on the equations for the graph of \(g\).
We take closures of images, not an unsupported claim that the
images are already algebraic closed. Equivalently, the elimination
variety is the closure of the projection of the graph.

Induct on the number of nonterminals. By Section 1 and the preceding
algebraic operations compute \(Y=\overline{\mu(E_S)}^Z\) through
\(G^{-S}\). By Section 3 compute \(H=H_S\). From (1) and density obtain
the exact ordinary Zariski closure
\[
                    \overline{\{h(X):h\in H,\ X\in Y\}}^{\,Z}.          \tag{4}
\]
The action is just the affine polynomial map reading (3) as an
operator on vectorized matrix entries, so it is covered by elimination.
The case of no valid seed productions is empty. Terminal-only
productions, even \(\varepsilon\), need no recursive call.

For the linear hull, decompose the computed algebraic set
\(X=\overline{\mu(L)}^Z\) into its finitely many geometric irreducible
components \(X_i\) using effective algebraic decomposition. Replace
each nonempty \(X_i\) by its linear span. The union of these spans
is the linear hull: any finite union of linear subspaces containing
\(\mu(L)\) also contains \(X\); an irreducible \(X_i\) inside it
lies entirely in a single member of the union. The reverse containment
as an admissible cover is immediate. Each \(X_i\) has a dense set of
points from the observed \(\mu(L)\): first avoid all other components,
a nonempty relatively open and dense part of \(X_i\), then use density
in \(X\). Thus its span is defined over the original coefficient
field, even though the decomposition was performed geometrically.
It is computable by the linear equations in its vanishing ideal,
or by taking an exact basis of the linear functions that vanish
identically on it. The empty set gives an empty union and not a
single extraneous zero vector.

Over an explicitly given number field \(F\), replace
\(M_d(F)\) by its rational restriction of scalars
\(M_d(F)\hookrightarrow M_{d[F:\mathbb Q]}(\mathbb Q)\), acting on \(F^d\).
An invertible matrix stays invertible under this embedding. After
extension to \(\overline{\mathbb Q}\), this representation is linearly
equivalent to a block diagonal representation with one copy of
\(M_d\) for each embedding of \(F\); take the fixed copy specifying
the input embedding by a computable algebraic linear map.
Apply the rational closure theorem, then the polynomial-image
operation to that projection. The preceding argument with dense
\(F\)-points gives \(F\)-linear spans. Equivalently Section 3 could
use the fixed-number-field chain bound directly. No ordering of
algebraic embeddings is assumed for an ordinary Zariski closure.

## 5. Exact Euclidean closures and the open cutpoint

If every letter is orthogonal, every context operator is
orthogonal in the Frobenius inner product. Denote the algebraic
closure of the context monoid over the algebraic coefficient field
by \(H\). In the rational case Section 3 directly computes \(H\).
In the number-field case one explicit alternative is to apply
Theorem A, already proved, to the tagged block-diagonal morphism
of Section 2, then apply its polynomial map into coordinates
\((M,s)\). The latter image stays in the closed determinant
graph \(s\det(M)=1\), so ordinary elimination computes the same
contextual group in its affine model. In the original real embedding
\(H(\mathbb R)\) is exactly the Euclidean closure of the context
monoid. Indeed the Euclidean closure of a monoid of orthogonal
matrices is a compact subgroup and is the real zero set of the
polynomials vanishing on it, by the classical compact orthogonal
group algebraicity theorem (Benso–D'Alessandro–Papi, Theorem 3).
One can also see the separation directly: a continuous
right-\(K\)-invariant function on the ambient orthogonal group
can separate its closed subgroup \(K\) from any different right coset,
for example the Frobenius distance to \(K\). Approximate it
uniformly by coordinate polynomials on the compact group and
average such an approximation under right multiplication by \(K\).
The average is still a polynomial and right-\(K\)-invariant;
subtracting its value at identity gives a polynomial zero
on \(K\) and nonzero at the selected outside point.
Equations with algebraic coefficients suffice here: the matrices
have entries in one fixed real number field, and for every degree
the space of polynomials vanishing on them is the kernel of the
evaluation linear equations over that field. There is a finite basis
of those equations in each finite-dimensional coefficient space,
so extending scalars yields the real kernel. Points of the computed
algebraic \(H\) in this real embedding are exactly that simultaneous
real zero set. Using field restriction for computation thus does not
require compactness in the *other* real embeddings.

Redo (1), but use Euclidean closures inside the compact orthogonal
model. Multiplication and contextual action are continuous, and
the image of each finite product of compact closures is compact,
hence closed. Each step in the seed recursion is an effective
semialgebraic product, image, or finite union. Formula (4) in this
case is the **actual image** of \(H(\mathbb R)\) and the Euclidean
seed closure under action. This yields exact semialgebraic formulas,
using real quantifier elimination with exact algebraic coefficients.
For unitary matrices with algebraic entries use their faithful
realification: entries are real algebraic and the real matrices are
orthogonal. Project back to the appropriate real and imaginary
blocks by an exact linear map. The phrase "Euclidean closure" uses
the stipulated embedding, not a union over conjugate embeddings.

Given an open semialgebraic condition, it meets the actual observations
if and only if it meets their Euclidean closure, by density and
openness. Emptiness of this intersection is decidable by elimination.
For a polynomial \(f\) and a nonempty compact image closure, its range
is a compact semialgebraic set over the real algebraic numbers.
Its extremal values are isolated by the same effective theory.
These are suprema and infima of actual observed values; they need
not be attained by any observed word.

Apply this to \(f(X)=\|sXP\|_2^2\) for the rational
measure-once automaton \((s,\mu,P,\lambda)\). The condition is
strict \(f>\lambda\) in the squared acceptance convention; if the
threshold is given for the norm itself, replace it by its square
when nonnegative (a negative threshold is automatic). This is
exactly the intersection question of Benso–D'Alessandro–Papi,
Eq. (1), Proposition 7 and Section 7 [beta], for every CFG. The
prior authors already proved semialgebraicity without effectivity
in general. The group certification in Section 3 supplies the
missing effectiveness. Non-strict tests cannot be transferred by
openness; at an unattained endpoint they can change their truth
value. The previous non-strict undecidability already covers the
case \(L=\Sigma^*\).

The use of Euclidean recursion, rather than taking the real points
of the ordinary Zariski closure of the whole \(L\)-image, is essential:
let \(a\) be the rational plane rotation about the third axis with
cosine \(3/5\) and sine \(4/5\). Its trace in the plane is \(6/5\),
not an algebraic integer, so it is not of finite order (a root of
unity plus its inverse would be an algebraic integer). Its nonnegative
powers are dense in the circle group \(K\) of rotations about that
axis. Let \(b\) be a rotation about the first axis with cosine \(4/5\)
and sine \(3/5\), and take the regular language \(a^* b a^* B a^*\)
with \(B=b^{-1}\). Its Euclidean closure is \(K b K b^{-1}K\).
For a product in it the \((3,3)\) entry is
\[
                      \frac{16}{25}+\frac9{25}\cos\theta
                          \in[7/25,1].
\]
Conversely the left and right \(K\)-rotations act transitively on
the set of rotations of each fixed \((3,3)\) entry in \((-1,1)\):
align the images of the third basis vector, then the remaining
difference fixes that vector. Thus the Euclidean closure contains
a nonempty open subset of the connected real analytic manifold
\(\mathrm{SO}_3(\mathbb R)\) but excludes all rotations with
\((3,3)=0\). Any real polynomial vanishing on the open subset
vanishes on the whole connected analytic manifold. With \(s=e_3^T\)
and \(P=\operatorname{diag}(1,1,0)\), the actual squared observation
is at most \(576/625\), whereas real points of the ordinary Zariski
closure attain \(1\). A strict cut at \(19/20\) distinguishes them.

## 6. Computing cofinal closures, rather than only full closures

The same computable length cutoff works for ordinary and compact
closures. Normalize the grammar to Chomsky normal form with
\(N\ge1\) nonterminals, allowing an exceptional start production
for the empty word with that start symbol absent from right-hand
sides. Put \(b_0=2^N\). For a derivation of a word of length at
least \(b_0\), some root-to-leaf path has a repeated nonterminal:
otherwise it contains at most \(N\) nonterminal nodes and the tree
has at most \(2^{N-1}\) terminal leaves. The path between the two
occurrences has at least one binary production, whose sibling
has a nonempty yield. Thus the repeated node has a context
\(A\Rightarrow^* u A v\) with \(|u|+|v|>0\), even if \(A\)
is a proper internal node. Write the original word as
\(p u t v q\) and pump to \(p u^j t v^j q\), \(j\ge1\).
Every one of these words is in \(L\), and their lengths tend
to infinity.

Let \(h\) denote the invertible operator in (3) for this context.
In the ordinary group variety the closure of its nonnegative
powers is a group by the descending-chain argument of Section 3.
The powers with \(j\ge j_0\) have the same closure, since they
are a translate by \(h^{j_0}\). So for every \(j_0\) the closure
contains the operator \(h\) that occurred in the original word.
For orthogonal matrices it holds also in the compact Euclidean
topology: the closure of the power monoid is a compact subgroup,
and the same translation argument applies. Applying these powers
to the fixed \(\mu(t)\) and multiplying by the fixed exterior
\(\mu(p),\mu(q)\) gives
\(\mu(p u t v q)\) in every tail closure, by continuity.
Therefore
\[
                   \mathcal T(L)=\overline{\mu(L_{\ge b_0})},
                  \qquad
            \overline{\mu(L_{\ge b})}=\mathcal T(L)\quad(b\ge b_0).
\]
This is an effective formula: \(L_{\ge b_0}\) is a computable
intersection with a regular length condition, and Sections 4–5
apply. In the ordinary topology taking component spans yields
the cofinal linear hull as well, since the ordinary tails already
stabilize at the displayed cutoff. No bound on the alphabet,
matrix entries, or number of branches appears in this cutoff
other than the normalization's \(N\).

For arbitrary decreasing compact sets, arbitrarily long witnesses
for an open test may approach its boundary and not meet the
intersection of their tail closures. Here the **eventual
constancy** just proved excludes that failure. An open condition
meets the computed cofinal Euclidean closure exactly when it
has actual witnesses at arbitrarily large accepted word lengths.
In particular it suffices to test the regular-filtered language
with lengths at least \(b_0\). This does not assert the same for
non-strict tests, nor that individual observations attained at
large length occur identically at unbounded lengths.

## 7. Two singular-letter extensions and one obstruction

**Bounded number of singular letters.** Fix a sequence of at most the
supplied bound of singular letters. Write every word with this sequence
as \(w_0 a_1 w_1\cdots a_k w_k\), where the \(w_i\) consist of invertible
letters. A finite automaton verifies that sequence and labels ordinary
letters by their current block \(i\). The tagged language is context-free
by a regular intersection with an inverse alphabet map. Replace its
ordinary labels by the indicated single factor in
\((\mathrm{GL}_d)^{k+1}\), represented block diagonally, and its marked
singular letters by identity. Theorem A computes the full and cofinal
closure of their tuples of products. Word length has been preserved
by tagging, including the labels now interpreted as identity. Apply
the polynomial map inserting the fixed singular matrices between
the tuple factors, and take the union over the finitely many sequences.
For cofinal closures the use of polynomial images commutes with the
intersection because the algebraic tail-closure sequences stabilize.
This proof works purely with the supplied bound, with no dimension or
algorithmic efficiency guarantee. The promised bound can itself be checked by intersecting with
the regular set having too many singular letters. In fact boundedness
can also be detected from the grammar: erase all invertible letters and
map each singular letter to one unary symbol. The resulting CFL is
finite exactly in the bounded case, and its largest length can then be
computed by enumeration with a witness test for larger lengths.

**Dimension-nonincreasing single-target blocks.** Use row-vector
composition, and let the given block dimensions be \(d_i\).
For each input block a finite-state tracker follows the unique
block path, recording the dead state if a letter kills it. A surviving
path has at most \(d_i-1\) strict dimension drops. Between drops
there are only invertible square maps between same-dimensional
blocks, under the coordinate bases supplied. There are finitely many
descriptors of an entire word: for each initial block, mark dead or
fix its final target and the ordered list of the specific labelled
rectangular block maps at the strict drops (there are finitely many
letter maps and a numeric bound on list length).
Run the finite-state tracker to verify a descriptor on a labelled
version of the input word. Each individual letter can carry the
tuple of stage labels for all surviving tracks, and the regular
checker verifies its matrix block, state transition and drop
indices. Projecting off tags recovers exactly the words in the panel;
taking its inverse image and regular intersection with the given
CFG yields a CFG in the tagged alphabet.

Use one diagonal GL factor for each successive equal-dimension
stretch of every surviving track. A tagged letter acts by the
indicated square map in each active stretch and identity in all
other factors; strict drops are kept in the descriptor and not
multiplied in their square factors. The invertible result computes
the closure of this whole synchronized tuple, without claiming
independence between tracks. Reinsert each fixed drop block between
its two stretches. The reconstructed full matrix is polynomial
in the tuple, with zeros in the dead inputs and no other nonzero
blocks besides each fixed final target. Distinct inputs merging
to one target give entries in separate source rows and do not
create competing paths for any one source. Again the tag preserves
length. Ordinary elimination, finite unions and the stabilized
cofinal sequences give Theorem C.

**Why a rank-only direct ACC substitution fails.** The rational
matrices \(E_a=\begin{pmatrix}1&a\\0&0\end{pmatrix}\) have constant
rank one, are individually idempotent, and satisfy \(E_aE_b=E_b\).
The Zariski closures of the semigroups generated by
\(E_0,\ldots,E_m\) strictly increase, as do the linear, finite-union
closures (their spans are distinct lines). This can occur even
inside a regular word language: the image of
\((p u^*)^*\) under \(p=E_0\), \(u=\begin{pmatrix}1&1\\0&1\end{pmatrix}\)
is the identity and all \(E_{j}\), \(j\ge0\). Their ordinary affine
closure includes the full line through the \(E_j\) as an affine
family, while no finite sample gives it by multiplication.
The same example is the contextual operator monoid of
\(S\to p A S\mid\varepsilon,\ A\to u A\mid\varepsilon\) when
contexts act by left multiplication. Thus even a context group
analogue with fixed stable rank and arbitrary finitely sampled
singular operators would be false. This is a limitation of the
method, not an undecidability result for the unrestricted linear
or ordinary Zariski hull problems.
