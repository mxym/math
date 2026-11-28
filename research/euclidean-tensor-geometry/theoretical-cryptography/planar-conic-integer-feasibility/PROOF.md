# Integer points in planar regions bounded by conics

A finite Boolean combination of rational quadratic sign tests in
two variables has a decidable integer feasibility problem, even
without boundedness or convexity. The essential case is a strip
whose width shrinks at infinity. If its two endpoints have the
same quadratic-irrational asymptote, all its integer points are
on finitely many effective Pell norm levels. If they instead
have the same square-root asymptote, all integer points are on
finitely many rational parabolas. This yields a second
decidability theorem for Presburger-guarded reachability of
commuting rational unipotent systems in cyclic dimension four.

## 1. Statements

**Conic theorem.** Given a finite Boolean formula in sign tests
of polynomials in Q[X,Y] of total degree at most two, one can
decide whether its solution set in Z² is empty, finite nonempty,
or infinite. In the finite case one can list all solutions.
Congruence atoms for integer polynomials modulo fixed positive
integers may also be included. No bound on the number of
polynomials or on the size of the region is assumed; no
complexity claim is made.

**Reachability theorem.** Let M_1,…,M_k be commuting unipotent
rational matrices and let v be a rational initial vector. Suppose
the span of all products M_1^(n_1)…M_k^(n_k)v, n_i≥0, has
dimension at most four. Given a Presburger condition on the
nonnegative integer count vector n and on the resulting state in
fixed denominator-cleared coordinates, one can decide whether
some n meets that condition. In particular one may impose a
semilinear Parikh constraint and a scalar, vector, or Presburger
target on a fixed linear observation of the state. Conventional
four-dimensional models satisfy the dimension hypothesis, but
the dimension of the full matrix algebra need not be four.
The new scope is the general Presburger guard, not exact
full-state reachability alone; that special case can often be
linearized directly using the logarithm of the fixed target.

For the last statement the denominator-clearing factor can be
chosen effectively from the matrices and v; the observable is an
explicit rational polynomial in n with bounded coefficient
denominators. A Presburger condition refers to the unambiguously
specified integer coordinates after this clearing. The theorem
does not assume a finite time budget or that the admissible
integers form one interval.

## 2. Stable real vertical cells

For the conic theorem, first split into residue pairs modulo
a common multiple of all moduli, and apply the integer-affine
substitution (x,y)=(r+M u,s+M v) for each accepted residue
pattern. Integer polynomial congruences are constant on each
pair. We may then omit them until arithmetic restrictions
are reintroduced by a later parameterization.

Use the unimodular shear (X,Y)=(x+a y,y), with integer a
chosen to avoid finitely many zeros. For every nonconstant
polynomial of degree two, choose a with its top homogeneous
form nonzero at (a,1). For every degree-one polynomial choose
the analogous nonzero evaluation. Therefore every genuinely
quadratic boundary is a quadratic polynomial in y with a fixed
nonzero coefficient of y², and every linear boundary has a
fixed nonzero coefficient of y. This argument uses the entire
top homogeneous form, so reducible and rank-one conics are not
exceptions. Constant tests can be included directly. Treat
x→+∞ and x→−∞ separately by reflecting x for the latter.

Consider sufficiently large positive x. When a quadratic has
real roots there, its two root formulas (or one repeated root)
are

    y = [−(B x+E) ± sqrt(Δ(x))]/(2A),     A≠0,

where Δ is a rational polynomial of degree at most two.
Nonreal roots do not contribute boundaries. Linear boundaries
are affine rational expressions. The real root branches can
be ordered on such a tail, merging equal branches, and the
sign-test formula accepts a fixed set of vertical open intervals
and individual branch points. This ordering and acceptance
pattern is effective. For example the finitely many branch
graphs are semialgebraic (use the nonnegative square root),
and pairwise order and the truth patterns on the resulting
horizontal-parameter cells are decidable by real quantifier
elimination and univariate real-root isolation. In a single
parameter each such real-semialgebraic truth set is a finite
union of intervals and points. Take one common integer x_0
beyond all its finite transitions. Thus exact comparisons
rather than floating approximations determine the cells.
Unbounded open intervals may occur, including the entire
vertical line.

For each integer x in the remaining bounded central range,
substitution gives a univariate degree-at-most-two sign formula.
Its exact intervals and points are computable, so one can decide
whether it contains infinitely many integers and otherwise list
them. A branch point on the unbounded tails can be viewed as a
closed singleton interval. It suffices to analyze each tail cell
that is accepted by the original formula.

For any finite endpoint y(x) its asymptotic expansion is

    y(x) = α x + β sqrt(x) + γ + error.                           (1)

