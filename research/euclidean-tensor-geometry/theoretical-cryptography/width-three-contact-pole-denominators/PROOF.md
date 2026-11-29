# Unbounded pole denominators at primal treewidth three

Let \(O\) be a nonarchimedean local integer ring with
uniformizer \(\pi\), residue field of size \(q\), and
valuation \(v(\pi)=1\). Use independent additive Haar
columns in \(O^3\), each conditioned to be primitive.
Write \(d_{UV}=v_\wedge(U,V)\) for the minimum valuation of
their two-coordinate minors, and \(D_{UVW}=v\det(U,V,W)\).
Primitivity means nonzero reduction, not that every entry
is a unit. A mask requires some of these quantities to be
zero and others to be at least one common integer \(L\ge1\).
Every marked pair or triple is a clique of its primal graph.

**Theorem.** For every integer \(m\ge2\) there is a finite,
effectively constructible mask of primal treewidth at most
three such that
\[
               \sum_{L\ge1} \Pr(\text{mask at }L)T^L
\]
has a genuine positive real pole \(T=q^\rho\), for all
sufficiently large residue sizes \(q\). Here \(\rho>0\)
is a rational number with reduced denominator exactly
\(2^m\), independent of \(q\). The mask is also
independent of \(q\). The pole need not be the first one
on the positive axis. There is also a mask with the
reduced denominator exactly three.

