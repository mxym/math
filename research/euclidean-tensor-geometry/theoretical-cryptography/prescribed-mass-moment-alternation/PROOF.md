# Exact moment orders and inverse exponents for prescribed atomic masses

## 1. The invariant and statements

Let \(W=(w_1,\ldots,w_k)\) be a list of positive real masses with
\(\sum_i w_i=1\). A configuration in the closed unit ball of \(\mathbb R^d\)
has law \(\sum_i w_i\delta_{x_i}\); slot locations may coincide, the
assignment of weights to locations is unknown, and the object to
identify is the measure, not the individual slots at a coincident point.

For two lists \(U,V\) of positive masses with the same total, let
\(s(U,V)\) be the maximum number of sign changes among the nonzero
proper prefix sums of an ordering of the signed slots \(+U,-V\).
All orderings are allowed, and zero prefix sums are omitted when
counting sign changes. Set
\[
 D(W)=1+s(W,W).
\]
One can likewise restrict to any prescribed pair of internal
orders and take their shuffles. Our sign analysis applies to that
one-dimensional variant, but the main model has unknown orders.

For an integer \(D\ge1\) let \(\Delta_D(\mu,\nu)\) denote the maximum
absolute difference of all ordinary monomial moments of total degree
from 1 through \(D\). The unit ball can be replaced by any fixed
compact ball of positive radius by affine rescaling.

**Global theorem.** \(D(W)\) is exactly the least highest degree of
consecutive moments that identifies every law with roster \(W\), in
any dimension \(d\ge1\). Moreover,
\[
   W_1(\mu,\nu)\le C\,\Delta_{D(W)}(\mu,\nu)^{1/D(W)}.
\]
The exponent \(1/D(W)\) is optimal, even if all moments through
any larger fixed finite degree are measured. One can instead use
directional power moments through the same degree from a fixed
menu of at most \(1+(d-1)\binom{3k}{2}\) rational directions, with
the same exponent and same degree threshold.

**Local theorem.** Fix a base law \(\mu_0\) with distinct support
points \(c_1,\ldots,c_r\) in the interior of the unit ball, with
masses \(m_1,\ldots,m_r>0\). Assume it is represented by \(W\).
An admissible allocation is a partition of the mass slots into
\(r\) lists with totals \(m_1,\ldots,m_r\). Set
\[
 D_{\mu_0}
  =1+\max\{\,s(U_j,V_j):
    U,V\text{ are admissible allocations},\ 1\le j\le r\,\}.
\]
Then the optimal **two-law** exponent near \(\mu_0\) is
\(1/D_{\mu_0}\), using the same global moment data as above.
The fixed-reference exponent, with the second law equal to
\(\mu_0\), is 1 if \(r=k\), and \(1/2\) otherwise.
The local claims concern exponents, not the least number of
moments for a local chart. Constants may depend on \(W\), the
base law and \(d\), but are uniform over the stated neighborhoods.

## 2. Sign changes give a quantitative lower bound

In one dimension write \(\sigma=\mu-\nu\) and
\(S(x)=\sigma((-\infty,x])\). If the signed atoms are listed
in position order, with any ordering within a tie, the values
of \(S\) on the genuine gaps are a subsequence of the resulting
signed prefix sums. Thus its number \(s\) of sign changes, after
ignoring zero intervals, is at most the corresponding maximum
over the signed orders. Coalescing or omitting zero-width intervals
cannot invalidate that bound. If \(S\) is identically zero almost
everywhere the measures agree. Otherwise
\[
   W_1(\mu,\nu)=\int_{\mathbb R}|S(x)|\,dx,\qquad
   \int x^\ell\,d\sigma(x)=-\ell\int x^{\ell-1}S(x)\,dx
      \quad(\ell\ge1).                                                \tag{1}
\]
The first identity follows by quantile coupling: for all \(x\)
at least \(|S(x)|\) mass must cross the cut, and the monotone
coupling realizes precisely that amount at almost every cut.
The second is integration by parts, since the masses agree and
\(S\) vanishes off a compact interval.

