# Arithmetic universality for framed three-column contacts

## 1. Main statements

Take a finite labelled set of columns \(C_i\in R^3\).
For a triple \(i,j,k\) the observable is the one
maximal minor \(\det(C_i,C_j,C_k)\).
A **partially marked triple system** specifies one list of
triples that must have determinant zero and another list of
triples that must have unit determinant. All other triples
are unrestricted. In particular it is not required to
specify the complete matroid of the columns, and separately
labelled points are allowed to coincide projectively.

Suppose \(X\) is specified by \(n\) integer input variables
and finitely many outputs of a straight-line arithmetic
circuit with integer constants and operations \(+,-,\times\).
Some outputs are required to vanish and others to be units.
Equivalently, \(X\) is the resulting affine \(\mathbb Z\)-scheme
with specified principal opens. Constants can be given in
binary.

**Theorem A (exact framed realization).** From this circuit one
can construct a partially marked triple system with \(N\)
labelled columns, using \(O(n+\text{gate count}+\text{constant bit
length}+\text{output count})\) columns and marks. If \(Y\)
is its raw column scheme (the displayed determinant equations
localized at the displayed determinant units), then
\[
                   Y \simeq \operatorname{GL}_{3}
                          \times\mathbb G_m^{N-1}\times X              \tag{1}
\]
over \(\mathbb Z\). The hypergraph of all marked triples has
maximum label degree at most \(64\), independent of the
circuit. The isomorphism is induced by explicit
coordinate formulas and holds on \(R\)-points of every
commutative ring with identity. In the associated normalized
chart there are no unconstrained auxiliary projective
parameters. The four frame labels are marked by all four
triple determinants being units.

