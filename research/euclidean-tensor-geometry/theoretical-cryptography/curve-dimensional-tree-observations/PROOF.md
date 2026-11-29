# Curve-dimensional closures of rational tree observations

A finite sorted multilinear tree grammar has finitely many sorts \(a\)
with finite-dimensional rational spaces \(V_a\). A production with
ordered child sorts \(a_1,\dots,a_r\) and result sort \(a\) evaluates
by a specified multilinear map \(\prod_i V_{a_i}\to V_a\).
A nullary production has a fixed rational value. A term is an actual
finite production tree, with separate choices for its separate child
occurrences. Fix a start sort \(s\) and a rational polynomial
observation \(\rho:V_s\to\mathbb Q^m\). Write \(S\) for the set of
outputs of actual closed start terms. All affine closures and all
irreducible components below are geometric: work over
\(k=\overline{\mathbb Q}\), and put \(X=\overline S\subseteq\mathbb A_k^m\).
The empty set is permitted.

**Theorem A (ordinary closure in dimension at most one).** On the
promise \(\dim X\leq 1\) (including \(S=\varnothing\)), one can
compute the full vanishing ideal over \(\mathbb Q\), not just the
relations of any fixed degree. In fact one can compute finitely many
genuine single-context pumps and finitely many actual exceptional
output points whose closures together equal \(X\). The same algorithm
works relative to an explicitly given rational algebraic set
\(Y_0\subseteq X\) if every irreducible component of \(X\) not
contained in \(Y_0\) has dimension at most one. On inputs outside the
promise, the basic algorithm never returns a wrong closure but need
not terminate.

**Theorem B (geometric and arithmetic classification).** In any
dimension, each one-dimensional irreducible component \(C\) of \(X\)
is an irreducible component of the closure of a single genuine pump.
It is defined over \(\mathbb Q\), is \(\mathbb Q\)-rational, and its
geometric affine normalization is \(\mathbb A^1\) or
\(\mathbb G_m\). More precisely its rational affine normalization is
\(\mathbb P^1_{\mathbb Q}\) with either one rational point or one
reduced pair of geometric points removed. In the second case the
pair can be split or quadratic conjugate. Every geometric isolated
point of \(X\) is an actual rational output.

Conversely, a reduced affine algebraic set of dimension at most one
is realizable as such an \(X\) if all its isolated points are
rational and each of its geometric curve components is defined over
\(\mathbb Q\), has a nonsingular rational point, and has geometric
affine normalization \(\mathbb A^1\) or \(\mathbb G_m\).
The realization can be taken to be a regular language of rational
matrix products with one common rational linear readout.

**Theorem C (arbitrarily long terms).** Under the promise of
Theorem A without a relative starting set, one can compute the
intersection of the closures of outputs of all size tails, where
size is the number of nodes of a production term. It contains
exactly all the curve components together with those isolated points
whose actual fibres have unbounded size. The latter are effectively
decidable one by one. For a context-free language of matrix products
the same statements hold with word length in place of tree size.

In the context-free case reduce the grammar to Chomsky normal form
and use matrix multiplication for binary productions, the specified
matrix for a terminal, and the identity for the empty word.
The observation can simply consist of all matrix entries. In
particular the alphabet matrices in Theorem A may be singular of
arbitrary ranks and the grammar need not be regular, one-counter
or linear. The promise concerns the **dimension of the result**,
not the matrix sizes, ranks or derivation structure. Neither the
algorithm nor the structural conclusion asserts arbitrary
higher-dimensional closure computation, dimension-promise
recognition, or any polynomial running-time bound.

## 1. The finite-output subroutine and closed-set masks