The coefficients have the following exact properties:

- If Δ has degree two with positive leading coefficient,
  β=0, and the error is O(1/x). Both α and γ belong to the
  real field obtained by adjoining the square root of the
  leading coefficient of Δ. If α is irrational, this field is
  exactly Q(α), a real quadratic field.
- If Δ has degree one with positive leading coefficient,
  α,γ∈Q, β≠0 and β²∈Q_(>0). The error is O(1/sqrt(x)).
- If Δ is constant and nonnegative (including zero), or the
  boundary is a line, β=0 and α∈Q. The expansion is exact
  with a real algebraic γ.

These follow from the quadratic formula and expansion of the
square root, e.g. sqrt(A_2 x²+A_1 x+A_0)=sqrt(A_2)x+
A_1/(2sqrt(A_2))+O(1/x) when A_2>0. Negative leading sign
eventually yields no real branch. Error bounds with rational
constants and a common threshold are effective: one can derive
them from the square-root identity, or enumerate rational bounds
and certify them by real quantifier elimination, with termination
given by the expansions. All comparisons of the displayed
coefficients are exact comparisons of algebraic numbers.

## 3. Thick cells and rational-slope cells

An accepted interval with an infinite endpoint contains
infinitely many integer points. If two finite endpoints differ
in their α or β, their positive width tends to infinity, and
the cell contains an integer for all sufficiently large
integer x. The same is true for any positive width eventually
strictly greater than one; this shortcut is not needed below.

Otherwise the two endpoints have common α,β. First suppose β=0
and α is rational. The cell lies in |y−α x|≤B for an effective
fixed B, including the case of a singleton. Clear the denominator
of α. Every integer point is on one of finitely many rational lines
y=α x+c, using c in a known bounded denominator lattice. On such a
line y is integral on computable residue classes of x. Substitute
the line in the original formula, keep x≥x_0, and use exact
univariate sign intervals on these residue classes. This gives
emptiness and finiteness and, if finite, enumerates the possible x.
We may check the original formula rather than only the particular
cell; any admitted point is a valid point, and this cannot suppress
any candidate from the cell.

Next suppose the limits of the width are separated, namely that
the two constant terms γ_lower,γ_upper differ positively, while
this is not the preceding rational-slope case. Choose a fixed
nonempty open interval strictly between these terms. For all large
x, its translate by α x+β sqrt(x) is inside the accepted cell.
If α is irrational then β=0. The fractional parts of the irrational
rotation α x are dense and recur infinitely often in every open
subinterval; hence a translated interior interval contains an
integer infinitely often. If β≠0, α is rational. Restrict x to one
residue class clearing the denominator of α. On that progression
β sqrt(x) is monotonic, unbounded in absolute value, and successive
increments tend to zero in absolute value. Its fractional parts
visit every open subinterval of the circle infinitely often.
Indeed for increasing terms it eventually crosses each arbitrarily
large translate of a smaller closed interval in steps less than
that interval's length, and decreasing terms are analogous.
The same integer-existence conclusion follows. This proof avoids
any claim of equidistribution for a general polynomial phase.

All remaining cases have common α,β,γ at their endpoints, and
are genuinely thin. The rational β=0 case was already handled.
In the next section exact equality or openness of the interval
endpoints will be decided by substitution of the resulting
arithmetic candidates, not by testing only the estimates in (1).

## 4. The two thin arithmetic models

**Quadratic-irrational slopes.** Here β=0, and all integer
points satisfy |y−α x−γ|≤C/x for x≥x_0≥1. By (1), the two
endpoints have their γ in the same quadratic field Q(α).
Write α=a+b sqrt(D), γ=c+d sqrt(D), with a,b,c,d rational,
b≠0, and D a positive nonsquare integer. For a common denominator
L set

    U=L(y−a x−c),          V=L(b x+d).

Both U,V are integers. Their difference U−sqrt(D)V is O(1/x),
while their sum U+sqrt(D)V is O(x). Hence

    U²−D V²=h

for h in a fixed effective bounded set of integers. This is an
exact necessary condition, not a rounded surrogate. The map to
(U,V) has an invertible affine rational inverse, with x recovered
from V because b≠0. To retain both original coordinates integral
it suffices to impose their fixed denominator congruences on U,V.

