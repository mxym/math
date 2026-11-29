# Two width thresholds for three-column contacts

## 1. Statements and scope

Let \(O\) be the integer ring of a nonarchimedean local field,
with uniformizer \(\pi\) and residue size \(q\). For
\(r\ge3\), take independent columns \(X_i\in O^r\),
\(1\le i\le n\), with additive Haar law. Write
\[
       v_\wedge(X_S)=
           \min_{I\subseteq\{1,\ldots,r\},\,|I|=|S|}
                                       v(\det X_{I,S})
\]
for the full wedge valuation for a column set \(S\) of
size two or three. In rank \(r=3\) a three-column mark
is just the determinant. Size-one observations, when
included, mean the column content valuation.
No separate individual row-minor marks are used.
We may instead take each column independently Haar
conditional on being primitive (nonzero reduction).
In that case call the depths **angular**.

Form the primal graph on column labels by turning each
observed set into a clique. For Theorems A–C assume its
treewidth is at most two, equivalently for \(n\ge2\) it is contained
in a 2-tree on the same vertex set. A 2-tree starts
from an edge and repeatedly attaches a new vertex to
both ends of an existing edge. All statements refer
to the primal graph of the observations, not the
treewidth of a represented matroid.

**Theorem A.** The joint probability generating function of
the selected wedge valuations is given by one rational
function in \(q\) and the marking variables, valid
in every characteristic and ramification. The angular
part admits a denominator consisting, apart from
field-only factors, of binomials
\[
                    1-q^{-A}\prod_S Z_S^{\nu_S},
       \qquad 1\le A\le rn,\qquad 0\le\nu_S\le2.                \tag{1}
\]
For any two-column mark one can require \(\nu_S\le1\).
Raw column contents contribute only independent
factors \(1-q^{-r}\prod_{S\ni i}Z_S\).
These are candidate factors, not an assertion that
all of them survive.

**Theorem B.** For primitive columns, choose some
marked wedge depths required to be zero and others
required to be at least a common \(L\ge1\). Let \(P_L\)
be the probability under the primitive-column law.
Then \(\sum_{L\ge1}P_L T^L\) is residue-uniform rational,
with all nonconstant denominator factors of the form
\[
                        1-q^{-A}T^d,\qquad d\in\{1,2\},
                   \quad 1\le A\le 2rn.                        \tag{2}
\]
Assume there is at least one lower-threshold mark;
otherwise the sequence is constant and the only
possible pole is \(T=1\).
The primitive restriction here matters: we do not
claim (2) after allowing all raw column contents
into the same inequalities.

**Theorem C.** At \(r=3\), take a central triangle
and add one new vertex on each of its three edges,
giving six primitive columns and four marked triangles
in a 2-tree. Impose the same threshold \(L\) on those
four triangle determinants, with no zero guards.
Then
\[
                    P_L=\Theta_q(q^{-3L-\lceil L/2\rceil}).       \tag{3}
\]
The actual rational function has a simple positive
pole at \(q^{7/2}\). If \(q\) is not a square, it
also has the conjugate simple pole at \(-q^{7/2}\).
Thus the period-two denominator mechanism is sharp:
degree-one factors with integral \(q\)-exponents cannot
account for it. This is not inherited from a polynomial
circuit or from ambiguity of the ambient field.

**Theorem D (sharp first-layer width).** In three rows,
consider specified zero and nonzero pair and triangle
wedges only modulo \(\pi\). If the primal graph has
treewidth at most five, the realization count in
labelled projective points of \(\mathbb P^2(\mathbb F_q)\)
is an integer polynomial in \(q\), and one can compute
it in polynomial time given a width-five decomposition.
The equivalent primitive-column probability is that
polynomial divided by \((q^2+q+1)^n\).
There is a fixed mask of primal treewidth exactly six
whose count is not rational in \(q\), already when
\(q=2^f\) ranges over residue extensions. This is a
different boundary from (2), which applies to all
depths at width two.

**Theorem E (three-column exact separator).** At primal
treewidth at most three, for every \(r\ge3\) the joint
wedge valuation series is still residue-uniform rational,
and so is the primitive common-level series with zero
guards. The exact primitive-child transition needs only
the three pair depths and the triple depth of its parent
triangle, not its full projective orbit. The proof gives
candidate denominator exponents of size \(O(rn) C^{O(n)}\)
for an absolute \(C\), not degree two at width three.
At width four the same state can already fail at depth
two. Moreover, in every row dimension a fixed width-four
mask has a finite angular probability not rational in
\(q\), even along extensions of the fixed residue prime
three. Thus width three is the sharp
universal bound for the **joint** all-depth law.
No failure of the restricted common-level law at width
four is inferred from this mask.

## 2. An exact two-column separator kernel

Write \(b(U,V)=v_\wedge(U,V)\) for primitive columns.
The action of \(\operatorname{GL}_r(O)\), together
with independent unit rescalings of the two columns,
has a single orbit for each finite \(b\).
First put \(U=e_1\), and write \(V=c e_1+y\)
in its first-coordinate and complementary parts.
The content of \(y\) is \(b\). If \(b=0\), put
\(y=e_2\) by an integral basis change in the
complement and shear off \(c e_1\), fixing \(e_1\).
If \(b>0\), primitivity of \(V\) says \(c\) is a
unit. Rescale \(V\) to give first coordinate one
and send \(y/c\) to \(\pi^b e_2\) by a complementary
integral basis change. The resulting representatives are
\[
         (e_1,e_2)\quad (b=0),\qquad
         (e_1,e_1+\pi^b e_2)\quad (b>0).                       \tag{4}
\]
Every transformation preserves the Haar law of a new
column and the primitive event; it preserves the wedge
valuations by invertibility on exterior powers and by
unit multiplication.

