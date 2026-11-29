# Binomial shadows of affine-linear hulls under noncommuting monomial dynamics

The algebraic closure of projected exponential data need not match
the ordinary polynomial relations between their exponents. For example,
\((n,n^2)\) lies on a parabola, while \((2^n,2^{n^2})\) is dense in the
algebraic two-torus. The relevant affine invariant is the smallest
finite union of affine rational subspaces containing the exponent
observations. We give an exact bridge between this union and the
binomial cosets in the torus. It leads to computation under arbitrary
finite monomial generators, including singular maps and noncommuting
generators, with arbitrary regular selection of the observation words.

The universal and eventual-universal questions are decidable even
for Laurent observations, and are in deterministic polynomial bit
time for one character equality with an explicit finite-state
controller; bounded-rank sparse Laurent tests also have small tensor
certificates and one-sided randomized algorithms. In contrast, the existence of any selected exact equality
hit, or infinitely many distinct hits, can already be undecidable
when varying only the regular word controller for a fixed strictly
positive fourteen-coordinate example. All statements concern abstract
torus arithmetic and formal word languages.

## 1. The affine-linear-to-binomial shadow theorem

Let \(a_1,\ldots,a_h\in\mathbb C^\times\) generate a free abelian
multiplicative group, and let \(\tau\in(\mathbb C^\times)^s\) be fixed.
For an integer matrix \(Z\in\mathbb Z^{h\times s}\), write
\[
 \mathcal E_\tau(Z)_i=\tau_i\prod_{j=1}^h a_j^{Z_{ji}}.
\]
This encoding is injective on the full integer exponent matrices:
multiplicative independence is applied separately in each column. The integer
domain avoids any choice of complex logarithm or root.
The free hypothesis means that a product with integer powers equals
1 only if all powers are zero. Finite torsion is separated below.

Give \(\mathbb Q^{h\times s}\) the topology whose closed sets are
finite unions of affine rational subspaces, including the empty
union. This is a topology: finite intersections distribute into
finite unions; arbitrary intersections reduce to finite ones by
the descending chain condition. The latter follows by the usual
dimension argument: when passing to a proper closed subset, a
component that remains of the same dimension is that very component,
while the other components are replaced by finitely many lower
dimension pieces or disappear. Ordering counts from the largest
ambient dimension downwards, the resulting finite nonnegative
integer tuple strictly decreases lexicographically. Affine rational
subspaces are irreducible, since an affine space over an infinite
field cannot be a finite union of proper affine subspaces (choose
nonzero defining linear forms and take their nonzero product).
Consequently finite unions have their natural unique irredundant
components, ordered by inclusion.

For \(S\subseteq\mathbb Z^{h\times s}\), write this closure as
\(A_1\cup\cdots\cup A_b\) with distinct maximal affine components.
Then \(S\cap A_i\) is dense in \(A_i\) in the affine-linear topology:
otherwise its proper closed closure together with the other
components would cover \(S\), hence cover \(A_i\), contrary to
irreducibility and the irredundant choice. In particular choose
\(Z_i\in S\cap A_i\) whenever \(A_i\) is present.