We use the finite-image theorem for rational multilinear tree
observations from the pinned companion [P]. Its needed interface
is this: for a supplied linear observation of a rational sorted
multilinear tree grammar, decide finiteness of the output set; in
the finite case list the actual output values and give regular tree
recognizers of their fibres; in the infinite case return one actual
self-context, one actual closed value of its hole sort, and one
actual exterior to the start sort such that iterating the self-context
gives infinitely many values of an observed coordinate. A self-context
means a production tree with one hole, of the same sort as the
root, with all other off-path branches filled by fixed genuine
closed terms. The infinite witness is nonempty as a context,
otherwise the sequence would be constant. Our use of [P] is its
full sorted, multilinear theorem, rather than a finite-monoid
algorithm for a freely generated product language.

The interface handles polynomial observations: if the largest
required degree is \(D\), replace every sorted value \(v\) by
\((v^{\otimes j})_{0\leq j\leq D}\), with \(v^{\otimes0}=1\).
In the \(j\)-th summand a production uses its \(j\)-fold tensor map,
regrouping child coordinates; the zeroth summand is the product
of the children's zeroth coordinates. These formulas give
multilinear operations on the enlarged spaces, and genuine terms
evaluate to exactly the desired lift. The observation becomes
linear there. A returned context and its branches are still actual
production trees of the original grammar. In particular, for masks
below we can use its **original** rational linear action on the
hole-sort space, not an arbitrary element of a span of actions.

For a rational polynomial \(g\) on the ambient output coordinates
use the polynomial observation
\[
                  \Phi_g(x)=(g(x),g(x)x_1,\dots,g(x)x_m).       \tag{1}
\]
All points with \(g(x)=0\) map to zero. On \(g(x)\ne0\) the inverse
on the image is given by dividing the last \(m\) coordinates by
the first. Thus the exact image of (1) is finite if and only if
\(S\cap\{g\ne0\}\) is finite. In the finite case the subroutine lists
this set exactly by applying the indicated division to nonzero
first coordinates. In the infinite case a witness for the enlarged
observation gives infinitely many distinct original outputs with
\(g(x)\ne0\) along that **one** pump. We never use an equality
guard to filter the grammar. The observation is polynomial on all
points, and the division is applied only to individual listed
values with nonzero first coordinate.

In particular, for any rational closed set
\(Y=V(g_1,\dots,g_h)\) we can either compute all of the finite
residual \(S\setminus Y\), or return a genuine pump with infinitely
many distinct outputs in \(S\setminus Y\). Run the test for (1)
separately for the \(g_i\) and take the union of the finite
reconstructions if none is infinite. For \(Y=\varnothing\) one may
use \(g_1=1\); the empty equation list describes the entire
ambient affine space and has empty residual.

## 2. Computing one pump, including singular prefixes

A witness gives an actual closed value \(v\) of sort \(a\), a
linear map \(H:V_a\to V_a\) of an actual self-context, and a
linear map \(E:V_a\to V_s\) of an actual exterior context. These
maps are linear by multilinearity with all other slots fixed.
The original outputs of the pump are exactly
\[
                           x_j=\rho(EH^jv),\qquad j\ge0.        \tag{2}
\]
Every term used in (2) is legal. These computations use the
actual grammar and do not introduce new possible values.

Take \(d\ge\max(1,\dim_{\mathbb Q}V_a)\). The stabilized Fitting
decomposition of \(H\) is
\[
               V_a=\ker H^d\oplus {\rm im}\,H^d,\qquad
               G=H|_{{\rm im}\,H^d}\in{\rm GL}({\rm im}\,H^d).
                                                                    \tag{3}
\]
This decomposition follows since both the ascending chain of
kernels and the descending chain of images stabilize by \(d\).
The intersection is zero by \(\ker H^{2d}=\ker H^d\), so dimension
gives the direct sum. Both spaces, the restricted matrix \(G\) and
\(w=H^d v\) are computable by rational linear algebra. If the stable
image is zero, (2) is constant from step \(d\). Otherwise compute
the algebraic group \(\mathcal G\) that is the closure of
\(\langle G\rangle\) in \({\rm GL}\), by the standard
Derksen--Jeandel--Koiran algorithm [D], Sections 3.3--3.4,
or [N], Theorem 1. In [N] the
ambient affine coordinates include the inverse determinant, with
equation \(u\det A=1\). No invertibility is presumed for \(H\)
itself.

