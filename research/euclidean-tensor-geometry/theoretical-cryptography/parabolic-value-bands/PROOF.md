# Bounded lookback for parabolic value bands

The critical case is a rank-one quadratic with an independent linear
coordinate. On a fixed union of positive-cost semilinear sectors,
its distinct scalar values have a rational leading coefficient.
The coefficient is an integral of finitely many piecewise-affine
interval differences. The main ingredient is a **uniform finite
lookback**, including near the axis where naive spacing estimates
allow unboundedly many potentially overlapping rows.

## 1. Model and main theorem

A sector consists of v∈Z², finitely many a_i∈Z², positive integer
costs w_i, and a nonnegative integer offset d. At budget N it gives

    X(N) = {v + Σ_i a_i m_i : m_i≥0 integers, d+Σ_i w_i m_i≤N}.

Take any fixed finite union of such sectors, and apply the same map

    f(t,z) = A t² + z,  with fixed positive integer A.             (1)

Write V(N) for the number of distinct outputs. The rank of a sector
is the rational rank of its direction vectors a_i.

**Theorem.** If some sector has rank two, then

    V(N) = C_2 N² + O(N),

where C_2>0 is a computable rational number. The implicit constant
can also be bounded effectively. Section 4 gives the exact finite
interval-integral formula. If the maximum rank is one, then

    V(N) = C_1 N + O(√N),

where C_1>0 is a computable rational number, with effective error;
if all nonconstant lines are vertical, or if none are vertical,
the error here is O(1) and the count is eventually a quasi-polynomial.
If all ranks are zero, the count eventually stabilizes. The inputs
are the fixed finite sector lists; no complexity bound in their size
is asserted. The theorem also applies to a common rational form
a t²+z with rational t,z on rational sectors and a≠0, by fixed
scaling and, if necessary, negating the scalar output.

Consequently, every scalar observation of commuting rational
unipotent matrices of dimension at most three, restricted to a
semilinear Parikh domain of fixed positive letter costs, either
eventually stabilizes or admits a positive rational leading
constant of integer degree one or two. Dimension two always gives
an eventual quasi-polynomial. Already in dimension three an
exact floor-square-root fluctuation can destroy that property.
In dimension four even pure power-order growth can fail.

## 2. Lattice point reduction

For each sector let L=Σ_i Z a_i and P=conv(0,a_i/w_i). Put
r=rank L. When r≥1, its attainable points differ from

    (v+L) ∩ (v+N P)                                               (2)

by O(N^(r−1)) points, effectively in the sector data. Here all such
sets are interpreted in their own affine plane. For a proof, in
L×Z adjoin the unused-cost generator (0,1) to the generators
(a_i,w_i). Their generated group is exactly L×Z. After subtracting
the floors of cone coefficients, a point of the saturated cone
has remainder in a fixed bounded set of this lattice. Choose a
signed generator expression for every lattice point in that bounded
set, and choose one nonnegative offset per generator making all
those finitely many expressions nonnegative. Their sum g*=(γ,τ)
is an effective conductor: g* plus every lattice point of the cone
lies in the generator semigroup. Thus at budget N the true points
lie between the saturated slices at time N−d and at time N−d−τ
translated by γ (for N≥d+τ). Their discrepancy with (2) is in
constant-width bands about finitely many facets. In a lattice basis
each band has O(N^(r−1)) points, since fixing r−1 coordinates
bounds the remaining coordinate to a constant-width interval.
All translates and coefficients used here are effective.

Once the points are sent through (1), a symmetric difference of B
input points changes the number of distinct outputs by at most B.
For rank two, one may therefore discard rank-zero and rank-one
sectors at cost O(N), and replace each (2) by

    (v+L) ∩ NP,                                                  (3)