Place one root \(z_i\) between the two sign runs for each flip.
When runs meet at a jump use the common endpoint; if there is
an intervening zero segment use any point in it. The roots can
be chosen distinct (successive different sign runs contain
positive-length intervals). Choose the overall sign of
\(P(x)=\pm\prod_{i=1}^s(x-z_i)\) so that \(P S\ge0\) a.e.
For support in \([-R,R]\), \(\|P\|_{\rm coeff,1}\le(1+R)^s\).
By (1), if \(D\ge s+1\) the observed error satisfies
\[
 (1+R)^s\Delta_D\ \ge\ \int |S(x)|\prod_i|x-z_i|\,dx
       \ \ge\ \tfrac12 W_1\left(\frac{W_1}{4s}\right)^s\quad(s\ge1).
                                                                         \tag{2}
\]
Indeed \(|S|\le1\) for probabilities, so the intervals of radius
\(W_1/(4s)\) about those roots remove at most half the integral
of \(|S|\). When \(s=0\), the bound is \(\Delta_D\ge W_1\).
Since \(W_1\le2R\) on the compact interval, (2) gives the claimed
global Hölder bound when \(s+1\le D(W)\). The same argument, without
its quantitative estimate, says that a nonzero step function
with at most \(s\) sign changes cannot integrate to zero against
every polynomial of degree at most \(s\).

## 3. Every prescribed sign pattern realizes its cancellation order

We prove the matching converse without changing the slot weights.

**Knot lemma.** For fixed real nonzero signed jumps \(\gamma_1,\ldots,\gamma_N\)
of total zero, let \(s\) count the sign changes of their nonzero
proper cumulative sums in the given order. There exist strictly
increasing \(0=x_1<\cdots<x_N=1\) such that
\(\sum_i\gamma_i x_i^\ell=0\) for \(1\le \ell\le s\);
the moment of degree \(s+1\) is nonzero.

Here the case \(s=0\) allows arbitrary positive gaps and follows
directly from the fixed-sign observation above. For \(s\ge1\)
first consider \(s+1\) intervals with fixed strictly alternating
nonzero heights \(h_0,\ldots,h_s\). We want their step function
orthogonal to \(1,x,\ldots,x^{s-1}\). The existence for all amplitudes
one is Hobby–Rice; in the polynomial case it also follows directly
by minimizing \(\int_0^1|P(x)|\,dx\) over monic polynomials of
degree \(s\). A minimizer exists because this integral is a norm on
the finite-dimensional polynomial space and is coercive in the
free coefficients. Its derivative in any polynomial perturbation
of degree \(<s\) is integration against \(\operatorname{sign}P\),
by dominated convergence and the finite zero set, hence vanishes.
The sign argument of §2 forces at least \(s\) changes in \((0,1)\),
so \(P\) has exactly \(s\) distinct real roots there. Its sign,
or the negative if needed, gives the required initial step.

Vary the magnitudes continuously and linearly from one to their
target magnitudes, keeping the alternating signs. For each value
of this parameter, the moment map in the \(s\) interior knots \(y_j\)
has Jacobian
\[
             \left((h_{j-1}-h_j)y_j^i\right)_{
                            0\le i<s,\ 1\le j\le s}.
\]
It is nonsingular at any strictly ordered tuple. The set of
parameters with a solution is therefore open within the parameter
interval, by the implicit function theorem. It is closed by
compactness of the closed knot simplex: if any two adjacent
endpoints coalesce (including at 0 or 1) there are at most \(s\)
remaining positive-length intervals and at most \(s-1\) sign
changes. Some interval retains positive length and nonzero height,
so by §2 the \(s\) moment equations cannot hold there. Thus all
solutions stay interior, giving existence for the target heights.

Now start with the actual proper cumulative sums of the jumps.
Delete zero heights for grouping purposes, and select one height
from each of their \(s+1\) sign runs. Give those representative
intervals the just-constructed positive lengths and give all
others length 0. This solves the \(s\) integral equations. Fix
the nonrepresentative lengths to be a small positive number
\(\epsilon\), and use the first \(s\) partial sums of the lengths of
the representative intervals as variables, the last length being
determined by total length 1. At \(\epsilon=0\) the derivative
with respect to these variables is exactly the displayed nonsingular
knot matrix. The moment equations are polynomial in the endpoints
even at these zero lengths, so the implicit function theorem
continues them to \(\epsilon>0\) small, where all lengths are
strictly positive. This creates the actual distinct nodes \(x_i\).
Equation (1) gives the first \(s\) signed moments zero. The next
moment cannot vanish by §2 because the resulting step function
is nonzero and has exactly \(s\) sign changes. This proves the lemma.

For a signed ordering attaining \(s(W,W)\), its positive and negative
atoms from the knot lemma are two different laws with roster \(W\).
They have the first \(D(W)-1\) moments equal. This proves sharpness
of the degree bound on a line. Under the common rescaling
\(x\mapsto t x\), the transport distance is multiplied by \(t\)
and the first distinct moment is multiplied by \(t^{D(W)}\).
Every higher moment difference is \(O(t^{D(W)})\) for any fixed
finite set of higher degrees, so no larger Hölder exponent holds.