For completeness, the nonnegative powers of \(G\) have the same
closure \(\mathcal G\) as all integral powers, and discarding any
further finite number of powers does not change it. If \(B\)
is the closure inside \({\rm GL}\) of the nonnegative powers,
translation by \(G\) is an automorphism and gives a descending
chain \(B\supseteq GB\supseteq G^2B\supseteq\cdots\). The
Noetherian descending chain condition on closed sets and translation
back give \(GB=B\). Since \(1\in B\), the chain equality implies
that all negative powers also belong to \(B\), hence \(B=\mathcal G\).
It also gives unchanged closure for the tails.

The closure \(Z\) of (2) is the union of the actual \(d\) prefix
points and the closure of the image of \(\mathcal G\) under
\[
                           A\longmapsto \rho(EAw).              \tag{4}
\]
Here \(Aw\) is viewed back in the original hole-sort space.
The equality follows from density of nonnegative powers and
continuity of (4); the image itself need not be closed. Compute
the latter closure by elimination on the graph of (4) in
determinant-inverse coordinates. Gröbner elimination over
\(\mathbb Q\), the ideal operations for the finite union, and
rational radical computation if needed produce the rational
vanishing ideal. These operations are set-theoretic over \(k\);
taking a rational ideal and extending scalars preserves the
elimination description. In particular \(Z\subseteq X\). Dropping
a finite prefix from (2) keeps each positive-dimensional irreducible
component of \(Z\), but can remove isolated points. Keeping the
prefix in (3) is compulsory for full closure.

## 3. Recovering all the curves and the finite remainder

Initialize \(Y=\varnothing\), or \(Y=Y_0\) for the relative form.
Always keep rational equations for the current \(Y\subseteq X\).
Run the residual procedure of Section 1. If the residual is
finite, return \(Y\cup(S\setminus Y)\). This is exactly \(X\):
it is closed, contains \(S\), and is contained in \(X\).
If the residual is infinite, compute its witness pump closure
\(Z\) by Section 2 and replace \(Y\) by \(Y\cup Z\). All data in this
step are effective over \(\mathbb Q\).

In the infinite step there is a single \(g_i\) such that the pump
produces infinitely many distinct outputs where \(g_i\ne0\).
Some positive-dimensional irreducible component \(W\) of \(Z\)
therefore is not contained in \(Y\). Otherwise only the finitely
many zero-dimensional components of \(Z\) could contribute
outside \(Y\). Since \(Z\subseteq X\), the irreducible \(W\) is
contained in one irreducible component \(C\) of \(X\).
It is not in a component already contained in \(Y\), and thus under
the promise \(\dim C\le1\). A proper closed subset of an
irreducible affine curve is finite, so \(W=C\). Each infinite step
strictly increases the number of full irreducible components of
\(X\) already in \(Y\). There are finitely many. This is a count
of components of the unknown true closure, not an ascending-chain
claim for arbitrary closed sets. In particular once no such
infinite step remains, the algorithm terminates with the exact
finite residual, which includes any remaining isolated points.
This proves Theorem A. Without the promise the case returning
an answer is still exact; the component-count argument for
termination no longer applies.

For a structural claim even when \(X\) has higher-dimensional
components, fix a one-dimensional irreducible component \(C\) of
\(X\). Let \(Z'\) be the union of all other components. Since
\(C\not\subset Z'\), choose \(g\in I(Z')\) not vanishing
identically on \(C\). It can be chosen rational: every geometric
component of \(X\) is defined over \(\mathbb Q\). To see this, remove
all other components from \(X\); the remaining nonempty relatively
open subset of \(C\) contains an actual rational output by density.
A Galois automorphism fixes that output and permutes the
irreducible components of \(X\), so must fix this unique component
containing the output. The ideal of the component is Galois
stable and hence has rational defining equations. One elementary
way to see descent is to intersect the ideal with each finite
degree space; its reduced row-echelon basis in the monomial
coordinates is unique, so all entries are fixed by Galois and
rational. A finite degree suffices for generators.