Here is a direct effective treatment of each norm level under
**all** original sign tests and congruences. For h=0 the only
integer pair is (0,0). For h≠0 choose a positive Pell unit
ε=p+q sqrt(D)>1 with p,q integers and p²−Dq²=1, found by
continued fractions (the least unit is not required).
Every nonzero element U+V sqrt(D) of norm h can be multiplied
by a power of ε so that its first real absolute value lies
in [1,ε), of either sign. Its other absolute embedding is then
at most |h|, so the resulting U,V have explicitly bounded
coordinates. Enumerate all these finitely many seed pairs, with
both signs. Multiplying by ε acts by an integral matrix of
determinant one, including inverse multiplication. Thus modulo
the fixed inverse-map denominators and any retained congruences
its orbit is periodic in both directions, computably.

On each seed orbit, x and y after inversion are affine Laurent
polynomials in z=ε^k, with algebraic coefficients; k varies over
all integers. Substitute them into each original sign test and
the bound x≥x_0. Each test becomes a Laurent polynomial sign in
z>0; clear a power of z without changing signs. If a polynomial
is identically zero treat it directly. Otherwise its finitely
many positive real roots can be isolated, and its sign is
constant near zero and near infinity. Choose effective integer
cutoffs for k in both directions, so these signs are fixed beyond
them. Between the cutoffs there are only finitely many k to
check exactly. On a tail, the permitted residue classes of k
repeat periodically; each admitted class gives infinitely many
distinct points, or none. This decides each orbit exactly,
including equalities and strict inequalities of the input.
Every potential thin-cell point lies on one of these finitely
many norm families; any additional members are tested against
the original formula.

**Square-root slopes.** Here β≠0 and α,γ∈Q. Every integer
candidate satisfies

    y−α x−γ = β sqrt(x)+O(1/sqrt(x)).

Let V=L(y−α x−γ) be integral after denominator clearing and
write (Lβ)²=m/r with positive integers m,r. Squaring forces

    r V²−m x=h

for an effective bounded integer set of h: the product of
O(1/sqrt(x)) and O(sqrt(x)) is O(1). For each h this gives

    x=(r V²−h)/m,       y=V/L+α x+γ.

The original integrality conditions are congruences of integer
polynomials in V modulo fixed denominators. They become
ordinary fixed-period tests on V. Substitute the expressions
in all original sign conditions and x≥x_0, and determine the
finite intervals and tails on which these univariate polynomial
signs agree. The method allows V positive or negative, and
checks the original formula rather than mistaking a squared
condition for a sufficient one. Finite enumeration and a
tail congruence test again decide and list as required.

Together the central range, thick and rational-slope cases,
and the two thin cases prove the conic theorem. If a candidate
processor tests extra points, each is checked in the original
formula, and it cannot cause a false positive or false infinity.
If all processors report finite lists, their finite union
contains all genuine points by the exhaustive cell classification;
duplicates can simply be removed. The result concerns two
integer variables and total degree at most two. It does not
claim an algorithm for arbitrary planar algebraic curves or
arbitrary systems in more integer variables.

## 5. An effective one-parameter linear tool

We give the precise elementary consequence of the
one-parameter Presburger framework needed below. Suppose a
finite Boolean combination of relations is linear in a tuple
of integer unknowns, with coefficients polynomial in one
distinguished integer parameter t; congruences have fixed
moduli. It is decidable whether there exist t and unknowns
satisfying it. Treat t≥2, t≤−2 after replacing t by −t, and
the remaining three values separately. For a fixed t the
problem is ordinary Presburger.

Reduce the Boolean combination to a finite disjunction
of conjunctions. Clear denominators, introduce nonnegative
slacks for inequalities, split signed unknowns into differences
of nonnegative unknowns, and write fixed congruences as
equalities with integer quotient variables (split those as
well). Strict signs of integral expressions are shifted by
one; a negated congruence can be split over the other residues.
We are left with systems A(t)z=b(t) in nonnegative integer z.

If such a system has a solution at a fixed t, it has one all of
whose coordinates are bounded by an effective polynomial in
t. Here is a direct small-witness argument. Put Δ=max(1,
max absolute entry of A), and choose B larger than the
bound m! Δ^m for the determinants of all square minors of
an m-row matrix (take a trivial case if m=0).
Choose the lexicographically first feasible nonnegative z,
which exists by successively minimizing its coordinates.
The columns with z_j≥B are linearly independent. If they
are dependent, select independent columns plus one more
in their span, and use a nonzero dependence with bounded
integer coefficients obtained by clearing a nonzero
minor. Every coefficient has absolute value ≤m! Δ^m
by Cramer's rule, including for one zero column. Choose
the sign that decreases the earliest nonzero coordinate;
all coordinates stay nonnegative, contradicting the choice.
Once all other coordinates are fixed below B, the independent
large columns solve a linear system whose right side has
absolute entries at most ‖b‖_∞+nBΔ. Cramer's rule on a
nonzero minor bounds their values by a fixed polynomial
in the original coefficient magnitudes. Because all
input coefficients are polynomials in t, this is a
polynomial(t) bound with effectively known constants
for the fixed conjunction.