For a new raw Haar column write \(W=(x,y,\mathbf z)\)
in (4), with \(\mathbf z\in O^{r-2}\). The content
of the complementary block is \(\omega=v(\mathbf z)\),
where for a tuple \(v\) means the minimum among its
entries. The new two-column wedge depths are
\(s=v_\wedge(U,W)\) and \(t=v_\wedge(V,W)\),
and the three-column wedge depth is \(b+\omega\).
The coordinate formulas are
\[
\begin{array}{c|cc}
& s&t\\ \hline
b=0&\min(v(y),\omega)&\min(v(x),\omega)\\
b>0&\min(v(y),\omega)&\min(v(y-\pi^b x),\omega).
\end{array}                                                     \tag{5}
\]
For example the last row uses the first two-coordinate
minor \(y-\pi^b x\), the first-and-complement minors
\(\mathbf z\), and the second-and-complement minors
\(\pi^b\mathbf z\); the three-wedge has only coordinates
of \(\pi^b\mathbf z\). Thus (5) holds literally in
every local ring.

Let \(F_b(a,S,T,W_0)\) be the joint lower-tail
probability, before conditioning \(W\) to be primitive,
for its content to be at least \(a\) and for
\(s\ge S,t\ge T,\omega\ge W_0\). Set
\(\gamma=\max(a,S,T,W_0)\).
For \(b=0\) the independent coordinates give
\[
 F_0(a,S,T,W_0)
   =q^{-(r-2)\gamma-\max(a,T)-\max(a,S)} .
                                                                  \tag{6}
\]
For \(b>0\) put \(\beta=\max(a,S)\). The linear
conditions on \(x,y\) are
\(x\in\pi^aO,\ y\in\pi^\beta O,\
y-\pi^b x\in\pi^T O\).
For a given \(x\), the \(y\)-coset exists if and
only if \(\pi^b x\in\pi^{\min(\beta,T)}O\), and in
that case its probability is \(q^{-\max(\beta,T)}\).
Independence of the \(\mathbf z\) block gives
\[
 F_b(a,S,T,W_0)
   =q^{-(r-2)\gamma-\max(\beta,T)
                    -\max(a,\min(\beta,T)-b,0)} .                  \tag{7}
\]
No residue enumeration appears in these formulas.

The primitive-child kernel has tail
\[
 \Pr(s\ge S,t\ge T,\omega\ge W_0\mid b,\ \text{primitive }W)
   =\frac{F_b(0,S,T,W_0)-F_b(1,S,T,W_0)}{1-q^{-r}} .            \tag{8}
\]
Ordinary three-coordinate finite differences give its
exact mass function. Similarly, starting with one
primitive column and putting it at \(e_1\), the
tail for the initial edge \(b\) with an independent
primitive second column is
\[
   \frac{q^{-(r-1)S}-q^{-1-(r-1)\max(1,S)}}{1-q^{-r}} .
                                                                  \tag{9}
\]
Indeed require all \(r-1\) other coordinates to
be divisible by \(\pi^S\), then subtract the
event that the entire second column is divisible by
\(\pi\). This also gives the initial exact mass by
one difference. Every conditional transition
is an actual probability, independent of the
choice of representatives or of earlier columns.

## 3. Gluing and the multivariate pole alphabet

A width-two tree decomposition can be filled to a
chordal graph with clique size at most three by
making each bag complete. In reverse perfect
elimination order each vertex has at most two earlier
neighbors which already form a clique. Start with
one initial edge; for any later vertex with at
most one required earlier neighbor, choose an
existing edge incident to that neighbor, or any
one if there is none. This augments the completion
to a 2-tree. It is harmless that fill edges or fill
triangles may not be marked. Every original triangle
has a latest vertex with its other two vertices as
the parent edge, and hence occurs at exactly one
attachment. The case \(n\le1\) is immediate.

Use as latent state integers all edge angles of the
2-tree, and one complementary depth \(\omega\) for
each attached triangle. Start with (9) for the
initial edge. At each attachment the distribution of
the two new edge angles and that \(\omega\),
conditionally on all preceding columns, is exactly
(8) and depends only on the parent edge angle.
Independence of the new Haar columns and (4) justify
multiplying the exact transition factors in the
construction order. The weight of a marked angular
two-depth is its angle, and a marked angular
three-depth is \(b+\omega\) at its attachment.
One may sum over all nonnegative latent integer vectors:
impossible tuples have zero exact mass.

Expand each exact factor as the finite signed sum
of its lower tails with thresholds shifted by zero
or one, then likewise expand the primitive
difference (8) and (9). Ignore field-only constants.
Every term is now \(q^{-\mathcal E}\), with
\(\mathcal E\) the sum of the indicated exponents
in (6), (7), and (9).
For each term, partition the integer tuples by
ordering all latent depths with a fixed label
tie order, including zero at the bottom. For
successive gaps use the types \(0,1,2,\ge3\).
This fixes the sign or equality of every comparison
of two depths shifted by bounded constants occurring
in (6)–(9). In detail, maxima compare individual
thresholds plus zero or one, and the one
nontrivial difference in (7) is compared with
the constant \(a=0\) or \(1\); equivalently it
compares its chosen single shifted threshold
with \(b+a\). Comparisons with a constant are
included by the zero depth at the bottom. For
an interval of gaps with any \(\ge3\) type,
its sum exceeds all these bounded offsets,
whereas with no such gap its sum is fixed.
Thus on each region the case \(b=0\) or \(b>0\)
is fixed, and \(\mathcal E\) is an affine
integer-valued function of the freely varying gaps.

Increasing a free gap by one adds one to a
suffix of the ordered latent coordinates. It
therefore increases each marked edge exponent
by zero or one, and each marked triangle
exponent by zero, one or two. The cost \(\mathcal E\)
increases by an integer \(A\) of size at most \(rn\):
in each of (6) and (7), the chosen max or min
depth has slope zero or one, and the chosen
difference has slope at most one in absolute value.
Formula (9) costs at most \(r-1\) per unit.
The value \(A\) is strictly positive. Each individual
cumulative exponent is nonnegative along the
entire free ray, so its affine slope there is
nonnegative. At least one latent coordinate increases.
If it is the root edge, (9)'s exponent grows at
least \((r-1)\) times that coordinate. Otherwise its
own generating attachment has the term
\((r-2)\gamma\) and costs at least \((r-2)\) times
the increased edge or complementary depth.
Thus its slope is positive. This also justifies
absolute summation of the individually expanded
finite-difference terms on the unit polydisc.
Independent geometric sums in all free gaps prove (1).