The set \(S\cap\{g\ne0\}\) is infinite: it is dense in
\(X\cap\{g\ne0\}=C\cap\{g\ne0\}\), a nonempty open part of a
curve. Choose an infinite pump using this mask. A positive-dimensional
component of its closure meeting \(g\ne0\) is contained in \(C\):
its nonempty intersection with this principal open is dense in
it and contained in \(C\). Such a component must equal \(C\).
This proves the single-pump assertion of Theorem B. It is an
existence argument when no equations for the other components
are known; it is not an algorithm to find all isolated curve
components of an arbitrary higher-dimensional output closure.
A zero-dimensional component is a relatively open singleton in
\(X\), so it is an actual rational output.

## 4. The geometry of a pump curve

We give a precise structural reason for the two possible normalized
affine curves. Over \(k\), the irreducible components of
\(\mathcal G\) in Section 2 are isomorphic as varieties to
\[
                             \mathbb G_m^r\times\mathbb A^\epsilon,
                         \qquad \epsilon\in\{0,1\}.              \tag{5}
\]
Here \(\epsilon=0\) for a semisimple \(G\) and is \(1\) otherwise.
The assertion concerns an invertible **cyclic** group, not an
arbitrary matrix semigroup. The cyclic decomposition is classical; see [D], Section 3.3.
We recall an elementary proof so that
the form of the affine ring in (5) is explicit.

Put \(G\) in Jordan form and write \(G=S\exp N\), where \(S\) is
the block-diagonal matrix of the nonzero eigenvalue scalars on
each block and \(N=\log(S^{-1}G)\) is nilpotent. Each log or
exponential is the finite usual polynomial on the indicated
nilpotent. Both parts commute. Let \(b\) be the number of Jordan
blocks and let \(z\in\mathbb G_m^b\) act as independent scalar
multiplication on the blocks. The map
\((z,t)\mapsto{\rm diag}(z)\exp(tN)\), omitting \(t\) if \(N=0\),
identifies the parameter space with a closed subset of
\({\rm GL}\). Indeed first require block-diagonal upper-triangular
form with each diagonal constant on its block. In \({\rm GL}\)
these block diagonals are units, and their inverses are regular
functions there. The diagonal entries recover the \(z\)'s;
if \(N\ne0\) a first superdiagonal entry in a nontrivial Jordan
block, divided by its diagonal entry and by the corresponding
nonzero entry of \(N\), recovers \(t\). The other entries are
then specified by finite regular polynomial identities.

Write \(s=(s_1,\ldots,s_b)\) for the eigenvalue scalars.
The parameter points of \(G^j\) are \((s^j,j)\) when the additive
coordinate is present. Set \(R=\{u\in\mathbb Z^b:s^u=1\}\).
Given a Laurent polynomial in \(z\) and a polynomial in \(t\),
its evaluation along these points is a finite sum of terms
\(P_\lambda(j)\lambda^j\), grouping Laurent monomials with the
same value \(\lambda=s^u\). For pairwise distinct nonzero
\(\lambda\) such functions with nonzero polynomials are linearly
independent on \(j\ge0\). In fact the shift operator \(D\) on
sequences has the property that \(D-\lambda\) lowers the polynomial
degree in a term with frequency \(\lambda\), whereas it preserves
degree with nonzero leading coefficient at a different frequency.
For any chosen frequency, a product of sufficiently many
\(D-\mu\) for the other frequencies kills all the other terms
while leaving a nonzero polynomial at the chosen one. A nonzero
polynomial cannot vanish at every nonnegative integer. It follows
that the defining ideal in the parameter space is generated by
the Laurent relations \(z^u-1\), \(u\in R\), and imposes no
condition on \(t\). The same argument with constant polynomials
covers \(N=0\). The resulting torus-coordinate ring is the group
algebra \(k[\mathbb Z^b/R]\). Smith form of the finitely generated
abelian group and factorization of its finite-order components
over \(k\) split this ring as a finite product of Laurent rings.
This proves (5).