with the **same affine coset** but unshifted polygon. Full rank ensures
that this second replacement changes only O(N) boundary points. This
unshifted polygon contains the origin, a key fact in §3. Reflecting
each sector in t=0 and keeping t≥0 leaves its output set unchanged
if the original sectors are retained as well. Perform this reflection
on the polygons and the affine cosets of (3). A polygon whose
nonnegative projection reaches only t=0 then contributes O(N) points
and can be discarded. The remaining full-dimensional rational
polygons P_i project to [0,T_i] after restricting t≥0, with T_i>0,
and have rational vertical sections I_i(x) containing their two
affine boundary functions wherever nonempty. The functions are
piecewise affine and continuous on the closed projection interval;
outside it the section is empty.

Choose a positive common modulus M with M Z²⊂L_i for every remaining
rank-two lattice. Hence each affine coset is a union of congruence
classes (t,z)≡(r,q) mod M. This is an exact membership description.
For a fixed column t with r=t mod M, write I_(r,q)(x) for the union of
I_i(x) over all polygons admitting that phase pair. Its finite-budget
slice is exactly

    z ∈ (q+M Z) ∩ N I_(r,q)(t/N).                                (4)

The coordinate z can be negative. We do not assume that each
phase pair is present or that its interval union is connected.

## 3. A uniform finite lookback

Assign an output to its **smallest** nonnegative column t.
Within that column each different z gives a different value.
An earlier column s=t−k gives the same output precisely at

    z'=z + A(2tk−k²).                                             (5)

The predecessor of a phase pair (r,q) at offset k thus uses

    r'=r−k mod M,       q'=q+A(2rk−k²) mod M.                     (6)

These depend only on k mod M. In z-coordinates of the current
column the earlier real slice is

    N I_(r',q')((t−k)/N) − A(2tk−k²).                             (7)

The equality of integer phases makes membership in those real
intervals precisely the appropriate old integer membership test.

We prove that a fixed K and a fixed t_0 exist, computable from the
data, so that for all sufficiently large N and all t≥t_0, checking
only offsets 1≤k≤K decides whether a present output is new. A
possibly empty slice or phase may always be ignored. The analogous
limit calculation with normalized intervals and shifts −2Akx,
x=t/N>0, also needs only these K offsets.

Away from the axis this is immediate. If t≥ε N, and if all vertical
coordinates of P_i have absolute value at most B, a coincidence
forces A(2tk−k²)≤2BN, whereas A(2tk−k²)≥A t k for 1≤k≤t.
Thus k≤2B/(A ε). In the normalized model the same conclusion
holds for a shift of magnitude 2Akx.

Near the axis, take ε>0 smaller than the first positive breakpoints
of all the boundary functions and smaller than all T_i. Write

    I_i(x) = [a_i+b_i x, c_i+d_i x]   for 0≤x≤ε,

where a_i≤0≤c_i because (0,0) is in each polygon. Call the
interval wide if c_i>a_i and narrow otherwise. A narrow interval
has a_i=c_i=0. All slope bounds and the positive intercept widths
are fixed independently of ε once this initial branch is selected.

**Current intervals.** For a wide present interval of phase (r,q),
the same polygon at offset M has exactly the same compatible phase.
If t≥t_0≥M then t−M is present in the initial branch. Its left
endpoint, relative to the current left endpoint, changes by
−2AMt+AM²−b_i M, which is nonpositive for sufficiently large t_0.
Its right endpoint in the current z coordinates is

    c_i N + (d_i−2AM)t + AM²−d_i M .

For sufficiently small ε and sufficiently large N, this is at or
above the current left endpoint: the positive intercept width
(c_i−a_i)N dominates the term O(t)+O(1). Thus this predecessor
covers the current interval from the bottom up to that right
endpoint, except that it may cover the whole interval. Any survivor
satisfies z≥−R t for a fixed effective R, since c_i≥0 and t≥1.
The same lower bound holds for every point in a narrow current
interval from its endpoint formula. With positive R enlarged if
needed, the normalized near-axis survivors likewise have y≥−R x:
the same own offset M removes the bottom of a wide current slice.
All these statements permit some phases or some candidates to
have no survivors.