For the original raw columns, write each as
\(\pi^{a_i}\) times an independent primitive Haar
column. The independent contents have
\(\Pr(a_i=j)=(1-q^{-r})q^{-rj}\).
Exterior multilinearity adds \(\sum_{i\in S}a_i\)
to a mark on \(S\). The raw law is therefore the
angular series times
\[
                    \prod_{i=1}^n
       \frac{1-q^{-r}}{1-q^{-r}\prod_{S\ni i}Z_S}.                 \tag{10}
\]
This also covers a marked size-one content and
columns not occurring in any mark. A rank-deficient
wedge is a null event for independent Haar columns
since a nonzero polynomial over the local field
has zero set of measure zero. No infinite-depth
term is needed in these generating functions.

## 4. Common angular thresholds and half-integral rays

Keep the same decomposition into bounded-gap order
regions. On any such region, a zero guard on an
angle sets a single latent coordinate to zero;
a zero guard on a triple sets both its parent
angle and its complementary depth to zero,
by nonnegativity. A lower-threshold edge gives
\(b\ge L\), and a lower-threshold triangle gives
\(b+\omega\ge L\). Include the integer variable
\(L\ge1\). The region together with these constraints
is a rational polyhedron, with a pointed recession
cone \(C\) in the nonnegative orthant. Fixed gaps
give equality of the corresponding recession
coordinates; large gaps give the corresponding
weak homogeneous order inequalities. The recession
cone also has the just-displayed homogeneous
threshold and zero constraints. No affine offset
from a finite difference changes this cone.

A ray with \(L>0\) can be sliced at \(L=1\).
An extreme ray with this slice intersects in a
vertex of that polyhedron. At the vertex the
tight defining equations have the forms
\[
             x_i=0,\quad x_i=1,\quad x_i=x_j,
                                      \quad x_i+x_j=1.          \tag{11}
\]
Every coordinate of such a vertex is in
\(\{0,1/2,1\}\). To prove it, in each component of
the graph of active two-variable equations
propagate \(x_j=x_i\) or \(x_j=1-x_i\). An anchored
component gives values zero and one; an
inconsistent composition of the two affine
permutations forces the starting value to equal
its complement, giving all halves. An unanchored
component with no such composition has one free
real parameter, incompatible with the active
system determining a vertex. Isolated coordinates
are included in this reasoning. Consequently the
primitive integral direction of any positive-\(L\)
extreme ray has \(L\) coordinate 1 or 2, and all
latent coordinates bounded by 2. On the face
\(L=0\) the threshold sum inequalities are
automatic by nonnegativity and we have again
an order cone with some coordinates forced zero.

We recall why only recession rays, not extra
arithmetic periods from a rational finite vertex,
are needed for the denominator. Write a nonempty
one of the above polyhedra as a bounded polytope
plus its pointed recession cone. For primitive
integer extreme rays \(v_1,\dots,v_b\) of the cone,
write each lattice point as \(x_0+\sum_j a_jv_j\)
with \(x_0\) bounded and \(a_j\ge0\). Subtracting
\(\sum_j\lfloor a_j\rfloor v_j\) leaves an integer
point of the same polyhedron in a bounded set.
Thus the vector space with basis the lattice points,
graded by their exponent vectors, is a finitely
generated module over the polynomial ring of
commuting shifts by the \(v_j\). The multigraded
Hilbert–Serre identity gives a denominator
dividing the product of \(1-\mathbf X^{v_j}\):
one may see it by the finite Koszul complex of
the shift variables, whose homology is killed by
all shifts and finite-dimensional. All fine
multidegrees have finite-dimensional pieces.
This also holds if the cone is zero or the
polyhedron has no integer points; its contribution
is then a polynomial or zero. This argument
does not introduce any other ray generator or
need a saturated shift semigroup.

Specialize the lattice grading to \(q^{-\mathcal E}T^L\)
with the fixed affine cost from Section 3.
On each recession ray all local affine-cost
slopes are nonnegative, by the same cumulative
exponent bound. A nonzero ray must increase a latent
depth when there is at least one positive-threshold
mark: if its \(L>0\), that mark imposes this;
if \(L=0\) a nonzero ray already has a nonzero
latent component. The root or the corresponding
attachment then gives positive total slope.
For rays with \(L>0\), the cost slope moreover
is at most \(2rn\) by the coordinate bound and
(6)–(9). Thus every specialization at \(L=0\)
is a nonzero field-only factor, and every other
candidate factor has exactly the form (2).
There are finitely many signed terms and gap regions,
and the giving of weights a convergent meaning
for small \(|T|\) follows from the same positive
slopes. This proves Theorem B, also uniformly
as a rational expression as \(q\) varies.

## 5. A six-column occurrence of the quadratic pole

Use \(r=3\) and primitive columns. The central triangle
has edge angles whose two smallest values agree.
Indeed for \(k\ge1\), \(b(U,V)\ge k\) if and only if
the primitive columns modulo \(\pi^k\) are related
by a unit multiple: put one at \(e_1\) to see both
directions, and note that the other first coordinate
must be a unit. This is an equivalence relation
among primitive projective columns, which gives
the stated minimum property. Write these two
smallest angles as \(a\) and the largest as \(b\).
Use an edge of largest angle for the local frame;
summing over the three possible choices is enough
for an upper bound.

The probability of that initial edge angle being \(b\)
is at most a constant depending on \(q\) times \(q^{-2b}\),
by (9) and its exact difference. In the frame (4)
the third central column must have \(y\) divisible by
\(\pi^a\), and its complementary scalar \(z\) must
have depth at least both \(a\) and \(L-b\).
Thus the probability of the stipulated two smaller
angles and central determinant threshold is at most
a constant times \(q^{-a-\max(a,L-b)}\),
by allowing the first coordinate to range freely
before primitive conditioning. This is valid at
\(a=0\) or \(b=0\) also.