Compute the pump curve by taking (4), then closing its image,
and adjoining finitely many prefix points. Because a finite union
of closed sets is closed, any irreducible curve component of the
pump closure is the closure of the image of one of the components
(5) under (4). The closure of the image of each such irreducible
component is irreducible; a maximal component of their union that
has dimension one cannot come from a prefix point. Thus there
exists a dominant regular map from the source in (5) to the
affine curve \(C\).

The source is rational, so \(C\) is geometrically rational by
Lüroth's theorem [L]. More explicitly, take a nonconstant function of
\(C\) and its pullback under this dominant map. The function field
of (5) is a purely transcendental field. On its affine coordinate
chart, at least one variable occurs nontrivially in the pullback;
choose constants for the others so that the resulting rational
function in that variable is still nonconstant. This is possible
over the infinite field \(k\), by preserving one nonzero coefficient
of the derivative numerator and the denominator. The resulting
rational map from a line to \(C\) is nonconstant, hence dominant.
The function field inclusion into \(k(t)\) is exactly the setting
of Lüroth's theorem.

The regular map (5) to \(C\) lifts to a dominant regular map to
the affine normalization \(\widetilde C\). Write \(R_{\rm src}\) for the coordinate ring of the source.
The injection \(k[C]\hookrightarrow R_{\rm src}\) induces an
inclusion of fraction fields. An element of the integral closure
of \(k[C]\) in \(k(C)\) is integral over \(k[C]\), hence over
\(R_{\rm src}\) under this map. Since \(R_{\rm src}\) is a
normal Laurent polynomial ring, that element maps into it. This produces the
required lift without passing to a rational map with poles.

The smooth projective completion of \(\widetilde C\) is
\(\mathbb P^1_k\). The complement is a finite nonempty set:
the normalization is an affine curve, and the full projective
line is not affine. If the complement had three distinct points,
choose the projective coordinate \(u\) sending those to \(0,1,\infty\).
Both \(u\) and \(1-u\) are units on \(\widetilde C\), and the
dominant lift pulls them back to units \(f,1-f\) in the Laurent
polynomial ring of (5), with \(f\) nonconstant. The only units of
that ring are a nonzero constant times one Laurent monomial in
its torus variables: degrees in ordinary polynomial variables are
additive, and a linear functional separating the finite Laurent
exponent supports sees additivity of the maximal and minimal
exponents under multiplication. This excludes a product equal to
one if either Laurent support has positive width. But one minus a
nonconstant Laurent monomial has two distinct terms, so is not
a unit. The contradiction proves that there are only one or two
punctures. This restriction is stronger than geometric
rationality. For example the rational affine curve
\(xy=1,\ (x-1)z=1\), with normalization
\(\mathbb P^1\setminus\{0,1,\infty\}\), is excluded as a
one-dimensional component, even in mixed dimensions.

There is also arithmetic information. The actual rational points
are dense in the relatively open part of \(C\) disjoint from all
other components, and can therefore be chosen in the smooth
locus. Such a point lifts unchanged to the rational normalization.
Its smooth projective completion over \(\mathbb Q\) becomes
\(\mathbb P^1\) over \(k\) (normalization and smooth models of
curves are compatible with extension here, in characteristic
zero). It is thus a geometrically integral smooth genus-zero
curve with a rational point. The usual characterization of the
projective line, for example [S], Proposition 53.10.4 applied to
the degree-one divisor of that point, identifies it with
\(\mathbb P^1_{\mathbb Q}\). The missing geometric points are
Galois-stable and their number is at most two, which proves the
arithmetic assertion. A conjugate pair need not split over
\(\mathbb Q\); the affine curve \(x^2-2y^2=1\) already illustrates it.