The same proof also gives an exact chamber-wise statement useful
for unequal rosters of equal total: for any fixed signed order
and strictly increasing distinct supports, the maximum number of
vanishing initial signed moments is exactly its prefix sign count.
For the maximal fully alternating case \(s=N-2\), normalized
endpoints 0 and 1 even give a **unique** moment-matching placement.
At all unit heights uniqueness follows because the stationary
monic polynomial for the \(L^1\) norm is a minimizer by convexity;
two distinct minimizers would have the same sign a.e. by equality
in the triangle inequality, hence the same \(s\) roots and would
be identical. Conversely any alternating unit-height zero
placement gives such a stationary monic polynomial. At fixed
amplitudes the solutions form a finite discrete set by
nonsingularity and compactness with boundary exclusion. The same
implicit-function argument implies that their number is locally
constant along the homotopy: any new solutions would have a
subsequence limiting to an existing one where local uniqueness
already holds. Thus the number stays one. No uniqueness is asserted
when nonrepresentative intervals are allowed to vary in the general case.

## 4. Local exponents and a finite observation menu

First consider a scalar reference law. Because each slot has
weight at least \(\min W>0\), any law at sufficiently small \(W_1\)
distance from \(\mu_0\) must have every slot in the union of
disjoint small intervals about the reference support; a slot
outside would alone require positive transportation cost uniformly
bounded away from zero. The total mass in each interval is a subset
sum of \(W\). A different total from the base mass would require
a positive minimum excess over these finitely many unequal subset
sums to travel a fixed gap to or from another cluster. For
sufficiently small \(W_1\) distance this is also impossible.
Thus each candidate's slots determine an admissible allocation,
and its signed difference with any other candidate is mass zero
in every cluster.

In (2) choose the sign polynomial for the global \(S\). Inside
each cluster take its internal sign-change roots, and between
sign-disagreeing active clusters choose a root in the middle of
the gap. All roots outside a given active cluster are separated
from that cluster by a fixed positive distance, uniformly in
the nearby laws. This includes the case of unused intervening
clusters, where \(S=0\). In the global estimate
\(\Delta_{D(W)}\ge (1+R)^{-s}\int |P S|\), retain only one
active cluster and bound the external factors below. Applying
the same deletion of short root intervals just to its internal
roots gives
\[
                  \Delta_{D(W)}\ge c\, d_j^{\,s_j+1},
 \qquad d_j=\int_{\text{cluster }j}|S| ,
\]
with \(s_j\) its observed sign changes. The global sign degree still
does not exceed \(D(W)-1\), since the full signed order uses the
two copies of \(W\). The local degree \(s_j\) is at most the maximum
for the two actual allocated lists, so \(s_j+1\le D_{\mu_0}\);
also \(D_{\mu_0}\le D(W)\) since any balanced local word can be
appended to an ordering of all remaining signed slots. Summing
the bounds on \(d_j\), for \(\Delta_{D(W)}\le1\), proves the
local two-law inequality.

To attain its exponent, use allocations and a cluster realizing
the defining maximum. Apply the knot lemma there to its two
lists of the same total, scale the knots by \(t\) and translate
to the reference point of that cluster. Put all slots in every
other cluster exactly at its reference point, using the chosen
allocation in each law. Both laws converge to \(\mu_0\).
Their difference is confined to that cluster, and transportation
has order \(t\); all univariate moment differences through any fixed
degree are \(O(t^{D_{\mu_0}})\), by binomial expansion at that
cluster center. This is sharp already on its line.

For comparison with the reference itself, inside a cluster its
negative contribution is one jump of mass \(-m_j\) at the center:
\(S\) is nonnegative before that center and nonpositive after it.
Thus the same local upper bound has exponent at least \(1/2\).
If \(r=k\) each cluster has precisely one slot of the matching
mass, and within each cluster the sign is one-sided, improving
the exponent to 1. The latter is sharp by moving one atom by
\(t\). If \(r<k\), some cluster in an allocation has at least
two slots. Group its slots into two masses \(a,b>0\) and shift
them to offsets \(bt,-at\) from the center. The first moment
change cancels, all higher changes are \(O(t^2)\) for any
fixed finite degree range, and the transport distance is
\(2ab t\). Hence \(1/2\) is sharp. The interior assumption ensures
these perturbations are permitted even in that fixed-reference case.

For dimension \(d\), use the rational directions
\(v_\ell=(1,\ell,\ldots,\ell^{d-1})\) for
\(1\le\ell\le1+(d-1)\binom{3k}{2}\).
For any collection of at most \(3k\) distinct points, there
is a \(v_\ell\) nonorthogonal to all pair differences: each
nonzero difference forbids at most \(d-1\) values. In fact one
can select a direction with
\[
 |v_\ell\cdot(x-y)|\ge c_{d,k}\|x-y\|_2
\]
for all pairs in the collection. Normalize the nonzero differences
to unit vectors; the maximum over the finite menu of the minimum
absolute scalar product is a strictly positive continuous function
on the compact product of those unit spheres. Pad with repeated
unit vectors for smaller nonempty collections, or handle a single
point directly. The uniform minimum therefore exists and is positive.