**Narrow predecessors.** The top of a narrow predecessor at s=t−k,
after its shift back, is at most

    |d_i|t − A t k .

For k>(max_i |d_i|+R)/A it is below −Rt, so this predecessor cannot
delete a survivor. In the normalized model its endpoint is
d_i x−2Akx and the same bound works.

**Wide predecessors.** For each source polygon i and compatible
offset class, let h∈{1,…,M} be its first positive offset. Choose a
last offset k_h in that class with b_i−2A k_h<−R−1. These choices
can be made once for all phases. By taking t_0 larger, all offsets
from h through k_h have t−k≥0, and the last left endpoint in current
coordinates is

    a_i N + (b_i−2A k_h)t + A k_h²−b_i k_h  ≤  −R t.

This uses a_i≤0 and dominance over the fixed constant. The finitely
many shifted intervals for offsets h,h+M,…,k_h overlap consecutively
for ε small and N large. In fact their left and right endpoints
differ from a_i N and c_i N respectively by O(t)+O(1), uniformly
over those **fixed** offsets, so the positive intercept width again
dominates. No more distant offset in this class can extend the right
endpoint past that of the nearest predecessor s_0=t−h. For any
earlier s≥0 in that class the difference of absolute upper endpoints
is

    [A s_0²+c_i N+d_i s_0] − [A s²+c_i N+d_i s]
       = (s_0−s)(A(s_0+s)+d_i) ≥ 0,

on taking t_0 large enough. This comparison includes s=0. The
finite predecessor group therefore covers every possible deletion
by this entire class **above −Rt**. The calculation is identical
for normalized slices: omitted old offsets only move the right
endpoint further left, the last retained left endpoint is ≤−Rx,
and positive intercept width guarantees consecutive overlap.

Take ε rational satisfying the finitely many strict width estimates
above. Finally take K to bound M, the narrow cutoffs, all k_h, and
the away-axis bound. We may take t_0≥K so all tested offsets exist
as nonnegative positions. There is no circular dependence: only
the finitely many near-axis offsets and intercept widths determine ε;
the away-axis cutoff is chosen afterward. This proves uniform
finite lookback. The shared-origin restriction is substantive: §7 gives explicit
failure of any uniform cutoff without it.

## 4. Rational integral and effective O(N) error

Put x=t/N. For a phase pair (r,q) let

    ℓ_(r,q)(x) =
      length( I_(r,q)(x) \
              union_(k=1,...,K) [I_(r−k,q+A(2rk−k²))(x) − 2Akx] ),

where phases reduce modulo M and length is real one-dimensional
Lebesgue measure. Values at finitely many discontinuity points
do not affect the integral. The expression is a finite rational
piecewise-affine function: split at the polygon boundary breakpoints
and at equalities between the finitely many rational affine
endpoints, after which their order is fixed. Thus the number

    C_2 = M^(−2) Σ_(r,q mod M) ∫_(0,∞) ℓ_(r,q)(x) dx              (8)

is computable and rational. Every integral is over bounded support.

For large N, (7) differs in each of its endpoints from the corresponding
N times shifted limiting interval by O(1), uniformly over t and k≤K.
Indeed the shift contributes A k² and the change in a fixed affine
endpoint over k/N contributes only a constant. A finite number of
columns at the lattice-scale neighborhoods of projection boundaries
can be excluded at total cost O(N): at most O(K+1) columns per fixed
boundary allow a section to be present on only one side of this
comparison. Within a projection interval the piecewise-affine
endpoints are Lipschitz across internal breakpoints. The remaining
integer interval union minus predecessor intervals has a bounded
number of components, and a bounded change in each endpoint changes
only O(1) phase-compatible points. Counting integers in a given
arithmetic progression in a bounded number of intervals with open
or closed endpoints gives its total length divided by M plus O(1).
Hence, at each retained column of residue r, the exact count of
new values of phase q is

    (N/M) ℓ_(r,q)(t/N) + O(1).