## 5. Converse and a common linear readout

Let \(C\) be one of the allowed curve components over \(\mathbb Q\).
The assumptions and the preceding genus-zero argument identify
its normalization with an open subset of \(\mathbb P^1_{\mathbb Q}\).
The coordinates of its normalization map to the given affine
embedding of \(C\) are regular functions on that subset. We
realize a dense sequence of rational values of these coordinate
functions by a fixed rational linear dynamical system
\[
                              L T^n v,\qquad n\ge0.             \tag{6}
\]

* With one rational puncture choose a rational coordinate \(t\)
  in which it is infinity. The coordinate functions are
  polynomials in \(t\). Take \(t=n\), store
  \((1,n,\ldots,n^D)\) for sufficiently large \(D\), and update
  these coordinates by the binomial shift \(n\mapsto n+1\).
  Evaluation of the finitely many coordinate polynomials is linear.
* With two rational punctures send them to \(0,\infty\). The
  coordinate functions are Laurent polynomials in \(z\).
  Set \(z=2^n\); store the finitely many needed \(z^e\), including
  negative or zero exponents if present. Their update matrix is
  diagonal with rational entries \(2^e\).
* With two quadratic conjugate punctures let \(K=\mathbb Q(\sqrt D)\)
  be their quadratic field, with conjugation \(\sigma\). Choose
  a point \(P_0\) rational on the normalized affine curve and
  choose \(z\) over \(K\) sending the first puncture to zero,
  the second to infinity, and \(P_0\) to one. Then
  \(\sigma(z)=z^{-1}\), by these three values. A rational
  coordinate function has Laurent expansion
  \(p(z)=\sum_e a_e z^e\) with
  \(\sigma(a_e)=a_{-e}\). Choose \(\alpha\in K^\times\) of norm
  one and infinite order. For instance the infinitely many
  distinct elements \((r+\sqrt D)/(r-\sqrt D)\) with rational \(r\)
  contain one, since a quadratic number field has only finitely
  many roots of unity. Choose \(z=\alpha^n\).
  Now \(\sigma(p(\alpha^n))=p(\alpha^n)\), so these outputs are
  rational. For each needed exponent \(e\), store \(\alpha^{ne}\)
  in a two-dimensional rational copy of \(K\), initialized at
  \(1\), with update multiplication by \(\alpha^e\).
  The coordinate readout is the rational linear map
  \(\tfrac12{\rm Tr}_{K/\mathbb Q}(\sum_e a_e\,w_e)\) of the
  stored values \(w_e\); it equals the rational exact evaluation.

In each case the parameters give infinitely many points of the
normalization, which are dense in that irreducible curve. Their
images are dense in \(C\) under the normalization map.
This realizes the curve in the sense of closure, not in the
sense of equality of the rational point sets. Each rational
isolated point needs just a single constant term, and an empty
algebraic set is realized by the empty language.

For the simultaneous regular matrix realization, take the direct
sum \(V\) of the finitely many auxiliary blocks from (6) and one
extra one-dimensional slot with basis vector \(e_*\). For component
\(j\), use a letter \(A_j\) acting by \(T_j\) on its own block and
by the identity elsewhere. Use a distinct seed letter with matrix
\(B_j=v_j e_*^{\,*}\), where \(v_j\) is inserted on its own block
and \(e_*^{\,*}\) is the extra coordinate form. Take the word
language \(\bigcup_j a_j^* b_j\). The \(e_*\)-column of the word
matrix \(A_j^n B_j\) is precisely \(T_j^n v_j\) in that block.
Apply the rational linear map that sums the individual block
readouts of this column. An isolated point is represented by a
block of its own with only the seed word \(b_j\) admitted. The
readout is common to all words. The assertion is not that the
unobserved raw word matrices already realize a prescribed affine
embedding.