Let \(O\) be the valuation ring of a non-archimedean
local field with uniformizer \(\pi\) and residue size \(q\).
Give \(O^{3N}\) normalized Haar measure, and write
\(R_L=O/\pi^L\), \(L\ge1\).
The zero marks may be interpreted as determinant depth
at least \(L\) and the unit marks as depth zero.
Call the resulting event \(Y_L\), and interpret the
equations and unit conditions of \(X\) at the same level,
giving \(X(R_L)\). Set
\[
 \begin{split}
 e&=2N-8-n,\\
 \kappa_q&=\lvert\operatorname{GL}_3(\mathbb F_q)\rvert
                              (q-1)^{N-1}q^{-(N+8)} .
 \end{split}
\]
**Theorem B (finite-depth transfer).** The two exact counts and
the Haar identity are
\[
 \begin{split}
 \#Y(R_L)&=\lvert\operatorname{GL}_3(R_L)\rvert
                   \lvert R_L^\times\rvert^{N-1}\#X(R_L),\\
 \Pr(Y_L)&=\kappa_q q^{-eL}\,\frac{\#X(R_L)}{q^{nL}}.                 \tag{2}
 \end{split}
\]
Both hold for every finite local chain quotient, without
assuming equal characteristic or a split coefficient field.
In particular the framed contact profile can have arbitrary
polynomial congruence counting along its simultaneous depth
ray. This is an explicit transfer of arithmetic counts, not a
first universality theorem for matroid realization spaces.

**Theorem C (a joint law, not just zero fibres).** Omit the
terminal output tests from the guard but keep their monitor
columns. Condition on all chart units and all construction
minors having depth at least \(L\ge1\). Under this condition,
the free input \(x\) is Haar on \(O^n\). Isolate one distinct
terminal monitor for each output \(F_j(x)\). Given \(x\),
the normalized monitor minors are independent and uniform on
\[
                         F_j(x)+\pi^L O.                            \tag{B}
\]
Orientation can be chosen to give the displayed signs. Their
valuations are exactly those of the raw monitor minors.
The conditional law holds at every precision simultaneously,
including depths beyond \(L\). More generally the individual
normalized construction minors give independent coordinates
for arbitrary heterogeneous depth requirements in a fixed
residue calibration (Section 6).

**Theorem D (obstructions beyond two columns).** There is one
fixed 3-uniform hypergraph of marked determinants for which the
full joint contact generating function, with no chart guard
in the measure, has no uniform rational expression in \(q\)
and the marking variables over all unramified extensions of
\(\mathbb Q_3\). This holds already for one finite event
where each specified depth is zero or at least one. There is
also a fixed example where the joint law differs between two
characteristic-zero local fields with the same \(q\), because
the ramification differs. These are statements about the
dependence on the local ring, not nonrationality over a fixed
ring.

In the same family there are fixed-residue examples of size
\(O(1+\log k)\) with \(k\) distinct genuine poles in the reduced
guarded diagonal series, for arbitrary \(k\ge1\). All observed
polynomials are still ordinary three-column determinants. This
is a lower bound on dense output size, not a complexity lower
bound against compressed rational expressions.

In addition, for variable 3-uniform inputs at \(R=\mathbb F_2\)
the feasibility of the marked zero/unit pattern is NP-complete,
and counting the raw column realizations is \(\#\mathrm P\)-hard
by one exact count and division by the constant \(168\).
With the frame fixed the construction is parsimonious.
These complexity claims concern partial marks, not binary
matroid representation with every basis and nonbasis specified.

## 2. A frame over any commutative ring

Use four labels \(A,B,O_0,I\); in normalized coordinates they
will be \(A=(1,0,0)\), \(B=(0,1,0)\), \(O_0=(0,0,1)\),
\(I=(1,1,1)\). The use of \(O_0\) for the origin here
does not denote the valuation ring. To normalize raw columns,
let \(U=[C_A,C_B,C_{O_0}]\), a matrix in
\(\operatorname{GL}_3(R)\) by its unit determinant.
Set \(t=U^{-1}C_I\). The three remaining frame unit
determinants say exactly that all three \(t_i\) are units,
by Cramer's rule, also over a ring with zero divisors.
Put \(D=U\operatorname{diag}(t_1,t_2,t_3)\).
Then \(C_I=D(1,1,1)\), and the three raw basis columns are
\(t_i^{-1}D e_i\). Thus the raw frame is in bijection,
functorially, with \(D\in\operatorname{GL}_3(R)\) and
three free units \(t_i^{-1}\).
Conversely given these data, the displayed formulas give
the frame and invert the construction.

Apply \(D^{-1}\) to all other columns and work with
these normalized frame points. For each new affine label
\(P\), mark the determinant with \(A,B\) as a unit.
It requires its third coordinate, in the normalized frame,
to be a unit. Thus there is a unique normalization
\((x,y,1)\) and one free unit scale for that raw column.
For the two direction labels below instead mark the
determinant with \(B,O_0\) as a unit and normalize their first
coordinate to one. All imposed determinants are multiplied
only by units under this normalization. Therefore solving
the equations in the indicated chart is equivalent to
solving them in the raw columns with their unit guards.

Write \(P\in[Q_1,Q_2]\) as shorthand exclusively for the
equation \(\det(P,Q_1,Q_2)=0\); it does not require any
line scheme or a field point geometry. When the two
displayed points have a unit coordinate minor, the
shorthand does describe the usual projective line.
All triples used below consist of three distinct labels.
Even in a ring where two normalized columns coincide
as vectors, the displayed determinants are still the
literal polynomial equations. This is essential for
uniformity at small residues.

## 3. Circuit gadgets with unit pivots

The variables are represented by fresh affine-axis labels
\(P_x=(x,0,1)\); their only zero mark is
\(P_x\in[O_0,A]\). The constants \(0\) and \(1\)
are a fresh affine label \(Z\) and the fixed affine label \(E\)
described below; the frame label \(O_0\) is not a circuit operand.
A fresh copy of an existing affine axis label \(P\)
is forced by \(\widetilde P\in[O_0,A]\cap[P,B]\);
this gives the same first coordinate and second coordinate
zero, with no extra choice. Pair endpoints in every actual
prescribed line have distinct labels.

Start by forcing five constant points:
- \(Z=(0,0,1)\) is in \([O_0,A]\cap[O_0,B]\). Its label is
  distinct from \(O_0\), although its normalized value always agrees.
- \(E=(1,0,1)\) is in \([O_0,A]\cap[I,B]\).
- \(F=(0,1,1)\) is in \([O_0,B]\cap[I,A]\).
- \(D_-=(1,-1,0)\) is in \([A,B]\cap[E,F]\), with first-coordinate unit chart.
- \(D_+=(1,1,0)\) is in \([A,B]\cap[O_0,I]\), with first-coordinate unit chart.

These assignments are forced over every commutative ring.
For example the equations of the first two intersections
are \(y=0,x=1\) and \(x=0,y=1\) in the chosen affine
chart. The first line of each direction intersection
sets the third coordinate to zero, and the second line
then sets the second coordinate to \(-1\) or \(1\).
Neither direction uses division by \(2\), and the two
distinct labels are permitted to coincide in characteristic
two. The constant setup is independent of the circuit.

For an input axis point \(P_b\), its transferring point
\(Q_b\in[O_0,B]\cap[P_b,D_-]\) is \((0,b,1)\).
The two equations are \(x=0\) and \(x+y=b\).
With \(D_+\) instead the result is \(Q_{-b}=(0,-b,1)\).
Transfer back from \(Q_c\) by intersecting \([Q_c,D_-]\)
with \([O_0,A]\). These intersections always have a
unique affine solution; in the unknown coordinates the
coefficient determinant is a unit (\(1\) or \(-1\)).

Addition of \(a,b\) uses the transfer \(Q_b\), then
\(M\in[P_a,B]\cap[Q_b,A]\), and finally
\(P_c\in[M,D_-]\cap[O_0,A]\).
The middle conditions give \(M=(a,b,1)\); the last ones
are \(x+y=a+b,\ y=0\), giving \(c=a+b\).
Negation uses \(D_+\) to transfer forward and \(D_-\)
to transfer back, as above. Subtraction is composed
from these. They work when one input is zero or the
two inputs are the same label.

For multiplication, use \(Q_b\) and
\(M\in[E,B]\cap[Q_b,A]\), hence \(M=(1,b,1)\).
Next force \(N'\in[P_a,B]\cap[O_0,M]\).
The second condition is \(y=b x\) with unit coefficient
of \(y\), because the first coordinate of \(M\) is one.
So \(N'=(a,ab,1)\).
Set \(Q_c\in[N',A]\cap[O_0,B]\), then transfer it back
to the axis via \(D_-\). This gives
\(Q_c=(0,ab,1)\) and \(P_c=(ab,0,1)\).
All new outputs have their respective unit chart guard
and two indicated determinant equations.
In every step the affine unknowns are solved by triangular
equations with unit diagonal; the directions' unknowns
likewise. Formula values equal the intended expressions
in any ring, even when incidental collinearities occur.
No unlisted incidence or nonincidence is inferred.

Process the straight-line circuit in its given order.
Signed binary constants are computed from \(0,1\) by
doubling, adding and negating, with one constant-sized
gadget per step. Every other gate needs a fixed number
of new labels and marks. For each selected output make
a fresh copy \(P_c\) to avoid label collisions with other
guards. The requirement \(c=0\) is the zero determinant
with \(O_0,B\), since \(P_c\) is on the horizontal axis.
The requirement \(c\in R^\times\) is the same determinant
marked as a unit. If both requirements occur syntactically,
use two separately labelled copies; the equations are then
inconsistent exactly when \(X(R)\) is. No triple used for
an output test is its chart guard or the copy's axis
condition, and the vertical copy equation uses an operand label different
from \(O_0\) by construction.

Given any satisfying assignment of the \(n\) ring values,
all normalized circuit points and chart constants are
therefore uniquely determined. Conversely, the literal
determinant equations force each chart point to that gate
value, so no extraneous assignments occur. Only the raw
frame variables and column unit scales remain, with three
units for the basis columns, no additional unit for \(I\),
and one for each of the other \(N-4\) labels. This is
\(N-1\) units in total. The construction and inverse are
given by polynomial expressions and inverses of displayed
units; by the functor-of-points criterion the identifications
give exactly the scheme isomorphism (1).
No generic-position parameters or stable equivalence
are used.

## 4. Constant-incidence relocation

A gate circuit may reuse an intermediate value arbitrarily many times,
and the basic presentation above uses a common frame. Both features can
be removed without changing the exact normalized solution space.

First replace repeated outgoing uses of any value by a binary tree of
identity-copy gates, using the copy operation in Section 3.
Treat each final test as one use. The total number of introduced gates
is at most a constant times the number of operand and output occurrences,
and each value label is used by at most two other gate or test panels.
Use one panel per input, constant, operation, copy, or output test
(and a trivial first frame if there are no panels). Individual panels may make the five local calibration points in Section 3
even when not all are used. Each panel contains at most 15 calibration
marks and at most 15 further local marks (each new local point has at
most three, and a terminal test uses at most four in total).

In the ordered panel list, use a different local four-label frame in
every panel. The first is the raw frame. Every later frame is a
projective copy of its predecessor. Over the predecessor's standard
normalized coordinates, copy its four labels as follows:
\[
\begin{array}{c|cc|c}
\text{new label}&\text{first zero pair}&\text{second zero pair}
                    &\text{unit pair}\\ \hline
A'&(A,B)&(A,O_0)&(B,O_0)\\
B'&(A,B)&(B,O_0)&(A,O_0)\\
O_0'&(O_0,A)&(O_0,B)&(A,B)\\
I'&(I,A)&(I,B)&(A,B).
\end{array}                                                        \tag{3}
\]
A row means that its new label is the third column of each displayed
pair. In the normalized chart the fixed coordinates on the four rows
are respectively the first, second, third, and third. At the exact
standard frame each system is affine-linear with determinant \(\pm 1\)
in the other two coordinates, and has the indicated original frame
point as its unique solution. The last row fixes both \(x\) and \(y\)
to one. Therefore the old and new frames agree as normalized points
over any ring, though each of the four new raw columns has a separate
unit scale. Formula (1) and the complete variable count accordingly
remain unchanged, with the enlarged \(N\).

The output-copy vertical equation always uses the preceding value label
and the current local \(B\), not a labelled frame origin in the test
panel. In particular all unit and zero marks remain disjoint and all
their triples have distinct labels. To check degree, a frame label
can belong only to the marks of its own creation (at most 12,
or four for the root), the marks creating the next frame (at most 12),
and the two sets of local gate and calibration marks (at most 30).
No value uses an old frame label as an operand: a constant value is
its panel's separate \(Z\) or \(E\). A nonframe label belongs to at most
30 own-panel marks and at most 15 marks in each of at most two
consuming panels. These crude bounds are all below 64. The construction
size is still linear in the stated circuit size.

## 5. Exact counts, generating series, and complexity

Equation (1) gives the raw count over \(R_L\).
For a finite chain ring with residue field \(\mathbb F_q\),
reduction \(\operatorname{GL}_3(R_L)\to
\operatorname{GL}_3(\mathbb F_q)\) is surjective: lift
matrix entries arbitrarily and its determinant remains a unit.
The kernel consists of \(I_3+M_3(\pi R_L)\),
of size \(q^{9(L-1)}\).
Likewise \(\lvert R_L^\times\rvert=(q-1)q^{L-1}\).
Each of the raw \(3N\) components has \(q^L\) choices,
all equal in Haar measure. Dividing the count by
\(q^{3NL}\) gives (2).
The exponent \(e\) is nonnegative; it equals one axis
equation per input plus two interpolation equations per
nonframe, non-input column. Output requirements are
separately counted in the factor involving \(X\).

The same argument works with none of the chosen output
requirements, or with some outputs tested at smaller
depth \(k_j\le L\): at level \(L\) each gate is forced
to be its exact circuit evaluation modulo \(\pi^L\), and
the output determinant is the circuit value times a unit.
Thus every simultaneous output threshold at precision
up to \(L\) and every output unit guard has the same
factor \(\kappa_q q^{-eL}\) times the original coordinate
probability. In particular if \(f\) is a tuple of output
equations, and \(u\) any selected output units, define
\[
         P_X(T)=\sum_{L\ge1}
                    \frac{\#X(O/\pi^L)}{q^{nL}}T^L .
\]
The threshold series for the whole constructed determinant
cell (all its zero marks at depth \(L\), all its units at
depth zero) is \(\kappa_q P_X(q^{-e}T)\).
A one-variable local norm zeta and its lower-threshold
series determine each other by finite differences in
the depth. This equality is a direct transfer at every
precision, not just an equivalence of local analytic
singularity types.

At \(R=\mathbb F_2\), reduce any Boolean 3-CNF by
requiring, for each clause with literal values
\(\ell_1,\ell_2,\ell_3\),
\((1-\ell_1)(1-\ell_2)(1-\ell_3)=0\).
The variables already range over the two Boolean values;
the polynomial vanishes precisely on satisfying patterns.
The straight-line size is linear in the number of literals,
and normalized auxiliary points are unique. Equation (1)
gives \(168\) raw frames for each assignment (because
\(\mathbb F_2^\times=\{1\}\)), and gives one completion if
the frame is supplied fixed. Feasibility is in NP and
exact counts are in \(\#\mathrm P\) by taking the raw matrix
entries as the witness. Thus feasibility and the
constant-factor count claim follow. This reduction does
not assert any hardness statement when the *complete*
binary matroid is supplied.

## 6. Independent contact coordinates

We prove the whole conditional law, including depths beyond a
construction cutoff. A normalized construction minor is the
determinant of the indicated three normalized points; raw minors
are obtained by multiplying by the root frame determinant and
the three raw unit scales (and possibly an orientation sign).
Thus raw valuations and normalized valuations agree. We work
after the root frame normalization of Section 2.

First consider local chart guards and calibration at residual
precision one. Require that both construction minors for each
frame clone and each panel constant lie in \(\pi O\). In a
multiplication panel also require the vertical construction minor
of \(M\), the intersection of \([E,B]\) and \([Q_b,A]\), to lie
in \(\pi O\). All other construction minors may at this stage
range freely in \(O\). These are conditions on the construction
errors, not additional assumptions on the fields or inputs.

Proceed in construction order. The local chart unit condition
for each new point, given the preceding calibrated points, is
equivalent to the corresponding coordinate in the global
normalized frame being a unit: the required linear form agrees
with that coordinate up to a nonzero sign modulo \(\pi\).
The coordinates are as in (3) for a frame clone, first for a
direction, and third for every other label. After fixing the
associated unit scale, the two other normalized coordinates
are independent additive Haar variables. Replacing them by the
two left sides of the incidence equations is an affine
bijection \(O^2\to O^2\) with unit determinant.
The assertion is checked in the residue field:
- Every predecessor frame reduces to the four standard
  vectors, and the construction of (3) then has determinant
  \(\pm1\) in its two free coordinates. The calibration of the
  two errors forces the next frame to reduce to the same
  standard vectors.
- The same argument for the five constants gives their
  advertised reductions. In constructing \(D_-\), its second
  equation is taken only after the reductions of \(E,F\) are
  fixed. The coefficient is a unit even when \(D_-=D_+\)
  in the residue field.
- For transfers, the unknown perpendicular coordinate has
  coefficient \(\pm1\) modulo \(\pi\) from the relevant first
  or second coordinate of the direction, and the other equation is an axis
  condition. For the intermediate point in addition, the two
  equations have vertical and horizontal directions. For the
  addition's last intersection, one equation is horizontal
  and the other has its first coefficient a unit. These
  assertions use no restrictions on previous input or operand
  values: their affine coordinate is always \(1\) and the
  relevant direction at infinity is fixed modulo \(\pi\).
- For multiplication \(M\) first uses vertical and horizontal
  equations. Its calibrated vertical error forces its first
  coordinate to be \(1\) modulo \(\pi\), even when the other
  error is arbitrary. The coefficient of \(y\) in the second
  equation for \(N'\) is therefore a unit modulo \(\pi\),
  while its first equation is vertical. The final two
  transfers use a horizontal equation and an axis, or the
  same direction check as above. Every ordinary or output
  copy uses one axis equation and one vertical equation.
- For an input label, keep its first free normalized
  coordinate \(x_i\). Replace the second coordinate by the
  left side of its axis equation. The coefficient of the old
  second coordinate is a unit; this is again a measure-
  preserving affine map in that coordinate.

At every step the homogeneous chart coordinate change has
unit Jacobian (the fixed coordinate is a unit scale); more
elementarily, the scale and the two degree-of-freedom
coordinates give a bijection over every finite quotient,
with each raw tuple equiprobable. The preceding affine
bijections also hold over each quotient. Induction in the
ordered construction therefore makes all normalized
construction errors independent additive Haar coordinates
restricted exactly to their prescribed sets, independently of
the \(x_i\). This is valid with each calibration error
restricted to \(\pi O\) and any additional individual
restrictions on the errors. In particular independently
specified depths (or depth lower bounds) give independent
Haar measures on the corresponding annuli (or ideals).
The constant factor from the unit chart conditions in this
sequential product measure is
\(\kappa_q=|\operatorname{GL}_3(\mathbb F_q)|q^{-9}
(1-q^{-1})^{N-1}\).
Indeed for the root frame first choose \(U\) with unit
determinant and then require the three coordinates of
\(U^{-1}C_I\) to be units; each subsequent chart condition
costs \(1-q^{-1}\), independently of earlier calibrated
coordinates. These conclusions may be stated wholly at
finite precision and passed to inverse limits.

Now take every construction error in \(\pi^L O\),
\(L\ge1\), and leave the terminal output valuations
unconditioned. Each normalized intermediate point modulo
\(\pi^L\) is exactly its zero-error circuit value, by the same
unit-pivot argument over the finite quotient. Fix the inputs
and every error except the vertical error in each terminal
monitor. No such monitor is an input to any other panel.
In the two fresh monitor affine coordinates, its two
construction errors are an affine change of coordinates.
Its evaluation determinant using the current \(O_0,B\) is an
affine function of those two errors. The coefficient of the
vertical error is a unit: modulo \(\pi\) this error changes
the first coordinate by a unit and preserves the second,
whereas the evaluation determinant is the first coordinate
up to sign. Choose its orientation to give \(F_j\) at the
exact frame modulo \(\pi^L\). Varying the vertical error
over \(\pi^L O\) thus produces precisely the uniform
distribution on \(F_j(x)+\pi^L O\). The vertical errors
belong to distinct terminal monitors and are independent.
The product law no longer depends on the other errors, so
also holds conditionally on just \(x\). This proves (B).

In particular, write \(a_j=v(F_j(x))\), with infinity
allowed. The raw conditional probability generating
function for terminal depths is
\[
 \int_{O^n}\prod_j H_L(Z_j;a_j)\,dx,\qquad
 H_L(Z;a)=
 \begin{cases}
   Z^a,& a<L,\\
   Z^L(1-q^{-1})/(1-q^{-1}Z),&a\ge L .
 \end{cases}                                                        \tag{4}
\]
Thus after the cutoff the overshoot is exactly an independent
geometric tail in each saturated coordinate. Correlated inputs
and even repeated outputs do not introduce conditional
dependence among these overshoots. This identity is not inferred
from residue-point counts at \(L=1\); it is a simultaneous
contact transfer with independent transverse errors.

## 7. No residue-size rationality in rank three

Choose the fixed circuit \(f(x)=x^2+1\) with the sole
output requirement \(f(x)=0\). Use the partially marked
system just constructed and let the observed hypergraph
be the union of the triples in its zero and unit lists.
For each such triple use an independent variable \(Z_i\),
and let \(G_{O}(\mathbf Z)\) be the ambient joint probability
generating function of their determinant valuations.
There is no conditioning in this definition; the frame and
other guards are specified later as a finite event.
All determinant polynomials have three distinct labels
and are nonzero in the ambient variables, so their infinite
valuation loci have measure zero over the local field.

Over the unramified extension of \(\mathbb Q_3\) of residue
degree \(f_0\) the residue size is \(q=3^{f_0}\).
The residue equation \(x^2=-1\) has exactly two roots for
even \(f_0\) and no roots for odd \(f_0\): the cyclic group
\(\mathbb F_q^\times\) has order divisible by four iff
\(3^{f_0}\equiv1\bmod4\).
All roots are simple, so each has exactly one lift to every
\(R_L\): the derivative \(2x\) is a unit, and the next digit is
the unique solution of a linear equation with that derivative.
Consequently the guarded simultaneous-depth series is zero
for odd \(f_0\), and for even \(f_0\) it is exactly
\[
      2\kappa_q\, \frac{T q^{-(e+1)}}{1-T q^{-(e+1)}} .              \tag{5}
\]
In particular \(T=q^{e+1}\) is a genuine simple pole in the
second case, not a candidate that cancels. This already
rules out a single rational expression in \(q,T\) for the
guarded series: infinitely many odd specializations would
force its numerator to vanish identically. For the ambient
joint-law obstruction, only \(L=1\) is needed. By (2) the event of zero-mark depths positive and unit-mark
depths zero has probability positive for every even
\(f_0\) and zero for every odd \(f_0\).

If a single rational function in \(Q,\mathbf Z\) worked
for all these \(G_O\) at \(Q=q\), that event's probability
would be rational in \(q\), away from at most finitely
many \(q\). Here are details avoiding poles in naive
specialization. For a subset \(S\) of observed triples,
the probability that all their depths are zero is obtained
by setting their marking variables to zero and all other
variables to one, as a limit from the positive unit cube.
Every integrand is between zero and one so the limit
exists by dominated convergence. To apply it to the
hypothetical rational function \(R(Q,\mathbf Z)\), choose
rational \(c_i\in(0,1)\) and set \(Z_i=c_i t\) for \(i\in S\),
\(Z_i=1-c_it\) otherwise. The constants can be chosen so
the denominator is not identically zero after substitution
in \(\mathbb Q(Q)[t]\): at \(t=1/2\) these coordinates
range over a product of open rational intervals, and
a nonzero polynomial cannot vanish identically there.
The resulting rational function of \(Q,t\) has a Laurent
expansion at \(t=0\) over \(\mathbb Q(Q)\). Its initial
denominator and numerator coefficients can vanish at
only finitely many specialized \(q\), unless they are
zero identically. A negative initial exponent would give
divergence for infinitely many actual \(q\), impossible.
Its limit is therefore a rational function of \(Q\),
with at most a finite exceptional set on evaluation.
This argument applies separately to the finitely many
events needed for inclusion-exclusion. The required mixed
zero/positive event is the probability of all unit-depth
zeros minus the union of its zero marks with depth zero,
so inclusion-exclusion makes that too a rational
function of \(q\) outside a finite set. Such a function
cannot be zero at infinitely many odd \(f_0\) and positive
at infinitely many even \(f_0\). This is the claimed
obstruction in a fixed residue characteristic.

For a ramification contrast, fix any odd prime \(p\) and use
\(\,f(x)=x^2-p\) with one input. Compare \(\mathbb Q_p\) with
the totally ramified quadratic local field defined by
\(\pi^2=p\) (Eisenstein). Both have residue size \(q=p\).
In the first field a root modulo \(\pi\) must be zero,
and \(v(x^2-p)=1\) for every \(x\) in that residue class.
There is one solution at \(L=1\) and none at \(L\ge2\).
In the second field there is one solution at \(L=1\)
and \(q\) at \(L=2\). For \(L\ge3\) write \(x=\pi u\);
the condition is \(u^2-1\equiv0\pmod{\pi^{L-2}}\) with
\(u\) specified modulo \(\pi^{L-1}\). Its two simple roots
each have \(q\) choices of the last digit. Hence there are
\(2q\) solutions at every \(L\ge3\). The guarded simultaneous
series is a polynomial in the first field and has a
genuine simple pole \(T=q^{e+1}\) in the second, by (2) and
the nonzero geometric tail. The ambient joint laws differ
already at finite depth two. Both fields have
characteristic zero; no comparison with an equal
characteristic field is needed for this obstruction.

### Many true poles in a sparse marked system

For any integer \(k\ge1\), use the single equation \(x^k=0\)
on one input and a binary powering circuit of size \(O(\log k+1)\).
There are \(O(\log k+1)\) marked columns and triples, with the
absolute degree bound of Section 4. For \(L\ge1\), the normalized
input success probability is exactly \(q^{-\lceil L/k\rceil}\),
in every characteristic and ramification. By (2), putting
\(W=Tq^{-e}\), the guarded simultaneous-depth series is
\[
    \kappa_q\sum_{L\ge1}q^{-\lceil L/k\rceil}W^L
       =\kappa_q\,\frac{q^{-1}\sum_{j=1}^k W^j}{1-q^{-1}W^k}.        \tag{6}
\]
The denominator has \(k\) distinct roots over \(\mathbb C\).
At each of them \(W^k=q>1\), so \(W\ne1\) and
\(\sum_{j=1}^k W^j=W(1-q)/(1-W)\ne0\). They all survive, with
positive real radius \(q^{e+1/k}\); after the usual conversion
of a threshold series to an expectation of a valuation power,
the only additional possible zero factor is \(1-T\), which
cancels none because the pole modulus exceeds one. In particular
the reduced denominator degree is exponential along \(k=2^a\)
with \(O(a)\) input columns and triples. Formula (6) is itself
a short compressed expression. This phenomenon concerns a
*guarded minimum* of the selected depths, not a claim about
the denominator degree of every specialization of the ambient
joint function.

These obstructions lie at three-column marked minors;
they do not contradict the universal residue-size
numerators for the two-column wedge model. Belkale and Brosnan's Theorem 10.1, Remark 10.2
and proof of (10.1) already use partial rank marks, the same
four-point frame, arithmetic on an affine axis, and an exact
product fibre over \(\mathbb Z\) with unit scales. This
realization mechanism and its basic residue-field counting
consequence are prior work, not new claims here. The contact
extension specifies unit pivots for all truncated rings,
removes high occurrence in the marked determinant system,
and identifies the full independently capped overshoot law
and explicit local pole changes. See UPSTREAM.md for the
distinction from complete-rank realization results.
Nothing here asserts a corresponding functorial realization
by one fully specified matroid.