Columns t<t_0 have altogether O(N) candidates and contribute O(N)
to both the true and the approximation counts. Summing over t≡r
mod M replaces the normalized sampled lengths by their integral
with mesh M/N; the error in the unnormalized sum is O(1) by the finite
total variation of the piecewise-affine length. Multiplying by
N/M and summing phases gives (8) with O(N) error. All constants above
are obtained from the polygon slopes, widths, lattices, and the
fixed data, so the error is effective.

The coefficient is strictly positive. Take a full-dimensional
subpolygon away from t=0 in one represented phase pair of a rank-two
item. It contains c N² such points for some c>0 by elementary
lattice point counting. Among these points every scalar value has
only bounded multiplicity: if it occurs at two columns, their
offset is bounded by the away-axis estimate, and at a fixed column
the z is uniquely determined. This lower bound, together with the
asymptotic, shows C_2>0.

## 5. Rank at most one

Rank-zero sectors contribute finitely many constants. A rank-one
sector in a vertical line has t fixed and its image under (1) is
an affine arithmetic progression in one rational coordinate, with
attained indices in a linearly growing interval up to O(1) holes
by §2. Its exact attainable relation with the budget is Presburger.
The union of all such images has an effective positive rational
coefficient of N if nonempty; it is found by finite progression
and interval overlaps. The exact count is eventually a quasi-polynomial.

On a nonvertical line, write z=βt+η. Completing the square gives

    f(t,z) = A(t+β/(2A))² + γ,     γ=η−β²/(4A).

There are finitely many different γ. Within one group with fixed γ,
distinct values correspond exactly to distinct |t+β/(2A)|. Clear a
common denominator, then the attainable absolute coordinates with
budget form a Presburger relation, and their leading coefficient is
again computed by the overlap of one-dimensional arithmetic
progressions and linearly growing intervals (split at sign zero).
Between groups with different γ, equality requires a difference
of squares equal to a fixed nonzero rational number. After
clearing common denominators this is (u−v)(u+v)=H for fixed nonzero
integer H, so there are only finitely many candidate equalities.
Their total contribution is bounded effectively, and it stabilizes
because the available budget sets are increasing. Thus the union
of all nonvertical images also has an effective positive rational
linear leading coefficient if nonempty, and is eventually a
quasi-polynomial. This includes possibilities for several sectors
on the same line with distinct offsets and cosets.

With both types present, any common output has magnitude O(N)
because it arises from a vertical sector. The nonvertical square
argument is therefore O(√N) in absolute value, yielding O(√N)
possible values on its fixed-denominator lattice. This justifies
adding the two positive rational constants and the stated error.
At least one rank-one sector has Θ(N) scalar values, since an
ordinary affine progression is injective and a nonconstant
quadratic is at most two-to-one on a line. In all these statements
no effective integer factorization is needed: simple upper bounds
on the divisor lists of fixed constants suffice (or finite trial
enumeration, if exact intersections are desired).

## 6. The unipotent dimension thresholds

For a commuting family of unipotent rational matrices M_a, put
N_a=log M_a using the finite series. The N_a commute and are
simultaneously strictly upper triangular in a rational basis: take
a common kernel vector by restricting successively to invariant
nonzero kernels, then proceed on the quotient. On a word with
Parikh vector n, the scalar observation is
u exp(Σ_a n_a N_a) v. In dimension at most two all products of two
strictly upper triangular matrices vanish, giving an affine output.
For any effective semilinear input domain and positive costs,
membership of a distinct scalar output under its budget is an
effective Presburger predicate after a fixed denominator clearing;
one-parameter Presburger counting gives an eventual quasi-polynomial.
The leading behavior is constant or positive rational linear.

In dimension three, if (Σ n_a N_a)² vanishes identically then the
same argument holds. Otherwise some rational combination J has
J²≠0. It is a cyclic nilpotent of index three. Any matrix commuting
with it is a polynomial in J: its value on a cyclic vector uniquely
determines the polynomial and then the entire matrix. Thus
Σ n_a N_a=T(n)J+U(n)J² for rational linear forms T,U. Expanding
the exponential gives

    u v + T(n) u J v + [U(n)+(T(n)²/2)] u J² v.