## 6. Cofinal closure

For each computed curve of \(X\) under the absolute promise,
Section 3 supplies a genuine pump whose closure includes it, and
whose positive-dimensional components survive arbitrary finite
prefix deletion by Section 2. Repeating a nonempty self-context
adds a strictly positive fixed number of nodes per iteration
to its actual term (2). Given any size cutoff, a sufficiently
late tail of that pump is legitimate beyond the cutoff and has
the entire curve in its closure. Thus every curve is present in
the cofinal closure.

For each isolated point \(p\), find a rational polynomial \(g\)
vanishing on the union of the remaining irreducible components
but not at \(p\). One can compute the components by standard
algebraic ideal decomposition after Theorem A, or test the
finitely many explicit pump closures and residual points for
containment and isolate finite components. The components here
are rational (Section 3). The observation \(g\circ\rho\) has
image in \(\{0,g(p)\}\), and the fibre over \(g(p)\) is precisely
the fibre of \(p\). The subroutine from [P] constructs its
recognizer. A finite tree automaton accepts terms of unbounded
node count exactly when its useful dependency graph admits a
productive repeatable cycle. Equivalently its accepted language
is infinite: there are only finitely many terms of bounded node
count over its finite ranked alphabet. A useful repeatable cycle
can be checked by ordinary reachability among states with
productive siblings and a way to the start acceptance. Repeating
it grows node count; in the absence of one a branch contains at
most the number of useful states and all arities are bounded.
This gives an effective test. If the fibre is size-bounded, a
tail with no output at \(p\) is contained in the closed set
\(X\setminus\{p\}\), because \(p\) is an isolated component.
If the fibre is unbounded, every tail contains \(p\).
This proves the exact description in Theorem C. It also implies
that the descending sequence of tail closures stabilizes once the
finitely many bounded isolated fibres disappear, without requiring
a uniform bound on their last sizes.

For context-free matrix products, first use Chomsky normal form,
with the optional empty-word production only at a start symbol
not occurring on a right-hand side. Every edge of the spine
of a nonempty self-context is then a binary production with a
closed nonempty-yield sibling. Its terminal yield therefore grows
by a positive fixed length on each iteration; an empty-word
exception does not occur on that spine. The finite-output
recognizers refine the nonterminals into finitely many value
states and give a context-free word language for the fibre of
\(p\). The usual context-free infinitude test, or the same useful
cycle test with positive terminal yields in Chomsky form, decides
unbounded word length. The distinction matters for an arbitrary
non-normalized grammar whose parse trees for one short word
might have unbounded sizes. The result about words uses the
normalized grammar and the value of the word, not that false
inference about arbitrary parse sizes.

## 7. Scope and finite controls

A union of a polynomial curve and a norm-one conic can have
infinitely many outputs in several coordinates while admitting the
joint closure computation. A principal-open mask returns
one missing curve at a time, and its finite-image fallback
returns even the isolated points that are not on any curve. The
finite checks include a mixed singular pump with exactly two
isolated prefix outputs, and a union where one isolated point
survives all tails and another disappears.

The finite checks verify only rational recurrence, mask,
prefix, and realization identities on explicit finite test
panels; they do not decide any Zariski or infinitude statement
by sampling. In particular the proof of termination is
the component argument in Section 3, not a bound extrapolated
from the tests. No claims are made about schemes with
nilpotents, positive characteristic, recognizing the promise
in general, or computing arbitrary joint closures.

The ingredients for one cyclic closure, elimination,
normalization and Lüroth are classical. The extension here is
to use the actual-context infinite-witness theorem [P] with
the polynomial mask (1) to obtain the arbitrary-grammar
curve-dimensional closure procedure, and to extract the
affine-normalization classification and its exact converse.
See UPSTREAM.md for the distinction from earlier language
classes and invertible-letter results.