For global comparison choose the collection of both supports;
for local comparison include also the base support. A chosen
projection is injective on the collection and every projected
optimal transport plan lifts with cost at most \(c_{d,k}^{-1}\)
times its projected cost. All projected points are uniformly
bounded, and hence the one-dimensional bounds apply to the
global comparison. In the local case, first use the mass
discreteness argument in balls in \(\mathbb R^d\), then project:
the projected reference centers remain uniformly separated, and
the perturbations inside balls remain in intervals small enough
not to mix clusters. This is uniform over the finite menu. Their
signed CDF therefore satisfies the same local argument. Each
directional power moment is a bounded linear combination of
ordinary monomial moments of that degree, so both observation
types give the claimed upper bounds. Conversely all sharp
constructions can be done on a single line, or on a line through
the varied cluster in the local setting. Translation and the
multinomial formula preserve the first matching degrees on that
line; movements of order \(t\) have transport of order \(t\)
also in the full space. For the latter lower bound, take the scalar projection onto the
line of the varying sites. It preserves their order-\(t\) cost,
by (1) and cancellation of the unchanged part, and does not
increase full-space transport. This proves all stated exponents.

## 5. Computing the invariant and a genuine mass wall

For rational weights, \(s(U,V)\) can be computed by a finite
dynamic program. Keep the subsets of already used slots in
each roster and the last nonzero sign. Append one unused slot;
the new sum is known from the two subsets. If nonzero, add
one precisely when its sign is opposite to the previous
nonzero sign, and update; if zero, keep the previous sign.
This is a longest-path recurrence on an acyclic subset graph
with \(O(N 2^N)\) transitions (up to a constant number of signs),
where \(N=|U|+|V|\). If the number of distinct masses is fixed,
replace the subsets by used multiplicities of each mass on each
side, which is polynomial in the explicit roster size.
Rational sum comparisons have polynomial bit cost. The result
does not claim polynomial time at unbounded distinct mass count.

For equal masses and the same roster of \(k\) slots, the sign
changes have maximum \(k-1\): the walk of signed unit increments
must return to zero between successive sign runs and each
nonzero excursion takes at least two jumps. Use \(k\) alternating
two-jump excursions to attain the bound. For two copies of
the same *ordered* list, it is also \(k-1\), since if \(i,j\)
slots have been used the sign is that of \(i-j\). This recovers
the classical ordered injectivity threshold of Givental and
Kostov, including Kostov's closed chamber with coincident positions.
At the other extreme, if the smallest mass \(a_1\) is unique,
take one order \(a_1,\ldots,a_k\) and the other
\(a_2,\ldots,a_k,a_1\). Their positive prefix sums strictly
interleave: for \(1\le i<k\) the second prefix sum is the
first \((i+1)\)-prefix minus \(a_1\), strictly between the
first \(i\) and \((i+1)\) prefixes. Alternating signed jumps
therefore gives \(s(W,W)=2k-2\) and \(D(W)=2k-1\).

The maximum in the local formula genuinely uses two different allocations.
For masses \(W=(3,3,2,2,2)/12\) at a base with two sites of mass \(1/2\),
each site's slots are either the pair of threes or the triple of twos.
Self-comparisons of these lists have respectively one and two sign
changes. A cross comparison has three: \(+2,-3,+2,-3,+2\)
has four strictly alternating proper prefix sums and no greater
count is possible with five slots. Thus \(D_{\mu_0}=4\), whereas it
would be at most 3 if the near-base allocation were fixed.

The threshold can change without changing the number of slots
or the multiplicities of the distinct masses. For roster
\((a,a,b,b)\) normalized by \(2a+2b\), with \(b>a>0\), it is
7 when \(a<b<2a\) and 6 when \(b\ge2a\). For the former range,
the signed order
\(+a,-b,+a,-a,+b,-b,+b,-a\) has six strict flips.
In the latter range a fully alternating nonzero prefix sequence
must start, up to overall sign, with \(+a,-b\); any next strict
positive jump requires \(+b\), returning to prefix \(a\), where
the next strict negative jump must again be \(-b\). After both
\(b\)-pairs are used, the next negative jump \(-a\) can only
reach zero. Six flips are impossible, while
\(+a,-b,+b,-b,+b,-a,-a,+a\) realizes five after ignoring the zero.
The threshold depends on comparisons of subset masses, not
only on partition sizes or on generic atom-count bounds.