For one such affine space \(A\), let
\[
     L_A=\{u\in\mathbb Z^s:(Z-Z')u=0
                         \text{ for all } Z,Z'\in A\}.
\]
This is a saturated lattice defined by rational linear equations.
Define \(C_A\) by \(X^u=\mathcal E_\tau(Z_i)^u\) for a basis
of \(L_A\). A basis of this saturated character lattice extends
to an integral basis of \(\mathbb Z^s\); hence these equations
cut out one translate of a connected torus, with the indicated
basis-binomial ideal in the Laurent ring. The set
\(\mathcal E_\tau(S\cap A)\) is contained in \(C_A\).

**Theorem A.** Its ordinary torus Zariski closure is exactly
\(C_A\). In particular the closure of \(\mathcal E_\tau(S)\)
is \(\bigcup_i C_{A_i}\), where duplicate or contained torus
cosets, if any, may be discarded.

To prove it, group the terms of any Laurent polynomial \(f\)
by the classes of their exponents modulo \(L_A\), and combine
using the fixed normalized ratios in each class.
Remove groups with zero resulting coefficient.
If anything remains in an identically vanishing observation,
its support has at least two terms, and for each observed zero
choose a minimal vanishing subsum among the remaining terms.
There are finitely many choices of subsum.
After dividing by one term, the equation is nondegenerate,
with the ratios in the fixed finitely generated multiplicative
group of the \(a_j\)'s; the fixed factors \(\tau\) can be absorbed
in the coefficients. The Evertse--Schlickewei--Schmidt unit
theorem gives finitely many possible ratio tuples for each
subsum (for just two terms this is immediate). Thus the alleged
zeros were in a finite union of level sets
\(\prod_j a_j^{(Z u)_j}=c\) with \(u\) a difference of
distinct classes. Each nonempty level set in \(S\cap A\)
is contained in the rational affine space defined by
\((Z-Z_0)u=0\), for any one observed solution \(Z_0\),
by multiplicative independence. Since \(u\notin L_A\),
this space cuts \(A\) properly. A finite union of such
spaces cannot cover \(S\cap A\). So all grouped coefficients
vanish, exactly the condition \(f\in I(C_A)\).
Finite union now proves the theorem; the empty input
gives empty closure and imposes no condition.

It is immaterial for computing \(C_A\) which point of
\(A\) is used for the constant exponent vectors \(Z_iu\)
when \(u\in L_A\). Even if the supplied representative
of \(A\) is rational, those vectors are the same as at an
actual integer point, and hence are integers. This avoids
searching for observed words just to fix a gauge.

For one base \(a_1\) and a common \(\tau\), the map from
affine components with integer representatives to their
torus cosets preserves and reflects inclusions. Indeed
\(C_A\subset C_{A'}\) is equivalent to inclusion
\(L_{A'}\subset L_A\) with agreement of the gauge values
on \(L_{A'}\). Independence of \(a_1\) makes the latter
exactly agreement of the rational affine constants
\(Zu\) on all the integer normal vectors of \(A'\).
These span its rational normal space, so this is precisely
\(A\subset A'\). Thus no components merge in the one-base
case, and the respective finite-union descriptions (with
marked exponent constants) are equivalent. With several
bases they can merge: the independent motions of one
exponent in one torus coordinate along either of two
rows give the same full torus. For the introductory
example the rational affine-linear hull of \((n,n^2)\)
is the whole plane (each proper affine equation has
only finitely many \(n\) satisfying it), in agreement
with the exact torus theorem.

## 2. Exact closure for regularly selected products

Fix any finite alphabet \(\Sigma\) of affine monomial updates
on \((\mathbb C^\times)^s\). Letter \(a\) updates coordinates as
\[
            \Phi_a(x)_i=c_{ai}\prod_j x_j^{B_{a,ij}},
        \qquad B_a\in\operatorname{Mat}_s(\mathbb Z).
\]
We do not assume these maps commute, or that their matrices
are nonsingular. A word acts by evaluating its letters from
left to right in time. The starting point \(x_0\) and all
\(c_{ai}\) are explicitly given nonzero algebraic numbers.
A regular language \(W\subseteq\Sigma^*\) selects which
completed words are observed. The empty word may be
included or excluded by the given selection.

**Theorem B.** The Zariski closure of
\(\{\Phi_w(x_0):w\in W\}\) is a computable finite union
of irreducible binomial cosets with algebraic gauges. So is
the stabilized closure of the observations restricted to
\(|w|\ge n\) as \(n\to\infty\), including the empty case.
In particular one can decide each of:
(i) every accepted word satisfies a specified finite list of
algebraic-coefficient Laurent polynomial equalities,
(ii) every sufficiently long accepted word satisfies them.
The assertion is about finite exact procedures; no
polynomial time or polynomial total output bound is
claimed for this entire list in variable dimension.

Here is the reduction to linear hulls. Generate the
multiplicative group \(\Gamma\) by the nonzero coordinates
of \(x_0\) and all the multiplier points \(c_a\).
Its relation lattice can be found by the standard algorithms
for multiplicative relations of algebraic numbers.
Explicitly one may form the squarefree product over
\(\mathbb Q\) of their distinct minimal polynomials
and use Combot's multiplicative relation theorem for
its roots, then restrict to the given labelled roots
using their isolating encodings. Repeated atoms simply
repeat a formal coordinate before this restriction.
This step can use polynomial bit time, but only
effectivity is needed for the full coset computation.
A Smith form gives a formal multiplicative basis
\(\Gamma\cong\mathbb Z^h\oplus\mathbb Z/m\).
The torsion is cyclic because \(\Gamma\) is a subgroup
of \(\mathbb C^\times\); \(m=1\) means no torsion.
Its generators and gauges may be represented by
compact products of the original atoms.
For positive rational inputs one can instead use the
elementary gcd-free free exponent basis directly;
no input integer need be prime-factored.

At a word, record the free exponent matrix \(Z\in
\mathbb Z^{h\times s}\) and a finite torsion state in
\((\mathbb Z/m)^s\). The free updates are affine integral,
\(Z\mapsto Z B_a^{\mathsf T}+C_a\), and the torsion
updates have the same form modulo \(m\) on their
separate exponent coordinates. The torsion state does
not depend on the current free exponent vector.
For the general closure algorithm take the product of
an ordinary deterministic accepting automaton for \(W\)
and the finite torsion automaton. For each fixed torsion
state the accepted observations are then exactly the free
exponent vectors accepted by a known finite-state test,
with a single fixed torus multiplier \(\tau\) for that
state. These finite products and panels need not have
polynomial size; we give a smaller algorithm for one
character test in Section 3.

For clarity, a regular filter on any such affine
linear rational orbit can be imposed without an
effective argument about arbitrary intersections of
dense sets. Homogenize the vectorized exponent matrix
by appending a coordinate 1. Place this vector in the
designated initial state block of a direct sum of
one block per automaton state, all other blocks zero.
For each letter, the rational linear operator sends a
block to the successor block with the homogeneous
affine update; if several source blocks have the
same successor, the linear operator adds their
contributions. Every actual reached vector nevertheless
has exactly one nonzero active block. The active
homogeneous coordinate is always 1. Denote the
resulting operators by \(M_a\), and the initial vector
by \(v\). The closure of
\(\{M_w v:w\in\Sigma^*\}\) in the linear Zariski
topology (finite unions of rational linear subspaces)
is computable by Bell--Smertnig's linear hull
algorithm, Corollaries 4 and 6. Transpose if their
linear representations are written as row orbits.

Project linearly by summing the accepting blocks.
On accepted words this gives their homogenized free
exponent vector, and on rejected words it gives zero.
A linear map is both continuous and closed in the
linear Zariski topology, so it takes this closure
exactly to the closure of the projected observations.
The zero vector cannot contaminate the affine chart
of last coordinate 1: closure of a union with this
single closed point is the corresponding union of
closures. Intersect with the chart and identify it
with the free exponent space. The induced topology
on that chart is exactly finite unions of affine
rational subspaces. This yields the exact affine
linear hull of the accepted exponent matrices, not
just an affine span or a conjectured list. Apply
Theorem A separately on each torsion panel and take
the union. Translation by the fixed \(\tau\) on a
panel changes only its gauges. Redundant cosets can
be discarded by containment tests on their saturated
lattices and exact constants; torsion may make panels
meet or coincide.

Tail effectivity follows from a descending calculation,
rather than the existence of a stable number of germs.
In the same automaton lift set
\[
       H_n=\overline{\{M_wv:|w|\ge n\}}^{\,\mathrm{lin}} .
\]
Start with the computed \(H_0\). Every word of length
at least \(n+1\) is obtained by appending one letter
to a word of length at least \(n\). A finite union
of linear images commutes with this closure (each
linear map is continuous and closed), so
\[
                  H_{n+1}=\bigcup_{a\in\Sigma} M_a H_n .
\]
All terms are explicit finite unions of rational linear
subspaces. The chain is descending. Noetherianity
ensures it stabilizes, and if one equality occurs it
will remain an equality by the displayed recurrence.
Inclusion or equality can be tested exactly by checking
each subspace against the maximal subspaces of the
other union; irreducibility ensures that containment
in the union is containment in some component.
Thus the iteration terminates effectively. Apply the
same accepting projection and affine chart at any
desired stage, or at the stabilized stage. Theorem A
gives the exact corresponding torus closure.
When several torsion panels are computed, use the
maximum of their finite stabilization thresholds.

A Laurent polynomial vanishes on all observations
if and only if it vanishes on their closure; the
same is true for sufficiently long accepted
observations when using the stabilized closure.
Given a coset its Laurent ideal test just groups
terms into lattice classes and adds their exact
algebraic gauge coefficients. Expansion of encoded
algebraic numbers can be large, but it is an
effective exact operation. A finite list of
equalities is treated by repeating this test.
These statements also cover a finite or empty
language and do not say that avoiding a zero set
eventually is decidable.

## 3. One-character uniformity in deterministic polynomial bit time

**Theorem C.** Keep the exact algebraic input model, with
a deterministic finite automaton given explicitly for the
regular filter. For \(u\in\mathbb Z^s\) and nonzero
algebraic \(c\), both
\[
\begin{array}{l}
 \Phi_w(x_0)^u=c\quad\hbox{for every }w\in W,\\
 \Phi_w(x_0)^u=c\quad\hbox{for every sufficiently long }w\in W
\end{array}
\]
are decidable in deterministic polynomial **bit** time.
The length threshold need not be given. The same algorithm
handles an explicit simultaneous list of character
equalities by stacking the corresponding tests.

First add the targets to the atom group and obtain their
free and torsion exponents as above. The linear tests
below work in the two exponent parts separately, and
must both hold. Therefore we do **not** build the large
torsion-state automaton here. Over the rational numbers,
use the one-hot homogeneous block lift of Section 2
with just the given accepting automaton. Let \(R\) be
the linear map on its direct sum that sends rejected
blocks to zero and, on each accepting block, reads the
free exponent vector \(Z u\) minus the free exponent
of \(c\) times the homogeneous coordinate. In the
torsion part use exactly the corresponding construction
over \(\mathbb Z/m\), rather than over \(\mathbb Q\).
This makes the mismatch of a rejected word automatically
zero, and gives exactly the required difference for
an accepted word. Each part sees only its active block
even if several state-transition preimages coincide.

In the rational part compute the span \(V_0\) of all
reached vectors by adding images of a current basis
until every transition preserves the span. This gives
the true span: every basis vector can be chosen
from actual reached words, and at convergence it
contains the initial vector and is invariant. Define
\(V_{n+1}=\sum_{a\in\Sigma} M_a V_n\).
By linearity this is the span at words of length at
least \(n+1\) when \(V_n\) is the span at length at
least \(n\). These are descending subspaces, so
stabilize in at most their ambient dimension many
strict steps. If this dimension is \(D_0\), bases
for \(V_0\) can be chosen among vectors reached after
at most \(D_0\) letters (keep actual search representatives,
not interpolated rows). Bases for the later spans can
be chosen among words of length at most \(2D_0\), by
taking transition images of the actual preceding
representatives. Products of at most that many rational
matrices with polynomial bit entries have polynomial
bit length. Thus exact span tests, strict steps and
ambient dimensions all have polynomial complexity.
The rational part of the first assertion is that
\(R V_0=0\); the second is that \(R V_\infty=0\).

Over the finite module \((\mathbb Z/m)^{D_1}\), replace
span by module span and repeat these two procedures.
Ascending and descending chains now each have at most
\(D_1\log_2 m\) strict steps: every proper inclusion
at least doubles the size in the ascending direction,
and there are only \(m^{D_1}\) elements. Generate and
compare submodules by lifting their generators to
\(\mathbb Z^{D_1}\), adjoining \(m\) times the coordinate
basis, and using integer normal form. The resulting
lattices are precisely the preimages of those submodules,
so comparison is exact. One may always keep their basis
generators modulo \(m\); even without factoring \(m\)
the integer algorithms and matrix arithmetic have
polynomial bit complexity. If \(m=1\) this test is vacuous.
If a language has finitely many accepted words, the
eventual-universal test gives the correct vacuous answer.

The integer module presentation of the atom group is
computed in polynomial bit time from the explicit
algebraic input by the stated multiplicative-relations
algorithm and normal form. Thus this preprocessing,
and not just the finite-dimensional linear part, meets
the asserted time bound. For the eventual claim, each
part may have its own threshold, but both stabilized
conditions are equivalent to the conjunction past the
maximum of the two thresholds. This proves Theorem C.
It does not solve the eventual **avoidance** of the
character equality (which is the complement of having
arbitrarily long equality hits).

## 4. Bounded-term Laurent observations without computing a hull

There is a stronger algorithm in a useful fixed-rank and
fixed-support regime. This uses the unit theorem in a
different way: its **uniform bound** yields a polynomial
feature dimension without any need to know the exceptional
ratio values or to find every affine component.

**Theorem D.** Suppose the starting point and multipliers
are positive rational, and the observed equality is
\(f(x)=0\) with rational coefficients. If the rank \(h\)
of the group generated by the coordinates of the starting
point and the multipliers, and the number \(t\) of nonzero
Laurent monomials of \(f\), are fixed, there are polynomial-size
test sets of accepted words for each of the universal and
eventual-universal problems. They are constructed
deterministically in polynomial bit time from the generator
and explicit deterministic automaton data, **without** testing
\(f\) at any point. Checking those test sets by randomized
modular evaluation gives coRP algorithms for the two
problems. Without fixed \(h,t\) this is still an effective
finite test, with no polynomial bound asserted.

We first establish a logical uniformity property of \(f\).
Combine equal monomials and discard zero coefficients;
\(t=0\) or \(t=1\) are immediate. Use a free multiplicative
basis of the given group and encode all observations as
integer exponent matrices \(Z\) (the entries may be negative).
This basis can be found without factoring integers:
a gcd-free basis contains the given group in a free
abelian group of explicit integer exponent vectors;
an integer basis of the lattice spanned by the input
vectors gives a basis of the given group by Hermite
normal form. The resulting rank is exactly \(h\),
and all conversion exponents have polynomial bit length.
No individual expanded free generator is required.

For these exponents, the set of solutions of \(f(\mathcal E_1(Z))=0\)
is the intersection of \(\mathbb Z^{h\times s}\) with an
affine-linear closed set having at most \(K=K(h,t)\)
components. Indeed, at any zero split its terms
into disjoint minimal vanishing subsums. Each subsum
has at least two terms. For a fixed partition, divide
each block by one of its terms. In a block of size \(b\),
the unit theorem bounds the number of resulting ratio
tuples by a constant in \(b\) and \(h(b-1)\), the latter
being a bound on the rank of the group of tuples.
The finite choices of partition multiply these bounds.
For each collection of ratios that occurs at some
integer \(Z_0\), requiring those ratios at \(Z\) is
exactly the finite set of linear equations
\[
                (Z-Z_0)(u_i-u_j)=0,
\]
with \(u_i,u_j\) the monomial exponents compared within
the blocks. This follows from multiplicative independence.
Every solution of these equations gives the same
vanishing blocks, so the union of the corresponding
affine spaces is **exact** on integer matrices.
No result about computing the positions of these
exceptional spaces is needed. For a concrete loose
bound one may take
\[
                    K=t^t\, 2^{\,2t(6t)^{3t}(ht+1)}.
\]
Here \(t^t\) bounds the number of partitions, there are
at most \(t\) blocks, and the explicit exponential
Evertse--Schlickewei--Schmidt bound for one block of
\(b-1\) ratios is below the indicated bound per block.

For any union \(U\) of at most \(K\) rational affine
subspaces, and point \(z\notin U\), choose for each
component one affine linear form zero there but
nonzero at \(z\); such a form exists by rational
linear algebra. Their product vanishes on \(U\) and
does not vanish at \(z\), and has degree at most \(K\).
For an empty union the constant 1 works. Thus for
any observation set it suffices, to test containment
in **any** such union, to take a determining set for
linear relations among the polynomial features of
degree at most \(K\). This conclusion uses only \(K\),
not a presentation of \(U\).

In the homogeneous automaton block lift of Section 2
(a torsion automaton is unnecessary for positive rational
data), replace \(M_a,v\) by \(M_a^{\otimes K},v^{\otimes K}\).
After accepting projection the homogeneous tensor coordinates
include every degree-\(\le K\) feature because the accepted
homogeneous coordinate is 1. A rejected word projects
to the zero tensor. Every affine polynomial of degree
at most \(K\) in the exponent coordinates is represented
as a linear functional on the projected tensor (multiply
its lower-degree terms by enough copies of the last
homogeneous coordinate). The projection is linear on
tensors, being the tensor power of the original
linear projection.

Compute the span of reachable tensors, and its
stabilized length tail, just as for the rational
span in Section 3. At both stages choose a basis
of actual word representatives and keep the accepted
ones. The dimension is at most the \(K\)-th power
of the original homogeneous dimension. Thus for fixed
\(h,t\) the number and lengths of the chosen words
are polynomial, and exact span computations have
polynomial bit size by the same bounded-word
argument. For the universal test use the full
span, and for the eventual test use the
stabilized span. If \(f\) vanishes on all the
chosen accepted words, all separating polynomials
of the correct hidden union vanish on that basis
(and on all rejected words). Hence they vanish
on the corresponding full observation set,
forcing its containment in the hidden union.
Conversely if all words of the corresponding observation set
satisfy \(f\), its actual representative words do so. In the tail case, a failure on a chosen
representative can never disappear at some
later threshold: the full tensor span for every
later tail is the same, so containment later
would imply containment already on that basis.
This proves both small test set claims.

Finally compute the rational free exponents at
these words without expanding any torus coordinate.
Their bit lengths and those of the Laurent exponents
are polynomial. Write \(f\) at each word as a sum
of rational coefficients times products of the original
gcd-free integer bases to signed integer exponents.
A common denominator exists whose binary logarithm,
as well as that of the absolute numerator, is
bounded by a number with polynomial binary length:
each product contributes at most a sum of absolute
exponents times the corresponding input logarithms,
and at most \(t\) products and coefficients are used.
This bound is computed on the binary exponents.
If a value is nonzero, the number of distinct primes
dividing its numerator is at most that logarithm.
Choose a dyadic prime interval whose numbers exceed
all original bases and coefficient denominators, and
whose prime count exceeds a sufficiently large constant
times that bound. The interval endpoints can have
polynomial bit length, by the usual prime-count lower
bound. Sample uniformly using exact primality and a
polynomial cutoff on the number of attempts; if the
sampling cutoff is reached, accept for this trial.
The chance of reaching it can be made less than
\(1/8\) by the density of primes.
Compute all test values by modular repeated squaring
and inverses at the sampled prime. True equalities
never fail; if any chosen witness is nonzero, the
probability its numerator is missed can be made
less than \(1/8\) conditionally on sampling a prime.
Thus this is bounded polynomial-time one-sided error,
with any desired standard amplification. It asserts
neither deterministic equality testing for arbitrary
arithmetic circuits nor efficient evaluation of the
expanded rational powers.

## 5. A fixed strictly positive four-letter example

**Theorem E.** There are four fixed strictly positive
integer exponent matrices of dimension 14, all entries
1 or 2, a fixed positive rational starting point with
coordinates only \(1/2\) or \(1/4\), and an equality of
two fixed coordinates, for which the following problems
are undecidable when only a regular observation
language \(W\) varies:

1. Does an accepted word give equality?
2. Do infinitely many accepted words give equality?
3. Do the accepted equality words visit infinitely many
   distinct points of the torus?

The proof uses Post's binary correspondence problem,
where the input is a list of pairs of nonempty binary
strings and the question is whether there is a nonempty
tile sequence whose concatenated upper and lower strings
are equal. The assumption of binary, nonempty strings
is already in Post's original theorem.

Use four abstract letters \(U_0,U_1,V_0,V_1\).
First define their linear updates \(C\) in dimension 7
with state \((x,x',y,y',d,n,h)\) and initial state
\((1,1,1,1,0,0,1)\). For \(U_b\), with \(b\) equal
to 0 or 1, the new two \(x\)-coordinates both equal
\(x+x'+b h\); the two \(y\)-coordinates are unchanged;
put \(d_{\rm new}=x+x'+b h-y\).
For \(V_b\), leave the \(x\)-coordinates unchanged,
replace both \(y\)-coordinates by \(y+y'+b h\),
and put \(d_{\rm new}=x-y-y'-b h\).
For all four letters \(n_{\rm new}=n+h\) and
\(h_{\rm new}=h\). Every coefficient is 0, 1 or
\(-1\). In every reached state the duplicate numbers
are equal, \(h=1\), \(n\) is the word length, and
\(d=x-y\). A channel's number is the integer with
binary expansion given by the initial marker 1
followed by all bits appended to that channel, so
even different numbers of leading 0s after the marker
are represented faithfully. Thus \(d=0\) exactly
when the upper and lower streams coincide.

For each of the four signed matrices \(C\), let
\(C^+,C^-\) denote its nonnegative entrywise parts
and let \(J\) be the all-ones \(7\times7\) matrix.
Define the fixed positive matrix
\[
                B=\begin{pmatrix}
                  C^++J&C^-+J\\
                  C^-+J&C^++J
                \end{pmatrix}.
\]
On a difference of the two exponent halves \(B\)
acts as \(C\), since the common \(J\) terms cancel.
Start with binary logarithmic exponents
\((\mathbf1+(1,1,1,1,0,0,1),\,\mathbf1)\)
in the base \(1/2\). They are all 1 or 2 and
give the stated literal coordinates. The monomial
updates on these coordinates multiply their
logarithmic vectors by the displayed \(B\)'s.
The two \(d\)-coordinates of the resulting torus
point are equal exactly when the paired
exponent difference \(d\) is zero. The \(n\)-pair
similarly records the word length through its
difference, so visits at distinct lengths are
distinct points. All \(B\) entries are 1 or 2;
in particular the maps even contract every
point of the open positive unit cube toward
zero under arbitrarily long update sequences.
This causes no ambiguity with finite-coordinate
equality, since every finite iterate remains
inside the algebraic torus.

For a correspondence instance, let \(T_i\) be
the tile word consisting of the \(U\)-letters
encoding its upper string, followed by the
\(V\)-letters encoding its lower string.
Use \(W=(T_1\mid\cdots\mid T_k)^+\). This is a
regular language obtained effectively from the
instance; a deterministic automaton is available
by finite determinization if the input model
requires one. No polynomial bound for
determinization is needed for undecidability.
It excludes the empty word. Every accepted word
has at least one decomposition as a nonempty
tile sequence. For any such decomposition its
two streams are exactly the two concatenations
of that sequence, regardless of whether the
decomposition was unique. Equality is therefore
equivalent to a correspondence solution.
If one solution word exists, every positive
repetition of it remains accepted and has
equality. Its length strictly increases, hence
the resulting torus points are distinct. If no
solution exists, none of the three properties
holds. This proves the fixed-input
undecidability claims with the regular selector
as the only variable data.

The universal and eventual-universal tests in
Section 3 have the opposite quantifier: they
ask whether every selected word, or every
sufficiently long selected word, gives equality.
There is no contradiction with Theorem E. Its
complement statement does imply that eventual
avoidance of equality is undecidable in this
same restricted fixed construction.
