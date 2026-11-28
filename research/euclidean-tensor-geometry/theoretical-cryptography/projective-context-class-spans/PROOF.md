# Projective observation fibres by exterior contexts and class spans

For an observation that keeps only a vector's direction, equality is
not a linear quotient of the intermediate values. A subspace of
vectors interchangeable with one actual value can include synthetic
vectors whose projective behaviour is not preserved when two such
vectors are used simultaneously. We give a different compiler:
store the span of the **actual members** of each class, and use exterior
contexts to identify the class.

## 1. Model, promise, and result

Use finite commutative unital rational algebras with explicit
multiplication tables to describe the variable domains. A label is a
complex character; tuples at a bag are characters of the reduced bag
tensor algebra. A supplied tree of bags has the running-intersection
property. Local constraints test supplied elements of their assigned
bag algebras for zero at the chosen labels. Under a feasible
configuration, evaluate an explicit occurrence tree of local
vector constants, linear maps and bilinear maps, with coefficients
specified in those bag algebras. As in the exact vector model, the
export of each child enters its parent bag once. Bag projections make
disjoint choices of compatible finer labels, and pullbacks simply
read a coarser label at the restriction. Each configuration is one
run; shared subcomputations which would use one occurrence twice
are not included. This covers ordered noncommuting matrix products
(including singular factors) followed by a vectorization or a
linear readout.

Assume the final vector \(F(x)\) is nonzero at **every** feasible
configuration x. The observation is its line \([F(x)]\), over
the complex numbers, so nonzero scalar multiples are identified.
Let r be the number of distinct final lines, unknown in advance.
Let d be the maximum ambient coordinate dimension, A the maximum
dimension of the reduced bag algebras, and L the explicit input
bit size (including the occurrence tree). There is a deterministic
algorithm with bit cost polynomial in
\[
 L,\ A,\ d,\ \max(1,r^q),\qquad q\le \tbinom d2
\]
which constructs all projective fibres as an acyclic disjoint
union/product representation, together with their exact counts and
ranked retrieval. Here q is a computable maximum rank of restricted
exterior context rows. In particular, for fixed d it is output
sensitive without a supplied r, without a common small coefficient
field, and without a reality restriction. Empty feasible sets are
handled by the ordinary existence pass. In the nonempty one-class or
rank-zero cases the convention \(r^0=1\) is appropriate.

The zero-free promise is a condition on feasible runs in the given
model. One can also supply local constraints excluding exactly the
undesired zero configurations, if they fit the specified bags.
This theorem does not test an arbitrary hidden zero-sum condition.
Counting directions after discarding hidden zeros has a known
#SubsetSum obstruction already for scalar additive observations.

## 2. Exterior row spaces over the boundary algebra

Trim nonextendible states and obtain the inside spans \(U_t(s)\) at
each stage t and live label s by the deterministic finite-algebra
submodule method of the vector compiler: construct local spans inside,
trace whole modules across projections, and extend scalars across
pullbacks. At a fixed state, all actual interior choices combine
with every actual exterior completion of that state. Substitution
at the hole in an exterior completion gives a linear map \(C\)
from the stage coordinate space into the root coordinate space.
Since the observed full vector is promised nonzero, every reachable
X at this state has \(CX\ne0\), for every such C.

Let \(W_t(s)\) be the span of all rows of \(\Lambda^2 C\), restricted
to \(\Lambda^2 U_t(s)\). These spaces are effective. Double the
observation computation: constants become \(v\otimes v\), linear
gates become tensor squares, and a bilinear map f is doubled with
the input copies reordered so that its output on actual children
is \(f(X,Y)\otimes f(X,Y)\). Apply the outside row-module computation
to this doubled tree. As its final readout take the linear map
from the tensor square of the original output to its exterior
square, \(u\otimes v\mapsto (u\wedge v)/2\). At an intermediate stage
restrict the resulting row space to the embedded alternating
subspace via \(u\wedge v\mapsto u\otimes v-v\otimes u\).
A genuine context on the doubled operands is \(C\otimes C\) followed
by that final readout, because the sibling is the square of a true
sibling from the same run, not two independently chosen siblings.
This gives exactly the rows of \(\Lambda^2 C\). Although a doubled
actual root vector has zero final alternating projection, the
backward span method computes rows on the **whole ambient stage
space**, so this does not erase the rows on alternating inputs.
Linearly restrict to \(\Lambda^2 U_t(s)\) at the end. These
computations are polynomial in the maximum dimensions, the bag
tables and the original input, since doubling squares the dimensions
and the maps are explicit tensor products. The submodule bit bound
for arbitrary complex inputs applies. Set
\(q_t(s)=\dim W_t(s)\), \(q=\max q_t(s)\).