Given all three central columns, the new vertices
on the three edges are independent. For an edge
of angle \(b'\), its new determinant is forced to
depth \(b'+v(z')\).
If \(D=(L-b')_+>0\), the probability that
the primitive new column has \(v(z')\ge D\) is
\[
                   q^{-D}\,\frac{1-q^{-2}}{1-q^{-3}},
\]
because under that restriction its two other
coordinates cannot both be in the maximal ideal.
For \(D=0\) the probability is one.
The upper-bound cost for \((a,b)\) is therefore
\[
            E(a,b)=2b+a+\max(a,L-b)+(L-b)_++2(L-a)_+.            \tag{12}
\]

If \(0\le a\le b\le L\), this simplifies to
\[
            E(a,b)=3L+b+(L-a-b)_+ .                            \tag{13}
\]
For \(b\ge\lceil L/2\rceil\) the number of \(a\)'s
with \(a+b\ge L\) is at most \(2(b-\lceil L/2\rceil)+2\),
and the other \(a\)'s carry distinct positive
extra powers \(q^{-(L-a-b)}\). Summing first in
\(a\) and then in these \(b\)'s gives
\(O_q(q^{-3L-\lceil L/2\rceil})\).
For \(b<\lceil L/2\rceil\), \(a+b<L\) and (13)
is \(4L-a\); summing first in \(a\le b\) costs
at most \(q^{-4L+b}/(1-q^{-1})\), and then
summing in \(b\) gives the same upper bound.
For \(b>L\), (12) is at least \(2b+2L\):
its last two \(a\)-dependent terms together with
\(a+\max(a,L-b)\) equal \(2a+2(L-a)_+\).
The remaining sum over \(a\le b\) and \(b>L\)
is \(O_q((L+1)q^{-4L})\).
The possible label choices for a largest edge
only multiply these estimates by three.

For a lower bound set \(b=\lceil L/2\rceil\ge1\)
and insist on that angle for a fixed central edge.
The exact mass in (9) is a positive \(q\)-constant
times \(q^{-2b}\) at these depths.
In its frame (4), take the third central column
with \(x\) a unit, \(y\) divisible by \(\pi^b\) and
\(v(z)=b\). These conditions have primitive
probability a positive constant times \(q^{-2b}\).
Both new pair angles equal \(b\) by (5), and the
central determinant depth is \(2b\ge L\), with
no possibility of cancellation in its \(z\)-coordinate.
For the three leaves, each succeeds with probability
bounded below by
a positive \(q\)-constant times \(q^{-(L-b)}\).
Multiplying gives a lower bound
\(c_q q^{-3L-b}\), including \(L=1\).
This establishes (3).

The coefficients of the diagonal series are
nonnegative and between two positive constants
times \((q^{7/2})^{-L}\), since the parity
difference in the ceiling is bounded. Thus its
radius of convergence is \(q^{7/2}\), and it
diverges at the positive point on that radius.
The upper bound gives at most order-one blow-up
there along the positive real axis. Since the
function is rational by Theorem B, this point
is a genuine simple pole. Its rational coefficients
at fixed integer \(q\) force the conjugate simple
pole when \(q^{7/2}\) is irrational, for example
\(q=3\). No factor \(1-q^{-A}T\) with integer
\(A\) has this radius. This proves the asserted
sharpness while leaving other candidate factors
open.

## 6. The finite-field threshold is five versus six

Work first with labelled projective points, so repetitions
are permitted. A primitive residue column has exactly
\(q-1\) representatives of its point, all with the same
observations. An abstract state on the labels records
which points agree, and the collinearity triples of the
**distinct** points after identifying repetitions.
Whenever a pair has repeated endpoints, it contributes
no pair-line; a triple with repeated endpoints is already
dependent. The local constraints are exactly tests of
these data. Marks are on sets of distinct labels; if a
repeated-label test is written instead, its wedge is zero
identically and the test simplifies before building the
graph.

### 6.1 Five boundary labels suffice

Suppose at most five labels are fixed, and let \(m\le5\)
be the number of their distinct points. Their determined
projective lines are the lines through at least two of
these points. Two pair-lines coincide exactly when
their endpoint sets lie in the same known collinearity
class, so the count and the entire list of anchor points
belonging to each such line are determined by the state.
For two distinct determined lines, their intersection
is an anchor if and only if their anchor sets intersect,
by uniqueness of the projective intersection. Otherwise
it is one nonanchor point. In a projective plane
there is no parallel-to-infinity exception to this
assertion: the point at infinity is counted exactly
like every other point.

No **three** distinct determined lines meet at a nonanchor
point in a five-anchor configuration. If they did, their
anchor sets would be pairwise disjoint: a shared anchor
would be their intersection instead. Each line needs at
least two anchors, requiring six distinct ones.
Thus new points have exactly the following possible
membership lists relative to the old labels:
- One existing anchor, one choice per distinct anchor.
- One exact pair of lines with disjoint anchor sets,
  one choice at their nonanchor intersection.
- Just one line \(\ell\), with
  \(q+1-m_\ell-c_\ell\) choices, where \(m_\ell\)
  counts its anchors and \(c_\ell\) counts other
  determined lines disjoint from its anchor set.
- No line and no anchor, with \(q^2+q+1\) minus the
  total of the preceding choices.

All quantities in these formulas are determined by the
old state and are integer polynomials in \(q\).
Each category determines all collinearities involving
the new point, because those are precisely membership
in a pair-line; if the old or new points coincide, the
label partition takes care of the dependent triple.
There are no other geometric invariants needed for
this one-point extension. The argument does not presume
that two five-point states with the same incidence data
are projectively equivalent.

Complete a fixed width-five decomposition to a 5-tree
when \(n\ge6\), by the same completion argument as in
Section 3, now using a \(K_5\) attachment clique.
If a new vertex has fewer than five prescribed earlier
neighbors, its earlier-neighbor clique lies inside some
existing \(K_5\): every clique of the constructed
5-tree extends to a maximal clique, of at least five
vertices. For the first five vertices fill all edges.
The cases \(n\le5\) can instead be exposed in order.
Use a rooted clique-bag tree for this completion:
each new maximal bag consists of a new vertex and
its five-parent clique and attaches to a previous
bag containing that clique. This gives the running
intersection property, because new-vertex addition
appends a leaf bag meeting earlier labels just in
the parent clique. Any observed pair or triple
belongs to at least one bag and can be assigned
to one such bag.

For a nonroot bag, condition on the exact boundary
points and compute the number of completions in its
subtree. By induction every child message depends
only on the abstract incidence state of its boundary.
The current bag exposes one new point, so use the
four classes of choices above, with at most five
old labels. Each new state determines the local
acceptances and all child boundary states.
Because subtrees share labels only along the bags'
intersections, choices of their internal labelled points
are independent in the counting sense. Consequently
the parent message is a sum of the explicit
polynomial transition counts times products of
child messages evaluated at their states.
The root bag has at most six labels; expose its
points successively from the empty set, with at most
five earlier labels at each step. This proves the
polynomial count by induction for every field.
States or child categories unrealizable at a given
\(q\) pose no exception: on any realizable state their
arrival has zero choices when unrealizable, so only
the correct messages for actually realized states
are used in the evaluation. One may tabulate formal
states with consistent pair-lines and ignore invalid
incidence patterns; each feasible transition lands in
this table.

The clique fill, a simplicial elimination ordering,
attachment-bag construction, and assignment of every
mark to a containing bag are polynomial-time operations.
The number of states is an absolute constant because
a separator has at most five labels. The univariate
polynomials have degree at most twice the number
of newly exposed labels: each transition contributes
degree at most two, and disjoint subtrees add these
bounds. Their formal coefficient bit lengths are
polynomial in the input: the coefficients of all
local polynomials lie in a fixed integer range,
and expanding the constant number of terms per
bag gives at most exponentially many bounded
local products, so each coefficient has at most linear bit length
in the number of bags. Bottom-up operations therefore
give the claimed polynomial bit bound. Equivalently
one may evaluate the recursions numerically at the
given binary \(q\). If raw rather than primitive
residue columns are desired, add one special zero
symbol (one choice); every nonzero projective choice
has \(q-1\) raw representatives. A pair or triple
containing the zero symbol is automatically dependent.
The same argument still gives a polynomial count, of
degree at most three times the number of labels.

### 6.2 A width-six mask with fixed-prime alternation

Take three basis labels \(E_1,E_2,E_3\) and an
anchor \(O_0\). Require all four triples of these
four labels to have nonzero determinant.
Over \(\mathbb F_q\) this forces an ordered
projective frame. In fact the first three representatives
are a basis, and the fourth has all three coordinates
nonzero in that basis, by the other three marked
determinants. Column rescaling and an invertible
linear change send them to \(e_1,e_2,e_3,(1,1,1)\),
uniquely as a projective transformation. Thus the
possible projective frames number
\(|\operatorname{PGL}_3(\mathbb F_q)|\).
There is no contribution from a rank-deficient
or coincident frame.

Add eight other value labels. For each of them
require its three determinants with pairs of the
basis labels to be nonzero. This imposes exactly
that all its coordinates are nonzero in the
normalized chart. The first can then be scaled
to one, so its ratios are \(u=x_2/x_1\),
\(v=x_3/x_1\), and \(w=v/u\).
For any two of these value labels, including
\(O_0\), one may force equality of their \(u,v,w\)
respectively by a determinant zero with \(E_3,E_2,E_1\)
respectively. This is just expansion by the
standard basis column; it means equality of the
relevant two-row ratio, not equality of all
three coordinates. The normalized anchor has all
ratios one.

For clarity the eight nonframe labels are
\(U_x,V_x,U_y,V_y,U_z,V_z,P,Q\).
For each \(s=x,y,z\) force
\[
  w(U_s)=w(O_0),\quad u(V_s)=u(O_0),\quad v(U_s)=v(V_s).
\]
At the freely charted value \(s=v(U_s)\) this
gives \(U_s=(u,v,w)=(s,s,1)\) and
\(V_s=(1,s,s)\). The three marks on \(P\) are
\[
          u(P)=u(U_x),\quad w(P)=w(V_x),
                              \quad v(P)=v(U_y),
\]
so \(y=x^2\). Those on \(Q\) are
\[
          u(Q)=u(U_y),\quad w(Q)=w(V_x),
                              \quad v(Q)=v(U_z),
\]
so \(z=x^3\). Force \(v(U_z)=v(O_0)\) with its
one remaining determinant. This yields \(x^3=1\).
All ordered ratios are forced once \(x\) is
chosen, and the column scales have already been
quotiented out by the projective chart.
No accidental coincidence of separately labelled
columns contributes a second assignment or is
forbidden unless explicitly marked.

Here is an explicit width-six decomposition of
the resulting primal graph. Consider first
just the graph of the ratio-comparison pairs
on the nine value and anchor labels.
Use the following five bags (labels short as
above):
\[
\begin{array}{lll}
 B_1=\{O_0,U_x,V_x,P\},&
 B_2=\{O_0,V_x,P,U_y\},&
 B_3=\{O_0,U_y,V_y\},\\
 B_4=\{O_0,V_x,U_y,Q\},&
 B_5=\{O_0,Q,U_z,V_z\}.
\end{array}
\]
Connect \(B_1-B_2\), \(B_2-B_3\), \(B_2-B_4\),
and \(B_4-B_5\).
Every listed comparison pair is contained in a
bag. Each of \(V_x,P,U_y,Q\) occurs on its
displayed connected run, \(O_0\) is in all,
and every other label occurs in a single bag.
Now append the three basis labels to **every**
bag. The unit frame triples and every single-column
coordinate guard are then contained in bags, as
are all comparison determinants with one basis
label. The largest bags have seven vertices.
This verifies the width upper bound for the
actual entire mask, not just the equality subgraph.

The exact number of labelled projective
realizations on these twelve labels is
\[
       |\operatorname{PGL}_3(\mathbb F_q)|\,\gcd(q-1,3)
          =q^3(q^2-1)(q^3-1)\,\gcd(q-1,3).                     \tag{14}
\]
At \(q=2^f\) the gcd is one for odd \(f\) and
three for even \(f\). The polynomial factor in
(14) never vanishes at such \(q\).
If a rational function in \(q\) agreed with
this count for all these field sizes, after
division by that factor it would equal one on
infinitely many \(q\), and hence be identically
one, which is false on the even subsequence.
The width is therefore **not** at most five
by Section 6.1, making it exactly six. The
same obstruction holds for the normalized
primitive probabilities or for unnormalized
raw counts (multiply or divide only by the
field-only polynomial factors). This proves
Theorem D. The ratio multiplication is the
one in the coordinate-two-minor dossier; the
new ingredient is the sharp comparison with
all five-label boundary states, and a verified
width-six determinant mask.

## 7. A three-column separator without orbit classification

At width three the needed mixed row minor valuations
are determined by four old depths, not by a classified orbit.

### 7.1. The mixed-row table

Let \(x_1,x_2,x_3\) be primitive, linearly independent
columns over the fraction field. With arbitrary row dimension
\(r\ge3\), put \(d_{ij}=v_\wedge(x_i,x_j)\) and
\(D=v_\wedge(x_1,x_2,x_3)\). Send the saturated lattice of
their three-dimensional span to \(O^3\oplus 0\) by an
integral automorphism. Such a basis extension exists over a
DVR since the quotient of \(O^r\) by its saturation is
torsion-free. The first three components of each \(x_i\)
are primitive, and \(D\) is their determinant valuation
in these coordinates. The distribution of a new raw
column \(w=(z,\mathbf u)\) remains a product of Haar
measures on \(O^3\) and \(O^{r-3}\).

To require content at least \(a\), all three new pair
depths at least \(S_i\), and all three new triple depths
at least \(T_{ij}\), the condition on \(\mathbf u\) is
componentwise divisibility to depth
\[
           \gamma=\max\bigl(0,a,S_i,T_{ij}-d_{ij}:i,ij\bigr).
                                                               \tag{15}
\]
For \(r=3\) the block is empty and costs nothing. Indeed in
each minor with a nonzero complementary contribution,
that contribution is one coordinate of \(\mathbf u\)
times a primitive parent component or an old two-wedge
coordinate. The complementary constraints factor from
the constraints on \(z\).

On \(z\in O^3\), the row groups and their thresholds are
\[
\begin{array}{c|c|l}
\text{row group}&\text{threshold}&\text{row description}\\ \hline
I&a&O^3\text{ in row coordinates}\\
H_i&S_i&\{h:h\cdot x_i=0\}\\
\ell_{ij}&T_{ij}&O(x_i\times x_j).
\end{array}                                                     \tag{16}
\]
The dot and cross notation here is the usual alternating
polynomial coordinate notation over \(O\); it needs no
positive quadratic form or division by two. Pair-test
two-minors give the full, saturated group \(H_i\):
a component \(x_{i,k}\) which is a unit gives the two
rows \(x_{i,k}e_j-x_{i,j}e_k\) for \(j\ne k\), which
are an \(O\)-basis. For \(\ell_{ij}\) use the unnormalized
row \(x_i\times x_j\), of content depth \(d_{ij}\).

For three row-group slots let \(\delta\) be the minimum
valuation of a determinant selecting **one** row per slot.
Slots may have the same group; then rows can still be
chosen independently in that group. The full table is
as follows; permutations do not change \(\delta\).
\[
\begin{array}{c|l}
\text{three slots}&\delta \\ \hline
I,I,I;\ I,I,H_i;\ I,H_i,H_j &0 \quad(i=j\text{ allowed})\\
I,I,\ell_{ij};\ I,H_a,\ell_{ij}&d_{ij}\\
I,\ell_{ij},\ell_{ik}&D\quad(j\ne k)\\
H_i,H_i,H_i&\infty\\
H_i,H_i,H_j&d_{ij}\quad(i\ne j)\\
H_1,H_2,H_3&\min_{i<j}d_{ij}\\
H_a,H_a,\ell_{ij}&D\ \text{if }a\notin\{i,j\};\
                                      \infty\ \text{otherwise}\\
H_a,H_b,\ell_{ij}&d_{ij}+d_{ab}\quad(a\ne b)\\
H_a,\ell_{ij},\ell_{ik}&D+d_{ai}\ \text{if }a\ne i;\
                      \infty\ \text{if }a=i\quad(j\ne k)\\
\ell_{12},\ell_{13},\ell_{23}&2D\\
\text{any repeated line group }\ell_{ij}&\infty.
\end{array}                                                     \tag{17}
\]
All quantities are literal integral ideals, including in
characteristic two. To check them, primitivity makes the
cross product of a basis of \(H_i\) a unit times \(x_i\);
thus a double \(H_i\) slot tests the evaluation of the
remaining row on \(x_i\). The ideal \(H_j(x_i)\) has
depth \(d_{ij}\) by the pair basis observation. For
\(H_a,H_b,\ell_{ij}\) at least one of \(a,b\) is
incident to \(ij\), say \(a\). Then varying \(h_a\)
makes \(h_a\times (x_i\times x_j)\) range over exactly
\(\pi^{d_{ij}}O x_a\); in the saturated plane basis,
its scalar is a unit multiple of the determinant
pairing with a vector of content \(d_{ij}\).
Evaluation by \(H_b\) gives the stated depth. For two
different line groups the shared index \(i\) gives the
integer identity
\[
      (x_i\times x_j)\times(x_i\times x_k)
                =\det(x_i,x_j,x_k)\,x_i .
\]
This gives the two-line entries with \(I\) or \(H_a\);
pairing with the remaining line gives \(2D\). With an
ambient row, the other rows need only have a primitive
wedge after removing their stated content. Two saturated
planes allow independent choices modulo \(\pi\) even if
equal, and a saturated plane permits a row independent
of the primitive direction of any line. With two ambient
rows only the content of the remaining row group matters.
These observations also account for every repeated slot.

For the three distinct \(H_i\), first suppose
\(m=\min d_{ij}>0\). All three points have the same
reduction and can be scaled so their first coordinate is
one in a common integral coordinate system. Write them
\((1,u_i,v_i)\). After these rescalings their two
coordinates agree modulo \(\pi^m\), so any determinant
of three \(H_i\) rows vanishes modulo \(\pi^m\).
A difference of \(u_i,u_j\) or of \(v_i,v_j\) has
valuation \(m\). Select the corresponding row
\((-u_i,1,0),(-u_j,1,0)\) or
\((-v_i,0,1),(-v_j,0,1)\) on those two slots, and
the perpendicular-coordinate row on the third slot.
The determinant is the chosen difference up to sign.
For \(m=0\), two of the planes are distinct modulo \(\pi\).
Fix a nonzero reduced vector \(h\) from the third
plane. If all determinants against the first two planes
were zero, choose a vector in the first plane outside
\(\langle h\rangle\): the second plane would have to
be the plane they span. In particular it contains
\(h\). A choice in the second plane outside
\(\langle h\rangle\) then forces the first plane to
lie in that same plane, a contradiction. This establishes
the minimum in all characteristics.

Let \(E\) be the maximum of the sum of the three
slot thresholds minus \(\delta\), over finite entries
of (17), allowing all group choices in (16).
Then the exact **raw** cumulative probability is
\[
                         q^{-E-(r-3)\gamma}.                   \tag{18}
\]
To see the finite-index formula, take any
\(J\ge\max(a,S_i,T_{ij})\).
In row coordinates form the lattice spanned by the row groups
multiplied by \(\pi^{J-\text{threshold}}\);
it contains \(\pi^J O^3\), using \(I\).
If its invariant exponents are \(e_1,e_2,e_3\), its
annihilator modulo \(\pi^J\) has normalized size
\(q^{-3J+\sum_i e_i}\), by Smith form.
The sum of the \(e_i\) is the minimum valuation
among its three-row determinants, equal to
\(3J-E\) by multilinearity. Equation (15) handles
the independent complement and proves (18).
In particular the original, unnormalized line
content is used once, not silently subtracted.
Taking the difference \(a=0\) minus \(a=1\),
dividing by \(1-q^{-r}\), and taking the six
ordinary finite differences gives the exact
primitive kernel for the three new angles and
three new triple depths.

The separator law does not follow from classifying
orbits by those four invariants: that classification
would be false.
For example over \(\mathbb Z_5\) take
\[
 x_1=e_1,\qquad x_2=e_1+5e_2,\qquad
 x_3=e_1+5t e_2+25e_3,\quad t=2,3.
\]
Both choices have \(d_{12}=d_{13}=d_{23}=1,D=3\).
An allowed transformation taking the first two
projective columns to themselves sends their
representatives to unit multiples with factors
\(u,v\) satisfying \(u\equiv v\bmod 5\).
Modulo \(25\), the image of the third column
has first coordinate \(u+t(v-u)\), second
coordinate \(5tv\), and all other coordinates zero.
Its normalized second coordinate is still \(5t\bmod25\).
Thus the two ordered triples are not in the same
orbit, but the conditional probabilities (18) agree
for every set of thresholds.

### 7.2. Gluing at width three

Complete to a 3-tree by the clique-elimination argument
of Sections 3 and 6.1. For the initial triangle use
Section 2, with triple depth \(b+\omega\). At every
attachment to a parent triangle, (18) computes the
exact child law given all preceding columns and depends
only on the old pair and triple depths. It produces
all six new depths. Independent parent columns hold
almost surely; unrealizable latent profiles can be
summed as the earlier exact mass is zero.

Expand into lower tails and choose the maximizing or
minimizing terms in (15)–(18) and the initial kernel.
Finite differences and strict integer inequalities merely
shift constants. Each disjoint choice gives a rational
polyhedron with affine weights, also after adding the
common \(L\) and zero guard inequalities of Section 4.
Every local cost is nonnegative on the polyhedron, so its
slope along a recession ray is nonnegative. If the earliest
increasing depth is in the initial triangle, Section 3
gives positive slope. Otherwise the old depths have zero
slope at its attachment: the choices \(I,I,H_i\) and
\(I,I,\ell_{ij}\) lower bound the cost by \(S_i\) and
\(T_{ij}-d_{ij}\) respectively, giving positive slope
for an increasing new depth. With a threshold mark a
nonzero recession ray cannot increase only \(L\).
Thus Section 4's lattice-point shift-module argument
gives residue-uniform rationality. Raw joint contents
factor by (10), and with no threshold the common-level
coefficients are constant.

There are \(O(n)\) latent coordinates and every
comparison or guard row has absolutely bounded Euclidean
length, including after replacing the initial \(D\)
by \(b+\omega\). Cofactors of independent active rows
give the primitive extreme directions, also on a
lower-dimensional cone. Hadamard's inequality bounds
their coordinates by \(C^{O(n)}\) for an absolute \(C\).
Thus grading exponents and cost slopes are at most
\(O(rn) C^{O(n)}\); this is not a degree-two bound
for width three.

### 7.3. The same state is insufficient for four old columns

This is a precise local boundary for the full wedge
profile as separator state, not a claim that all
width-four counts fail to be uniform. Work in \(O=\mathbb
Z_5\) with \(\pi=5\). For \(b=1\) or \(2\), use the four
ordered primitive columns
\[
       (1,0,0),\quad (1,\pi,0),\quad (1,0,\pi),
                                          \quad (1,\pi,b\pi).
\]
All six pair angles are one, since the reductions of the
four two-dimensional affine slope vectors are distinct.
All four triple depths are two: divide the two slope
coordinates by \(\pi\), and check that the determinants
of the four triples of the points
\((0,0),(1,0),(0,1),(1,b)\) are units at \(5\).
Thus their entire old wedge profile is identical.

For a primitive new column, require just the two triple
depths on old pairs \(12\) and \(34\) to be at least two.
After dividing the two line rows by \(\pi\), the first
has reduction \((0,0,1)\), the second has reduction
\((0,1-b,1)\), up to units/signs. They have rank one
at \(b=1\) and rank two at \(b=2\). The exact angular
probabilities are therefore respectively
\[
             \frac{q^2-1}{q^3-1}
                 \quad\hbox{and}\quad
             \frac{q-1}{q^3-1},\qquad q=5.
\]
With all old pair and triple positions present in the
mask, the primal graph is \(K_5\), of width four.
Hence at four parent labels one cannot propagate the
same state even with all their pair and triangle depths.
This does not preclude a richer width-four separator
profile or uniformity by a different method.


### 7.4. Full deep uniformity fails at primal width four

Here is a local-contact cylinder with nonuniform counts
in every row dimension \(r\ge3\), already across
extensions of residue characteristic three.
Use five old primitive columns \(O,X,Y,A,B\).
Require each of their ten pair angles to be exactly
one, and the triple \(O,X,Y\) to have depth exactly two.
For each of the following five pairs of disjoint
old edges introduce one new primitive column, its
tester:
\[
           OX\mid YA,\quad OY\mid XB,\quad OB\mid XA,
                       \quad OA\mid YB,\quad XY\mid AB .
\]
Require both triples consisting of a tested edge and
its tester to have depth at least two. Require the
tester to have angle zero with one endpoint of its
first tested edge. There are no further marks.
The five old columns form a \(K_5\). Join one
bag consisting of the four involved endpoints and
the tester to the bag of all five old columns, for
each test. All marks including the five zero guards
are covered, and each column's bags are connected.
The resulting primal width is exactly four, since
there is a \(K_5\) and every bag has size five.

Let \(k=O/\pi O\), put \(d=r-1\), and write
\(Q_r=(q^r-1)/(q-1)\) for the number of projective
residue points in \(r\) rows. Condition on \(O\) and
send it to \(e_1\). The four other old columns have
the same reduction as the anchor projectively, an
event of probability \(Q_r^{-4}\).
Their first coordinates are units under this event.
Divide each column by its first coordinate, writing
it as \((1,\pi u_i)\) with \(u_i\in O^d\).
The four tangent vectors \(P_i=\bar u_i\) are then
independent uniform elements of \(k^d\): conditional
on any first coordinate unit, the other coordinates
are independent Haar in \(\pi O\), and division by
that unit preserves Haar. The tangent vector at \(O\) is zero.
The ten old wedge conditions say precisely that the
five \(P_i\) are distinct, since the first-row minors
are their coordinate differences times \(\pi\) and
the remaining minors are already divisible by \(\pi^2\).
The triple's depth is exactly two if and only if
\(P_X,P_Y\) are independent: subtract the first
column from the other two and divide each by \(\pi\).

Use \(P_X,P_Y\) as a basis of their tangent plane.
The first two tested parallels \(OX\parallel YA\)
and \(OY\parallel XB\) force \(P_A=(t,1)\) and
\(P_B=(1,s)\) within that plane. The directions of
\(XY\) and \(AB\) are \((-1,1)\) and
\((1-t,s-1)\), so the last parallel forces \(t=s\).
Now \(OB\parallel XA\) means that \((1,t)\)
and \((t-1,1)\) are parallel, exactly when
\(t(t-1)=1\). The \(OA\parallel YB\) test gives
the same equation. Every root of \(t^2-t-1\)
has \(t\ne0,1\); the five old slopes are then
distinct and every tested edge is nonzero.
Conversely a root makes the two directions agree
in each of the five tests.
These are the parallelisms of a classical affine
pentagon (cyclic order \(O,X,A,B,Y\)); the local
depth realization is the point here, not the
pentagon's equation.

Let \(R(q)\) be the number of roots of \(t^2-t-1\)
over the residue field. For each ordered independent
pair \(P_X,P_Y\), there are exactly \(R(q)\) possible
pairs \(P_A,P_B\). The cylinder probability is
\[
             R(q)\ \frac{(q^d-1)(q^d-q)\,q^5}
                             {q^{4d} Q_r^9}.
                                                               \tag{19}
\]
The factor \(q^{-4d}\) is the probability per four
tangent choices; the five testers contribute
\((q/Q_r)^5\) and the old projective residue event
contributes \(Q_r^{-4}\). No higher digits are
constrained. At \(q=3^f\), the discriminant \(5\)
is \(2\) in the prime field, so the polynomial is
separable and irreducible over \(\mathbb F_3\).
It has zero roots for odd \(f\) and two for even
\(f\). Thus (19) cannot be rational in \(q\) even
when \(q\) is restricted to these extensions:
vanishing at infinitely many of them forces a
rational function to vanish identically.
This is a statement about residue size, independent
of the characteristic or ramification of the local
field itself.

This obstruction is also an obstruction to a
uniform joint angular generating function. A
finite contact cylinder with thresholds and exact
marks is a finite linear combination of events
fixing specified depths and ignoring some marking
variables, by taking complements of finitely many
small values. Therefore a law given by a single
rational function in \(q\) and its marking variables
would make this probability rational in \(q\).
One can justify the specialization at an ignored
variable \(Z=1\) by taking the limit along
\(0\le Z<1\) with the other variables strictly inside
the unit interval. The probability series is bounded
there and converges by monotone convergence, so the
rational expression has no pole there after removing
removable factors. Any pole along \(Z=1\) persisting
over the generic field in \(q\) would persist for
all but finitely many \(q\) and for an open set of the
remaining real variables, a contradiction. Extraction
of the finitely many coefficients in the other
variables at zero then stays rational in \(q\).
The raw joint law could not be residue-uniform
either, because (10) is an invertible residue-only
factor. This example uses exact positive marks at
two unequal depths. It does not assert a width-four
obstruction when all positive lower bounds must be
one common \(L\) and all other marks must have depth
zero.

## 8. Boundary of the conclusions

The width-two kernel uses an actual primitive pair
orbit. At width three full profile closure is a
conditional measure assertion, not an orbit
classification, and fails for the same state at
width four. We observe full wedges, not individual row minors.
Uniformity does not bound the number of regions needed
in a proof. Primitive columns need not have every entry
a unit. Equation (10) handles raw joint laws, not the
half-integral common thresholds after adding contents.
The first-layer result concerns three rows. The restricted
common-level law at width four and above is not decided.
See UPSTREAM.md for sources and related scopes.