In particular the primitive width-two degree-two pole bound
in the [preceding contact theorem](https://github.com/mxym/math/tree/01370df2ee9763d13b16739e4e6509c5fbe3649e/research/euclidean-tensor-geometry/theoretical-cryptography/two-width-thresholds-three-column-contacts)
does not extend to width three, even with one threshold
and only zero guards. It is not enough to exhibit an extreme
ray of a signed summation partition: such apparent poles
can disappear. Here a projected ray is first exposed in a
positive, independently weighted series. Its actual pole
then survives a suitable specialization implemented by
ordinary extra marked leaves.

## 1. Three small tests using actual columns

The angles \(d_{UV}\) of primitive columns obey the
ultrametric rule that the two smallest of the three angles
of a triangle agree. In fact \(d_{UV}\ge j\) means that their
primitive reductions modulo \(\pi^j\) are unit multiples,
an equivalence relation for each \(j\ge1\). The same
rule holds for all angles capped at \(L\).

Put \(U=e_1\) by an integral basis change, and write
\(V=(v_0,\pi^d v')\), with \(v'\) primitive in \(O^2\) and
\(d=d_{UV}\). The normalized projected direction of \(V\)
from \(U\) means the projective direction of \(v'\).
Given another old column \(W\) with angle \(d'\) to \(U\),
the two normalized projected directions have angle
\[
                         D_{UVW}-d-d'.                       \tag{1}
\]
Indeed the determinant is the wedge of the two projected
vectors, and they lose exactly the two indicated radial
factors. This proves also \(D_{UVW}\ge d+d'\) at any
shared vertex. We may disregard dependent columns or
triples of infinite valuation, which are Haar-null.

For a fresh tester \(Z\), the zero angle guard \(d_{UZ}=0\)
makes its projected vector primitive in \(O^2\). The mark
\(D_{UVZ}\ge L\) then means that its projected direction
belongs to the projective ball of depth \((L-d)_+\) about
the normalized direction of \(V\), where \(x_+=\max(x,0)\).
A depth zero ball is the entire projective space. Two such
balls intersect if and only if their centers agree to the
smaller depth; the result of a nonempty intersection is the
smaller ball by inclusion. We will use three tests:

1. A **shift test at \(U\) on \(V,W\)** uses one fresh \(Z\):
   \[
             d_{UZ}=0,\qquad D_{UVZ},D_{UWZ}\ge L .
   \]
   It is feasible if and only if
   \[
                    D_{UVW}\ge L+\min(d_{UV},d_{UW}).          \tag{2}
   \]
   If both old angles are below \(L\), this is (1) and
   the ball intersection criterion. Otherwise (2) follows
   already from \(D_{UVW}\ge d_{UV}+d_{UW}\),
   and a single remaining ball is nonempty.
   This test attaches a four-label bag to the old triangle.

2. An **independence test at \(U\) on \(V,W\)** uses
   two fresh testers \(Z_V,Z_W\):
   \[
         D_{UVZ_V},D_{UWZ_W}\ge L,\qquad D_{UZ_VZ_W}=0 .
   \]
   The last mark forces two primitive projected vectors
   with independent reductions. If both old angles are
   below \(L\), the test is feasible if and only if their
   normalized directions differ modulo \(\pi\), that is,
   \(D_{UVW}=d_{UV}+d_{UW}\). If one or both angles are
   at least \(L\), an unconstrained tester can take an
   independent residual direction. The bags
   \(\{U,V,W,Z_V\}\), \(\{U,W,Z_V,Z_W\}\), in a path
   attached by the first to the old triangle, cover the test.
   Consequently an independence test at \(U\) always
   gives the capped equality
   \[
      \widehat d_{VW}=\min(\widehat d_{UV},\widehat d_{UW}),
                  \qquad \widehat d_{IJ}=\min(d_{IJ},L).        \tag{3}
   \]
   For two active balls equality follows by subtracting the
   old projective points if their angles tie, as follows.
   If the tied angle \(d\) is positive, normalize their
   first coordinates to one and subtract their projected
   vectors: normalized distinct directions preclude
   cancellation at depth \(d\). If \(d=0\), equal residual
   projective points would give proportional projections
   modulo \(\pi\), contrary to independence. Unequal
   angles and all saturated cases follow from the
   ultrametric rule.

3. A **double independence test across \(U,V\) on \(W\)**
   consists of an independence test at \(U\) on \(V,W\)
   and one at \(V\) on \(U,W\), with separate fresh
   testers. It always gives
   \[
                      \widehat d_{UW}=\widehat d_{VW}
                                      \le\widehat d_{UV}.     \tag{4}
   \]
   This follows directly from (3) for the two anchors.
   In particular, if it is combined with \(D_{UVW}\ge L\),
   it gives
   \[
                       \widehat d_{UV}+\widehat d_{UW}\ge L.    \tag{5}
   \]
   If both angles in (5) are below \(L\), use the
   exact determinant from the first test; otherwise the
   inequality is automatic.

All these tests are literal original pair and triple marks.
No comparison of two depths is itself an observed mark.

## 2. The path of modules

Use an anchor \(A\). In module \(i\), \(1\le i\le m\),
use fresh \(B_i,C_i,D_i,E_i\) and two bags
\[
              \{A,B_i,C_i,D_i\},
                  \qquad \{A,C_i,D_i,E_i\}.                    \tag{6}
\]
Include the following tests; those belonging to different
items have disjoint fresh testers.

- An independence test at \(A\) on \(B_i,C_i\).
- A shift test at \(C_i\) on \(A,D_i\) and a shift test
  at \(C_i\) on \(B_i,D_i\).
- A double independence test across \(A,C_i\) on \(E_i\).
- A double independence test across \(C_i,D_i\) on \(E_i\),
  and the ordinary mark \(D_{C_iD_iE_i}\ge L\).
- The bridge triangle \(A,B_i,C_{i+1}\) has the
  ordinary mark \(D_{AB_iC_{i+1}}\ge L\) and an
  independence test at \(A\) on \(B_i,C_{i+1}\).

For the path, \(C_{m+1}\) is one more column, with
\(d_{AC_{m+1}}=0\). Connect the principal bags
\(\{A,B_i,C_i,D_i\}\) in a path with the bridge
bag \(\{A,B_i,C_{i+1}\}\) inserted between modules
\(i\) and \(i+1\); the last bridge is a leaf when
\(i=m\). Attach each second bag in (6) to the first,
and all tests to the corresponding triangles as
in Section 1. This is a tree decomposition of
width three: the consecutive intersections on the
path are \(\{A,B_i\}\) and \(\{A,C_{i+1}\}\);
the other intersections contain each old label
exactly along the required connected bags. The
terminal guard is in the last bridge. Testers
appear only in their own attached bags.

Here are the capped quantities used to weight the event:
\[
 \begin{split}
     a_i&=\widehat d_{AC_i},\qquad b_i=\widehat d_{AB_i},
       \qquad c_i=\widehat d_{C_iD_i},\\
     e_i&=\widehat d_{C_iE_i},\qquad h_i=\widehat d_{B_iC_i}.
 \end{split}                                                   \tag{7}
\]
The terminal convention is \(a_{m+1}=0\). Each
of these five labelled pairs per module belongs
to a bag in (6) and may carry new single-test
leaves later without increasing the width. They
need not already be pair marks.

## 3. The exposed profile

Every realization of the base event satisfies
\[
  h_i=\min(a_i,b_i),\quad e_i\le a_i,\quad e_i\le c_i,
       \quad e_i+c_i\ge L,\quad a_{i+1}+b_i\ge L.               \tag{8}
\]
The first is (3), the next two and the fourth are
(4) and (5) respectively, and the last uses the
independence test and determinant on the bridge.
All use capped depths, so (8) holds even when
some tests are inactive.

Normalize features by \(L\) and for this paragraph
write \(L=1\) for the inequalities on normalized values.
On the supporting equalities
\[
       h_i=e_i=a_i,\qquad b_i+a_{i+1}=1,\qquad c_i+e_i=1,        \tag{9}
\]
we have \(a_i\le1/2\) by \(e_i\le c_i\). Then
\[
                             2a_i+a_{i+1}\le1.                 \tag{10}
\]
This assertion applies equally to limiting normalized
profiles of feasible integer realizations. For
\(a_i=0\) it follows from \(a_{i+1}\le1\); for
\(a_{i+1}=0\) it follows from \(a_i\le1/2\).
Otherwise \(a_i,b_i,c_i<1\) by (9) and the positive
assumptions. For such limits the three corresponding
actual angles are below the integer cutoff for
all sufficiently large \(L\).
In that unsaturated region (3) gives \(h_i\le a_i\),
with all these angles uncapped, and the
independence test at \(A\) gives
\(D_{AB_iC_i}=a_i+b_i\) in actual integer depths.
In the quotient plane at \(C_i\) the normalized
directions of \(A\) and \(B_i\) therefore have
angle \(b_i-h_i\) by (1). The two shift tests
mean that the direction of \(D_i\) agrees with
these to depths at least \(L-\max(a_i,c_i)\)
and \(L-\max(h_i,c_i)\), respectively. Thus
\[
                     b_i-h_i\ge L-\max(a_i,c_i).
\]
Divide by \(L\) and pass to the normalized limit.
Under (9), \(h_i=a_i\), \(c_i\ge a_i\), so
\(b_i+c_i\ge1+a_i\), which is (10).
The argument does not assume (9) held exactly
before taking the limit.

Take equality in (10) for every module.
With \(a_{m+1}=0\) this selects one vector of
normalized features in (7):
\[
  a_i=\frac{1-(-1/2)^{m+1-i}}{3},\qquad
       b_i=1-a_{i+1},\quad c_i=1-a_i,\quad e_i=h_i=a_i.           \tag{11}
\]
In particular \(a_i\) has reduced denominator
\(2^{m+1-i}\), since the numerator of
\((2^{m+1-i}-(-1)^{m+1-i})/3\) is odd.
The following placement proves attainability,
not just feasibility in a linear relaxation.

Take \(L\) divisible by \(2^m\) and now use
\(a_i,b_i,c_i\) for the integer multiples in (11).
In the chart of first coordinate one, take tangent
coordinates
\[
 \begin{array}{c|c}
  A &(0,0)\\
  C_i &(\pi^{a_i},0)\quad(1\le i\le m+1)\\
  B_i &(0,\pi^{b_i})\\
  D_i &(\pi^{a_i}+\pi^{c_i},\pi^L)\\
  E_i &(\pi^{a_i},\pi^{a_i}).
 \end{array}                                                    \tag{12}
\]
Choose a uniformizer and residue size \(q>7\); this
works in either characteristic. The terminal
\(C_{m+1}\) has \(a_{m+1}=0\), and gives the
unit pair guard. The realized capped features
are exactly (11). At \(D_i\), the direction to
\(E_i\) has a unit vertical component after division
by \(\pi^{a_i}\); thus \(d_{D_iE_i}=a_i\) even
when \(c_i=a_i\) in the last module.

For the shift tests, the two old triangle determinants
on \(A,C_i,D_i\) and \(B_i,C_i,D_i\) have depths
at least \(L+a_i\): the former is
\(\pm\pi^{L+a_i}\), and the latter a signed sum
of \(\pi^{L+a_i}\) and \(\pi^{b_i+c_i}\);
these exponents agree by (10) with equality.
For both tests the minimum old angle is \(a_i\).
The two double independence tests are possible
by the determinant depths on \(A,C_i,E_i\)
and \(C_i,D_i,E_i\), respectively \(2a_i\)
and \(c_i+a_i=L\), with the indicated equal
angles to \(E_i\). On \(A,B_i,C_i\) the
depth is \(a_i+b_i\); on the bridge it is
\(a_{i+1}+b_i=L\). These give the two
independence tests at \(A\), also when
\(b_m=L\) makes its line test automatic.
In fact for any independence tester along \(UV\)
in (12) use \((V-U)/\pi^{d_{UV}}\), a fresh
primitive vector with first coordinate zero.
Its old-line determinant vanishes, and the
two testers have determinant a unit with
\(U\) because the old depth is the sum of the
two angles. For a shift tester at \(C_i\)
use the normalized difference of \(C_i\) and
the first old endpoint \(A\) or \(B_i\):
the other triple is divisible to \(L\)
by the just-computed shifted old depth.
Thus the complete mask has actual witnesses.
All constraints, including the capped feature
equalities, are open at finite precision, so the
corresponding event has positive Haar measure.
If necessary perturb inside that open set to
avoid any infinite unobserved wedge valuations.

The same ideas give the denominator-three version
with just one module: take \(C_2=C_1\) and omit
the terminal guard. The bridge is now the first
bag's old triangle. Equations (8)–(10) hold with
\(a_2=a_1\). Taking equality gives \(a_1=1/3\);
(12) works for \(L\) divisible by three.
Below, \(d\) will denote the least denominator
of the exposed normalized feature vector,
namely \(2^m\) for (11), or \(3\) for this variant.

## 4. Positive profile chambers and exposed radii

We need to connect the feasible features above to the
probability series without mistaking a spurious candidate
denominator for a pole. This section applies to any fixed
three-row mask of width at most three and a finite list
of selected pair features lying in its width-three bags.
Let \(q>7\).

Complete the bag graph to a 3-tree, retaining all
selected pairs; making its bags complete and adding
edges in elimination order gives such a completion.
Use the pair and triple depths of every 3-tree bag as
latent integers, generating each in the order of the
attachments. For the initial triangle use the pair
separator, and for each following attachment use
the three-parent kernel of the preceding contact
theorem, §7. The raw cumulative constraints on a
child are a full-rank additive lattice \(K\subseteq
O^3\); full rank follows since all thresholds are
finite. Its measure is \(q^{-E}\). The exponent is
the maximum of finitely many integral affine forms
in the old depths and the new lower thresholds,
on finitely many order cells. In the three-parent
case each term is the sum of three row-group
thresholds minus the depth of the corresponding
mixed minor, given by the finite table in that
theorem. The two-parent and initial kernels
have the same piecewise-affine property by
their explicit coordinate formulas.

For an **exact** child profile, remove from \(K\)
the sublattice obtained by raising each required
exact depth by one, and remove \(K\cap\pi O^3\).
There are at most seven removed sublattices:
six outgoing measurements and the primitive
condition. Each has full rank and is either all
of \(K\), or has index at least \(q\). In the
first case the exact event is impossible.
In the second case, if all are proper, its
measure is between \((1-7/q)q^{-E}\) and
\(q^{-E}\), by the union bound.
The comparison is unaffected by dividing by
\(1-q^{-3}\) for primitive Haar. A removed
sublattice is proper exactly when its
cumulative exponent is \(>E\).
This criterion also applies to the first
attachments with fewer removed sublattices.
Null infinite depths need not be enumerated.

Consequently there is a finite disjoint
partition, independent of \(q>7\), of the
feasible integer global profiles into
integer points of rational polyhedra
with integer-affine total cost \(E_{\rm tot}\).
Form it by choosing the active branches in
the cumulative formulas, comparing the
raised cost to the original cost, and placing all
mark inequalities and ordered ties in the same
partition. All strict comparisons on integers
become weak comparisons with a constant shift.
Run the conditional laws in construction order:
a positive product at every prefix ensures a
feasible history, because on every actual
old configuration with that profile the next
conditional probability has the given value.
Thus there is no additional realizability
requirement left over from unrecorded geometry.
For each such profile its probability is
bounded above and below by positive constants
depending only on \(q\) and the fixed mask,
times \(q^{-E_{\rm tot}}\). Include \(L\) among
the coordinates of the polyhedra.

For a selected pair \(e\) of depth \(d_e\), record
\[
                n_e=(L-d_e)_+,\qquad
                \epsilon_e=\mathbf 1_{d_e<L}.
\]
Split the polyhedra by \(d_e<L\) if necessary;
\(n_e\) is affine and \(\epsilon_e\) constant on
each piece. With independent variables \(X_e,V_e\)
form
\[
 \mathcal Z(q,T,X,V)=\sum_{L\ge1}
    \mathbb E\!\left[\mathbf1_{\mathrm{base\ mask\ at}\ L}
             \prod_e X_e^{n_e} V_e^{\epsilon_e}\right]T^L.     \tag{13}
\]
This is rational in its variables, uniformly in \(q\).
For exact values of the probabilities in (13),
use the ordinary finite differences and primitive
subtractions of the cumulative kernels, as in
the preceding contact theorem. Refine the comparison
polyhedra to resolve the active form for each
simultaneously shifted tail. Each signed term
on a refined polyhedron is a monomial
of the corresponding integer-affine grading.
The lattice-point generating function is rational:
write the polyhedron as a bounded polytope plus
its pointed recession cone, and generate the
lattice-point shift module by translating along
the primitive extreme rays and reducing the real
shift coefficients into their fractional parts.
Equivalently, for an effective calculation,
homogenize using a nonnegative extra coordinate,
triangulate the resulting rational cone, and use
the finite half-open lattice parallelepipeds of
its simplicial pieces; extract the coefficient
with extra coordinate one. The cone is pointed
since the coordinates are nonnegative, and the
one-coordinate extraction just restricts the
finitely many generators with positive extra
coordinate. One may use inclusion-exclusion on
shared faces of the finitely many cones.
This rationality argument does not depend on
a cancellation hypothesis.

We next use the **positive** profile partition
to locate a true pole of (13). Consider its
finitely many positive-\(L\) extreme recession
rays, discarding polyhedra with no lattice point.
Normalize each ray by its \(L\) coordinate and
record \((f,\lambda)\), where \(f\) is the
normalized slope of the deficits \(n_e\) and
\(\lambda\) the slope of \(E_{\rm tot}\).
Each such \(f\) lies in the limiting support
of the normalized deficits: from any lattice
base point in that piece iterate the integral
recession ray. Conversely every limiting vector
of normalized deficits lies in the convex hull
of this finite set. Indeed write each sequence
point as its bounded part plus nonnegative
coefficients along the recession rays; after
normalizing, the positive-\(L\) coefficients
have total normalized \(L\) tending to one
and the zero-\(L\) rays contribute no deficit
slope, since \(0\le n_e\le L\).
Choose a subsequence within one piece.
This explains why it is important to use
the actual feasible support, not a signed
kernel summation partition.

All nonzero zero-\(L\) rays have positive cost
slope. Every local cumulative exponent is
nonnegative along the ray, so its affine slope
is nonnegative. Take the first increasing
generated depth; old depths at its attachment
have slope zero. A pair tail or triple tail
lower bounds the cost there respectively by
its threshold or its threshold minus its
old pair depth: use two ambient rows and a
pair row or the appropriate unnormalized
line row in the determinant index. Hence
the increasing depth forces positive cost
slope. The initial triangle has the same
property by the initial pair formulas (its
triple depth is the sum of the first edge
angle and a complementary depth).
Zero-\(L\) rays cause no convergence problem
when one changes the finite real weights on
the deficits.

If \(X_e=q^{-w_e}>0\), the radius in \(T\) of
(13), with \(V_e>0\), is therefore
\[
                     q^{\min_{(f,\lambda)}
                                     (\lambda+w\cdot f)}.     \tag{14}
\]
For the upper bound on coefficients, use the
cost estimates on actual profiles with the
bounded-part-plus-cone description: shifting
by each integral ray gives a geometric upper
bound when \(|T|\) is below the displayed
radius; using more than one representative for
a point can only increase that upper bound.
For the lower bound, choose a minimizing ray.
Each point obtained by adding a nonnegative
integer multiple of this ray to a feasible
lattice point contributes at least a fixed
positive constant times the monomial given by
its costs. Along the resulting unbounded
arithmetic progression in \(L\), the summands
at the positive radius are bounded below by
a positive constant. Thus the series diverges
there as \(T\) approaches the radius from below.
Rationality makes this a genuine positive
pole. The fixed \(V_e>0\) can change only
multiplicative constants because their exponents
are binary.

Apply this to the base mask of Sections 2–3.
The equalities in (9) are the simultaneous
minimum of the nonnegative linear forms
\[
     (a_i-h_i),\ (a_i-e_i),\
        (b_i+a_{i+1}-1),\ (c_i+e_i-1)
\]
on all limiting normalized profiles.
On that face maximize \(\sum_i(2a_i+a_{i+1})\)
using (10); (11) is the unique point attaining
the maximum among the selected feature vectors.
It is realized along an infinite sequence
by (12), so also is a normalized projection
of some ray in the positive partition. To
justify the latter explicitly, it belongs
to the convex hull of the finitely many
normalized projections just described;
the supporting linear forms put every
vertex in its representation on the first
face, and maximizing the last linear form
forces (11) for every such vertex.
Combining these two linear objectives with
a sufficiently large coefficient on the
first exposes this profile in the whole
finite set. Pass to deficits \(f=1-\widehat d/L\);
this is an affine coordinate change.
Write the exposed deficit vector as \(p/d\)
with integer vector \(p\) and the least
positive common denominator \(d\).
By (11), \(d=2^m\), and at least one
\(p_e\) is odd. In the cubic variant
\(d=3\) and some \(p_e\) is coprime to three.


### Cost on the exposed feature vector

In fact the minimum cost slope over rays with this
projection is explicit. Write \(a_i^*\) for the
normalized values in (11) (or \(a_1^*=1/3\)
in the feedback case). We will show
\[
                      \lambda_*=13m-2\sum_{i=1}^m a_i^* .     \tag{14a}
\]
For the cost calculation let \(a,b,c,e,b'\) denote
the integer values of \(a_i,b_i,c_i,e_i,a_{i+1}\)
in a single module. For features approaching the
exposed vector, \(a,c,e\) are positive and below
\(L\), \(b>a\), and \(h=a\), for all sufficiently
large \(L\). The two double independence tests
give the two other angles to \(E_i\) equal to \(e\).
Here and below a saturated \(b=L\) means a lower
bound on the actual angle, not that it is exact.

In a common affine chart around \(A\), each
primitive projective ball of depth \(j>0\)
has probability a constant times \(q^{-2j}\);
an exact angle at that depth additionally
restricts the normalized difference to a
primitive tangent vector. Select all \(C_i\)
first, costing \(2a_i\) in the exponent for each,
then select \(B_i,D_i,E_i\) given these anchors.
The ball bounds for these three columns cost
\(2b,2c,2e\) respectively. The direction of
\(D_i\) from \(C_i\) must lie in the additional
projective ball of depth \(L-\max(a,c)\)
about the direction of \(A\), by the first
shift test. Conditional on its angle, that
direction is uniform, so this costs at least
\(L-\max(a,c)\) in the exponent. Thus the
core columns have a probability upper bound
of \(C_q q^{-(2a+2b+2c+2e+L-\max(a,c))}\)
per module, in the product of the indicated
conditional estimates.

For a single tester with a zero angle guard
to its anchor, a projected direction ball of
positive depth \(j\) costs \(j\): the number
of such balls is \((q+1)q^{j-1}\).
When \(j=0\) the same rate is zero.
An independence test is bounded above by
the product of the two resulting costs,
since both testers must be outside the anchor
and their balls are independent before the
unit guard. A shift test costs the maximum
of the two ball depths. Under (7), the five
groups of tests in Section 2 thus have costs
\[
     2L-a-b,\quad 2L-2a,\quad 4L-2a-2e,\quad
         4L-2c-2e,\quad 2L-b-b',                              \tag{14b}
\]
at the exposed vector, up to \(o(L)\) when
approaching it. In the shift term one can
use \(2L-2\min(a,c)\) before taking the limit;
\(\min(a,c)=a+o(L)\) there. The bridge may
have \(b'=0\), and the term for a saturated
\(b=L\) has already lost its corresponding
ball cost. The uncapped costs are otherwise
exact at these scales. On the exposed vector
\(c=L-a\), \(e=a\), \(b+b'=L\), and
\(2a+b'=L\). Adding the core and (14b) gives
\(13L-2a\) per module, including the endpoint
\(c=a=L/2,b=L\). This proves the probability
upper bound in the exponent for every
recession ray with that projection.

The matching lower bound holds at integer
multiples of the attained profile. In the
chart around \(A\), for each \(C_i\) require
its normalized residue direction to be the
horizontal direction in (12), and for each
\(B_i\) require the vertical direction.
Such a coarse restriction changes only a
field-dependent constant in their angle
probabilities. If present, \(C_{m+1}\) can
be placed in the residue class of \((1,1,0)\)
at a fixed positive cost. In each module the
two directions of \(A,B_i\) viewed from \(C_i\)
have contact exactly \(b-a=L-c\).
Choose the direction of \(D_i\) in their
common ball of that depth, at angle exactly
\(c\) to \(C_i\). This realizes both shifts
with the indicated core cost. The direction
reduces to the horizontal direction, since
\(c<L\). Choose \(E_i\) at angle exactly
\(e=a\) to \(C_i\), with vertical direction.
Its normalized directions from \(A\) and
\(D_i\) are each transverse to the horizontal
direction, also when \(c=a\); their vertical
coordinate remains a unit after the same
division. The determinant on \(C_i,D_i,E_i\)
has depth \(c+e=L\). The bridge determinant
has depth \(b+b'=L\) as well. Each active
independence tester pair is then automatic
once its two projected bands and nonzero
projections are imposed, since their
directions are independent modulo \(\pi\).
If a band is unrestricted, choose a distinct
residue direction at constant cost.
The shift testers use the compatible balls,
also at the endpoint. This proves the stated
rate from below with a fixed positive
multiplicative constant, since the mask is
fixed and all fresh tester choices are
independent given the old columns.

Each ray projecting to the exposed features
has cost slope at least (14a)'s right side
by the preceding upper bound and the
positive chamber estimates. For equality,
use weights strongly exposing that projection
in (14), so that only rays with that
projection can minimize the radius.
If their cost slopes were strictly larger
than (14a)'s right side, the just-proved
matching lower bound on the sequence of
multiples would contradict (14).
This proves (14a).

For a sufficiently large multiple of an
exposing weight vector, the other projections
are strictly above \(\lambda_*+w\cdot p/d\) in
(14). The same
strict separation holds on an open set of
real weights \(w\). Consequently for all
positive \(X\) in the corresponding open set
and all positive \(V\), (13) has a genuine
pole at
\[
                  T=q^{\lambda_*}X^{-p/d}.                   \tag{15}
\]
The weights used to prove (15) may have either
sign; no signed weight will be an actual mark.

## 5. From the independent pole to a finite ordinary mask

First fix \(q>7\). In the Laurent polynomial ring
in \(T,X,V\) over the algebraic numbers the binomial
\[
                    1-q^{-d\lambda_*}T^d X^p                 \tag{16}
\]
is irreducible because the integer vector \((d,p)\)
is primitive. A unimodular monomial change sends
its nonconstant monomial to a single variable,
up to a coefficient. Write (13) in reduced form
\(N/D\). Equation (15) holds on an open set of
the positive torus of (16), so (16) divides
\(D\). For example use the same monomial
coordinate change; vanishing on that real open
set forces the remaining Laurent coefficient
after setting the changed variable to its
binomial root to vanish identically.
Reducedness implies \(N\) does not vanish
identically on (16). This argument uses an
actual pole, not a ray denominator from
a chosen expression for the series.

These statements also hold symbolically.
Since \(d\lambda_*\) is an integer by
(14a), work over \(\mathbb Q(q)\) with
\(q\) an independent parameter.
The rationality of (13) holds over this field,
and the positive partitions and their costs
are the same for every \(q>7\).
For all but finitely many allowed \(q\),
evaluation of a nonzero Laurent polynomial
remainder modulo (16) cannot vanish
identically. Applying the fixed-\(q\)
divisibility argument for infinitely many
\(q\) proves (16) divides the symbolic
reduced denominator. The symbolic numerator
does not vanish identically on (16).

To realize the needed specialization, attach
\(M_e\) independent leaves to each selected
pair \(e=UV\); for each such leaf \(W\) impose
only \(D_{UVW}\ge L\). Conditional on the pair,
the primitive success probability is
\[
                    q^{-n_e}\,c(q)^{\epsilon_e},
   \qquad c(q)=\frac{1-q^{-2}}{1-q^{-3}}
              =\frac{q(q+1)}{q^2+q+1}.                        \tag{17}
\]
For \(d_e<L\), apply a linear change to split
one constrained coordinate of \(W\) from two
free ones; at a positive threshold the free
ones must not both lie in the maximal ideal.
For \(d_e\ge L\) the mark is automatic.
Thus ordinary nonnegative integer multiplicities
give exactly the specialization
\[
                      X_e=q^{-M_e},\qquad
                      V_e=c(q)^{M_e}.                         \tag{18}
\]
Appending each new bag to one containing its
pair keeps treewidth at most three.

In the path case \(d\lambda_*\) is an
even integer by (14a). Take \(M^0_e=1\)
for the feature \(a_1\), and zero otherwise:
its deficit numerator \(p_e\) is odd.
Thus \(d\rho_0\) is odd for
\(\rho_0=\lambda_*+M^0\cdot p/d\).
In the feedback case \(d=3\),
\(\lambda_*=37/3\) and we take \(M^0=0\).
In both cases \(\rho_0\) has reduced
denominator **exactly \(d\)**. Every choice
\(M=M^0+d n\) with \(n\) a nonnegative
integer vector preserves that denominator,
since \(\rho=\rho_0+n\cdot p\).

It remains to make the numerator nonzero
at the positive root, not just to keep a
formal candidate. Choose one fixed prime
\(q_0>7\) outside any exceptional
coefficient specializations of the symbolic
reduced numerator modulo (16) and of its
denominator. At this \(q_0\) a covering
parametrization of the hypersurface (16) is
\[
       X_e=q_0^{-M_e^0} u_e^d,\qquad
       T=q_0^{\rho_0}\prod_e u_e^{-p_e},
                    \qquad V_e=v_e.                          \tag{19}
\]
It is onto over the algebraic numbers:
after solving the \(d\)-th powers \(u_e^d\),
adjust the phase of one \(u_e\) using an
index with \(p_e\) prime to \(d\).
Consequently the numerator restricted along
(19) is a nonzero Laurent polynomial.
Also choose any nonzero coefficient of
\(D\) as a Laurent polynomial in \(T\).
Its pullback by the \(X,V\) part of (19)
is nonzero. The product of these two
Laurent polynomials is nonzero.

For each coordinate \(e\), the sequence
\[
                  (u_e,v_e)=
       \big(q_0^{-n_e},\,c(q_0)^{M_e^0+d n_e}\big),
                     \qquad n_e=0,1,\ldots,                   \tag{20}
\]
is Zariski dense in a two-dimensional torus.
Indeed \(q_0\) and \(c(q_0)\) are
multiplicatively independent: the denominator
\(q_0^2+q_0+1\) of \(c(q_0)\) is coprime
to \(q_0(q_0+1)\) and has a prime divisor;
its valuation kills any nonzero exponent
on \(c(q_0)\) in a multiplicative relation.
Distinct Laurent monomials in \(u_e,v_e\)
therefore give distinct positive exponential
bases along (20); a finite Vandermonde
matrix shows no nonzero Laurent polynomial
can vanish on the sequence. Products of
these sequences are dense in the product
torus (or apply the same Vandermonde
argument coordinate by coordinate).
Select a vector \(n\) on which the product
of polynomials above does not vanish.
The ordinary finite mask (18) with
\(M=M^0+d n\) then has \(D\) not identically
zero in \(T\) and has numerator nonzero
at its positive root in (19). This proves
an actual pole at \(T=q_0^\rho\),
regardless of whether other denominator
factors also vanish there.

The same fixed \(M\) works for all sufficiently
large \(q\): after substituting (18) and the
positive branch \(T=q^\rho\), the relevant
numerator and chosen denominator coefficient
are nonzero algebraic rational functions in
a fixed rational power of \(q\), as their values
at \(q_0\) show. Each has only finitely many
positive exceptional \(q\). The symbolic
denominator contains (16) and its evaluated
factor vanishes at this same \(T\).
The specialized rational expression equals
the ordinary probability series: the equality
holds coefficient by coefficient after
multiplying by its denominator, since each
coefficient of (13) has only finitely many
\(X,V\) monomials. Thus the nonzero numerator
is genuine at the selected root. We obtain
\(\rho>0\) because \(\lambda_*\ge0\), all
unweighted costs and deficits are nonnegative,
and the denominator of \(\rho\) is not one.

This is an effective construction, though not
a bit-complexity bound. Enumerate the finite
profile polyhedra and their rays, check lattice
nonemptiness, form (13) by exact cone
generating functions and reduce it.
Choose \(q_0\) outside the finitely many
detectable exceptional values and search the
grid (20) using exact algebraic arithmetic.
The Vandermonde proof guarantees termination;
one can bound the search in each coordinate
by the number of distinct exponential bases
occurring in that coordinate of the product.
There is no reliance on numerical fitting
or an unevaluated candidate list.

For a prime residue size \(q\), a positive
pole \(q^{A/B}\) with reduced exponent has
algebraic degree \(B\) over \(\mathbb Q\):
it generates \(\mathbb Q(q^{1/B})\) by
Bézout and \(X^B-q\) is Eisenstein.
Thus the indicated denominators also give
unbounded actual factor degrees in the
univariate rational probability series,
not just different labels for its poles.
The proof does not assert that these are
the least positive poles, or a classification
of all poles of width-three masks.