If the coefficient of T² is zero this is affine. Otherwise it
is a common rational rank-one quadratic plus an independent or
possibly dependent affine coordinate. The affine Parikh sectors
give exactly the input model of §1 after integer scalings of
the two coordinates and the output. This yields all the above
main-term conclusions.

Dimension three is already not eventually quasi-polynomial in
general. With J=E_12+E_23, choose matrices exp(J) and exp(J²/2),
row e_1^T and column 2e_3. Their observation is x²+y. For
the regular language a*∪b* and unit costs, outputs are the union
of squares from 0 to N² and consecutive integers from 0 to N,
so the count is exactly 2N+1−floor(√N). Its fluctuation is
unbounded and sublinear along every fixed residue class, which
is incompatible with an eventual polynomial after the linear term
on any residue class. This also shows that the mixed rank-one
error O(√N) cannot generally be decreased in order.

Dimension four is already not always of pure power order. In the
four-dimensional algebra Q[x,y]/(x²,y²), multiplication by 1+x
and 1+y gives commuting unipotent matrices; start at 1 and observe
the xy coefficient. At Parikh counts i,j the output is ij. At
unit cost i+j≤N these distinct products contain a square
multiplication table of side floor(N/2), and are contained in one
of side N, with the extra value zero. Ford's multiplication-table
theorem gives order

    N² / ((log N)^δ (log log N)^(3/2)),
    δ = 1 − (1+log log 2)/log 2 > 0.

Thus it is neither comparable to N^α for any α<2 nor comparable
to N², and α>2 is excluded by the trivial upper bound. This example
uses Ford's cited theorem; there is no new multiplication-table
estimate here.

## 7. A rank-two phase example

For z=y≥0 and t+y≤N, the section is [0,1−x] with one phase.
The first predecessor shift is −2x for A=1, and any more distant
predecessor has no larger top. Thus length is min(1−x,2x);
its integral is 1/3. In the same geometry with z=3y instead,
the nearest compatible positive offsets for t≡0,1,2 (mod 3)
are respectively 3,2,1, because the output phases are t² mod 3.
The length for offset k is min(3(1−x),2kx), giving

    C_2 = [3/5+6/7+1]/9 = 86/315.

This demonstrates that phase selection matters even for one very
simple budget triangle. The main theorem includes arbitrary
finite signed-slope sectors and does not rely on the nesting
special to these two examples.

The checkers also use three mixed sectors, with all varying costs
one. Their respective directions are (1,0),(0,2),(0,−2);
(1,−3),(1,−1); and (−2,2),(−1,3). The second starts at v=(0,1)
with budget offset 2, and both others start at the origin with
zero offset. After reflecting the third, their congruence patterns
modulo four are respectively z even, z≡t+1 mod 2, and z≡3t mod 4.
The exact rational interval arrangement gives C_2=9/8. Separate
raw sector enumeration checks its O(N) scale on finite examples.

For completeness, the shared-origin assumption cannot just be
removed from the bounded-lookback claim for scaled arbitrary
polygons. Take the polygons in coordinates (x,y)

    P_0 = {0≤x≤1, 0≤y≤x/2},
    P_1 = {0≤x≤1, 1≤y≤1+x/2},

use both full lattices, and take A=1. For arbitrarily large integer
k set t=2k and N=3k². The current point (t,0) in NP_0 has the same
output as (t−k,N) in NP_1. An earlier column with offset h has
required z=t²−(t−h)². For 1≤h≤t this is at least t, and so
exceeds (t−h)/2, ruling out NP_0. For any fixed proposed K and k
large in comparison, every h≤K gives z≤4kK<N, also ruling out NP_1.
Thus the minimum compatible predecessor offset is unbounded in
this enlarged polygon model. The fact that each admissible budget
polytope itself contains (0,0), even when its congruence coset does
not, is what prevents this phenomenon in the theorem.