For X reachable at the stage define its carrier
\[
 \mathcal L_X=\{Z\in U_t(s):w(X\wedge Z)=0\text{ for every }w\in W_t(s)\}.
\]
This is a linear subspace, given by exact equations. For two
reachable X and Y, the following are equivalent: their carriers
are equal; \(Y\in\mathcal L_X\); all completed observations satisfy
\([CX]=[CY]\). Indeed the wedge is zero exactly when the two
vectors are collinear, and both of these vectors are nonzero for
every C. When their directions agree, the linear conditions
\(CZ\in\operatorname{span}(CX)\) on a third vector Z are precisely
the same. Thus equality of carriers is equality of the intended
contextual class. Synthetic Z belonging to a carrier need **not**
have nonzero outputs in every context, nor can synthetic carriers
be used as actual run values.

The number of classes at the label is at most \(r^{q_t(s)}\).
Choose a subcollection of at most \(q_t(s)\) genuine contexts whose
exterior rows span the same \(W_t(s)\) (add one only when its rows
raise rank). The tuple of their completed projective directions
identifies the same classes, since equality of the tuple is
equivalent to annihilating the spanning exterior rows.
Each entry is a true final direction and has at most r choices.
The algorithm need not find these genuine contexts; the exact
submodule construction suffices to evaluate carrier equations.

## 3. Compiling with actual-member spans

In addition to its carrier, store for each nonempty class the subspace
\(\mathcal A\) spanned by the actual inside vectors of runs in that class
and a disjoint derivation DAG for those runs. At a feasible labelled
constant both carrier and span are computed directly.

At a bilinear stage take a compatible pair of child classes.
Holding a genuine run on one side fixed, equivalent runs on
the other side have equal directions after every parent exterior
completion, since this fixing is a true child context. One can
then replace the other run as well. Thus **all** outputs of actual
pairs of this class pair lie in one parent class, whatever its
amplitude. Their linear span is
\[
 B=\operatorname{span}\{f(u,v):u\in\mathcal A_{\rm left},
                                      v\in\mathcal A_{\rm right}\}
\]
by bilinearity, and it is enough to compute images of pairs of
basis vectors. Define a carrier for this piece by
\[
 \mathcal L(B)=\{Z\in U_{\rm parent}:w(b\wedge Z)=0
                 \ \text{for every }b\in B,\ w\in W_{\rm parent}\}.
\]
This is exactly the carrier of the common actual parent class:
for any parent context C the image of B is a line, namely the
common output direction. It is not the zero subspace because
the class pair is feasible and some actual inside pair maps
to a nonzero root vector. Equivalently the displayed equations
may be tested just on a basis of B. This is the step that
avoids picking a synthetic representative that could disappear
or point the wrong way after a bilinear join.

Unary maps act on the class span, and label projection and
pullback carry the class span using the stated label semantics.
For each of these pieces compute its new carrier at the recipient
label, using the same formula. True outside replacements remain
legal in the receiving context, so an input class cannot split
within that piece. After grouping pieces of equal carrier, sum
their spans to obtain the full actual span of that class. The
required exact summation over possibly different number fields
is justified next. Counts and ranked witnesses are maintained
by the disjoint union/product rules: different piece names
remember either their child classes or their chosen finer label.
No field trace or linear combination contributes a new run.
At the root the only context is the identity, so its carrier
inside U is the actual output line. The root groups are the
desired fibres.

## 4. Algebraic compactness and trace merging of spans

A stored class datum consists of its boundary label and canonical
RREF bases of its carrier and actual span in the original stage
coordinates. Fix a rational choice of primitive element for the
finite boundary algebra by the usual small-integer combination
separating its characters. The embedded label is its selected
complex root. All data definitions are Galois equivariant:
the same rational constraint and all evaluation maps commute
with conjugation, the two spans and the carrier are therefore
sent to the corresponding objects at the conjugate label, and
canonical elimination uses only zero tests and a fixed coordinate
ordering. A combined tuple of label, carrier and actual span
has at most \(A r^q\) distinct conjugate tuples. More precisely,
the actual-span coordinates already belong to the field K
generated by the label and the carrier: every automorphism fixing
these permutes the actual members of that class. Their complex
span and its canonical basis are unchanged. A number fixed by
all automorphisms of the algebraic closure over K is in K.

The coefficients of these canonical data have bounded absolute
logarithmic Weil height even before invoking their small degree.
To see this, choose a common rational integral scale for
coefficients of all supplied maps and the effective U/W row
modules (in their finite stage tables). Actual vectors use each
local occurrence at most once. Their coordinates multiplied
by a common scale of polynomial logarithmic size are algebraic
integers, and all conjugates have logarithmic magnitude polynomial
in L,A,d, by the expansion of an explicit tree product. Coefficients
of the carrier's linear equations are obtained from actual X
and bounded U/W coefficients by polynomially many additions and
multiplications of bounded degree. RREF or nullspace bases are
ratios of minors (followed if needed by a basis change and
canonical row reduction). All those minors can be taken as
determinants of polynomial size of coefficients of bounded
height; alternatively use the integral scale and bound their
conjugates by factorial times a product of coefficient bounds.
For the actual-class span, choose at most d actual vectors
spanning it and take their pivot minors; the same estimate applies,
even if those vectors generate an enormous hidden field. In both
cases the inequalities \(h(a/b)\le h(a)+h(b)\) for b nonzero, and
\(h(a+b)\le h(a)+h(b)+\log2\), show the bounded height of every
canonical coordinate. Here h of an algebraic integer is bounded
by the log of the largest of 1 and its conjugate magnitudes,
and the height inequalities follow from the local triangle
and product formulas.