For t≥2 choose a fixed L with all these witnesses <t^L.
Write each coordinate in base t with L digits in
{0,…,t−1}. In a single equality the expanded difference
between two sides has the form Σ_s u_s t^s, where each
u_s is an integral affine combination of the digits with
fixed coefficients, and the number of positions is fixed.
There is a known C with |u_s|≤C t for all allowed digits.
The sum vanishes exactly when there are integer carries
c_s satisfying

    c_0=c_final=0,          u_s+c_s=t c_(s+1)

at every position. Necessity follows by repeated exact
division by t and sufficiency by telescoping. Every carried
c_s obtained from the recurrence has |c_s|≤2C by induction
for t≥2. Enumerating the fixed finite carry choices now
leaves only an ordinary Presburger formula in the digits
and t: each product t c_(s+1) is linear since its carry is
fixed in a branch. Its satisfiability is decidable. This is
the base-parameter technique of the cited parametric
Presburger work; this proof isolates the existential
fragment and proves the small-witness and carry bounds
needed directly.

## 6. Reachability in cyclic dimension at most four

Take logarithms N_i=log M_i by the finite nilpotent series.
The N_i are commuting rational nilpotents. They can be
simultaneously strictly upper triangularized over Q:
intersect their kernels successively on invariant nonzero
subspaces to get a common zero vector, then pass to the
quotient and induct. The algebra B=Q[N_i] is therefore
Q times the identity plus the nilpotent ideal generated
by the N_i. Its cyclic quotient A=B/Ann(v) has dimension at
most four, since a class maps injectively to its value on v.
The spans using the M_i and the N_i agree because the finite
exp and log series express each family polynomially in the
other. If v=0 reachability is an ordinary Presburger check.
Otherwise A is a finite local algebra Q ⊕ m with nilpotent
maximal ideal m; the identity has nonzero class. Its
multiplication table and a basis are computable by rational
closure of the cyclic span and the induced multiplication of
representative polynomials.

The result of a count vector is the image of

    exp(U(n)),         U(n)=Σ_i n_i [N_i],

as an element of A. If m²=0 the map is affine and ordinary
Presburger suffices.

If dim(m/m²)=1, pick J∈m spanning the quotient. Then
m=(J): repeatedly use m=(J)+m² and the nilpotence, or
apply the elementary nilpotent form of Nakayama's lemma.
It follows that A is generated by J and is Q[J]/(J^e)
with e≤4. In coordinates U=tJ+uJ²+wJ³ (omit absent powers),
the exponential coordinates through degree three are

    1,        t,        u+t²/2,        w+t u+t³/6 .

After treating t as a parameter, they are affine in the
other coordinates with coefficients polynomial in t.
The coordinates t,u,w are rational linear functions of
the count vector. Rescale them to fixed integer-valued
coordinates by clearing denominators, preserving the same
affine-in-(u,w) structure. The Presburger domain and
state test may first be quantifier-eliminated in their
linear variables. After substituting the displayed
coordinates and imposing the linear equality defining
the parameter t, all remaining relations fit §5. This
covers the curvilinear cases, including the cubic term,
without bounding the input count.

In all remaining cases with m²≠0, the dimension bound
forces the Hilbert layers to have dimensions (1,2,1):
there are at least two in m/m² and one in m²; if m³≠0 an
additional nonzero layer would be needed. Thus m³=0.
Write U=t e_1+u e_2+w e_3 with e_3 spanning m². Then
the exponential has coordinates

    1,        t,        u,        w+Q(t,u),

where Q is a rational quadratic form (incorporate the factor
1/2 in its definition), since all terms involving e_3 in
U² vanish. Again clear fixed coordinate denominators. After
introducing an auxiliary integer h for a denominator-cleared
Q(t,u), keep it formally independent. Admissibility is now
a Presburger formula in the feature variables (t,u,w,h),
the affine image of the counts, and the output coordinates.
Eliminate every variable except t,u,h by ordinary Presburger
quantifier elimination. Finally substitute h by the actual
integer quadratic Q in the rescaled variables. The
resulting Boolean tests have total degree at most two
in just two integer variables t,u, with fixed-modulus
polynomial congruences. The conic theorem decides them.
Every substitution retains the original affine image
conditions and all guard congruences; it does not replace
a semilinear set by a cone or drop strict constraints.

These cases exhaust the cyclic dimension bound. The
unipotent and commuting assumptions are essential for these
normal forms. This is a decidability theorem, not a polynomial
algorithm or a claim for every commuting rational matrix
semigroup.