The resulting degree and height bounds give polynomial-bit
compact field representations. Indeed for an algebraic coordinate
of degree D and logarithmic Weil height H its primitive minimal
polynomial has coefficient bits \(O(D(H+1))\): its leading
coefficient times the product of the maxima of 1 and its conjugate
magnitudes is its Mahler measure, and the coefficient estimates
follow by elementary symmetric sums. Multiplying such a coordinate
by the leading coefficient gives an algebraic integer, so a common
product scale works for all class coordinates. A separating small
integer linear combination of the scaled coordinates gives a
primitive element for the joint field, with bounded logarithmic
conjugate magnitudes. Its trace pairing in the power basis expresses
the scaled coordinates with polynomial bit length by determinant
bounds. These are the standard compact-field operations of the
vector compiler; constructing them in a known work field uses
linear algebra, rational polynomial factorization and complex
root isolation. The search for the primitive combination uses the
work-field dimension and not a given r. A single gate outcome
uses only the compositum of the labelled boundary field and
at most two currently stored child fields, of polynomial dimension
in \(A r^q\). Equality of two carriers uses only a pair of such
work fields, again polynomial.

There may be many different work fields producing pieces of the
same parent class. They must not be multiplied together for a
single large elimination. Fix the field K of its label and
carrier as above, embedded in the algebraic closure, with an
explicit primitive element expressed in their coordinates.
After grouping by exact equality, each piece is represented
over some small field E and contains those label and carrier
coordinates, so contains that same embedded K (compute its
primitive generator by the identical expression in E).
Suppose \(B_E\) is the E-linear subspace formed by the basis of
this piece. Take its **whole-module** trace to K:
for every E-basis vector b of the subspace and every K-basis
element a of E, include \(\operatorname{Tr}_{E/K}(ab)\)
coordinatewise. Their K-span, after extension to C, is the
sum of the conjugate piece spans over all embeddings of E
fixing K. This is the same trace-of-module identity as for
finite boundary algebras, by splitting E over C over the
fixed embedding of K. Every such conjugate is contained in
the full actual-class span: the embedding of E extends to
the algebraic closure, fixes the label and carrier, and sends
the actual runs yielding the piece to actual runs of that
same class. The sum contains the original piece span as well.
Summing these trace images over the pieces therefore gives
exactly the required full span over K. One can test independence
and retain a subset of the original trace columns as a basis
until final normalization; no new field is needed to add
pieces and intermediate coefficient sizes stay polynomial.
As usual the deterministic field-trace calculation is rational
linear algebra relative to the supplied K embedding, using
the small explicit E and K bases.

We never need the raw vectors to build compact data: compute
the piece using child bases in its current work field, solve
for its carrier there, recompress label+carrier for the class,
and merge via the just-proved trace procedure. Its finished
actual-span basis enjoys the uniform height bounds already
proved. Since there are at most \(r^q\) classes per label,
the quadratic pair enumeration, exact comparisons and
polynomial-dimensional field operations are polynomial in
\(L,A,d,\max(1,r^q)\). Counts have polynomial bit length from
the logarithm of the total number of configurations. At a
union gate use exact block sizes; at a product split the rank
by quotient/remainder. This retrieves any requested run,
including singletons, without searching dead configurations.
No range estimate or approximate comparisons are used.

## 5. Why one cannot just use synthetic carrier lifts

Here is a small independent real example. Two children each
choose one of the three standard basis vectors \(e_1,e_2,e_3\),
the root bilinear map has output dimension two, and its table
on basis vectors is
\[
 \begin{pmatrix}
 (1,0)&(0,1)&(1,1)\\
 (0,1)&(1,1)&(1,0)\\
 (1,1)&(1,0)&(1,0)
 \end{pmatrix}.
\]
Every true output is nonzero. The carrier of \(e_1\) on either
side contains \(u=e_2-e_3\) as well as \(e_1\); its actual class
contains only \(e_1\). For \(z=e_1+2u\), the root output with z
substituted on either side and any *actual* opposite choice
is a nonzero multiple of the appropriate output with \(e_1\).
But substituting z on both sides gives \((-3,4)\), not the
direction of \(f(e_1,e_1)=(1,0)\). Thus even a synthetic
lift preserving all directions **and** nonzero outputs against
actual siblings can fail in simultaneous substitution. The
actual-member span calculation avoids that inference.

For zero vectors the wedge test connects zero to every
direction. In particular simply declaring that zero vectors
are discarded after this compilation would change the fibre
counts. The separately studied projective pencil/real moment
theorems address different assumptions on additive coordinates
and do not supply a hidden-zero removal operation here.
