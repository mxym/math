# Fixed affine Gaussian guards without a rank-gap promise

For an explicitly given fixed-degree Boolean phase, there is
a deterministic \(2^{O(k^2)}\operatorname{poly}(L)\)-time
algorithm to decide whether at most \(k\) **fixed affine
readouts** make **all** fibres quadratic, and to find such
readouts if they exist. This does not need the
[separation promise of contraction-rank recovery](FactorExteriorGuardRecovery.md).
For a genuine signed circuit representation it yields exact
signed Gauss evaluation after the chart is found.
Separately, the minimum \(k\)'s for the two fixed physical
echo residual ANFs are exactly **21 and 27 even allowing
arbitrary affine readouts**. That lower certificate concerns
these two exact representations and uniform fixed guard
sets; it does not rule out adaptive guards, other Gaussian
gauges, or a general deterministic quantum simulation.

## 1. A necessary three-form in the current free coordinates

Let \(F\) have Boolean degree at most \(D\), a fixed constant,
and use its unique square-free ANF. At a search node the
coordinates are split into already fixed readouts \(a\)
and a free word \(x\in U\). We seek an additional direction
space \(W\subseteq U\) of codimension at most \(q\) such
that the entire final family of affine fibres is quadratic,
for every value of \(a\) and the new readouts.
Writing \(F(a,x)=\sum_I a^I P_I(x)\), this is equivalent to
each \(P_I\) having quadratic restrictions on every coset
of \(W\) in \(U\). Indeed after any coordinate change of
\(x\) alone, the \(a^I\)'s are distinct ANF basis terms.
A free monomial of degree above two cannot disappear
on *all* old guard values unless each coefficient
vanishes. If all written terms already have at most
two free factors, return the verified chart.

Otherwise choose one \(P_I\) of degree \(d\ge3\).
Its degree-\(d\) coefficients give an exterior
\(d\)-form \(\Omega\) on \(U\), as in the
[two-affine-guard proof](FactorAffineQuadraticGuards.md).
If \(W\) is feasible, in a basis adapted to \(W\)
every monomial of that top form uses at most two
covectors from the free coordinates. Consequently
\(\Omega(w_1,w_2,w_3,u_4,\ldots,u_d)=0\)
for every \(w_1,w_2,w_3\in W\), with the other
arguments arbitrary in \(U\). Contract \(d-3\)
coordinate directions from any one nonzero top
monomial. This gives a nonzero three-form \(\tau\)
on \(U\): the corresponding remaining triple has
coefficient one and could not come from a different
monomial with that same removed subset. Necessarily
\[
                              \tau|_{W^3}=0.                      \tag{1}
\]
One can choose whichever of the many such witnesses
gives the shortest complete branching list below.
It is not sufficient to test only the highest form
once, which is why the full ANF is kept after every
new guard.

The top-form degree criterion is standard; compare
[Lemma 2.8 of Parity Decision Trees of Depth \(O(4^d\log\|\widehat f\|_1)\)](https://arxiv.org/html/2611.03452v1)
and the affine degree-drop statements of
[Carlet–Feukoua–Sălăgean](https://doi.org/10.1007/s10623-025-01702-z).
For cubic phases,
[arXiv:2609.39918v1, Theorem 41](https://arxiv.org/html/2609.39918v1)
uses a **supplied** independent space for signed Gauss
branching, and its Algorithm 1 finds certain randomly
planted spaces by sampling a rank profile. The
search below is unconditional for the stated *small
codimension parameter*, not a new claim about
those prior criteria or about arbitrary codimension.

## 2. A bounded search restoring completeness

For an exterior form \(\xi\) on \(U\), let
\(S(\xi)\subseteq U^*\) be its minimal covector support.
The contraction matrix \(v\mapsto\iota_v\xi\)
gives it by row span, as in the
[previous support-rank lemma](FactorExteriorGuardRecovery.md).
If a nonzero form \(\xi\) restricts to zero on \(W\),
then \(A=W^\perp\) intersects \(S(\xi)\) nontrivially:
otherwise \(S(\xi)\to W^*\) by restriction would
be injective, so its exterior power would also
be injective, preserving the nonzero form.

At a nonterminal node use a nonzero \(\tau\) from (1).
If \(q=0\), the node is impossible. If
\(\dim S(\tau)\le q\), branch on every nonzero
covector in \(S(\tau)\) as a possible additional
guard. At least one lies in the unknown true
\(A\) for any feasible solution.

Otherwise choose \(q+1\) directions whose
contractions with \(\tau\) are independent,
and let \(D_0\) be their span. This is possible
since the contraction matrix has rank greater
than \(q\). For any feasible \(W\) of codimension
at most \(q\), \(D_0\cap W\) has a nonzero vector.
Enumerate all nonzero \(v\in D_0\); the alternating
two-form \(B_v=\iota_v\tau\) is never zero on
\(U\), by construction. For the particular
\(v\in W\), \(B_v|_{W^2}=0\), so its rank is at
most \(2q\): in a basis adapted to \(W\) the free
square block vanishes, and deleting the guard
rows and columns loses at most \(2q\) rank.
Ignore directions whose \(B_v\) rank is higher
than \(2q\). For every remaining direction
branch on all nonzero covectors of \(S(B_v)\).
On the correct branch \(A\) must hit this
support, by the same injective restriction
argument. The algorithm need not assume a
guessed \(v\) actually belongs to \(W\);
only the final checked chart is accepted.

Adding a tested covector restricts the new
free space to its kernel, reduces the budget
by one, and changes the coordinates by
ordinary affine algebra, retaining *both*
new guard fibres in the ANF. Continue
recursively. Complete branching is proved
by following any actual feasible \(W\):
at every nonterminal node some listed guard
lies in its annihilator inside the current
free space. Soundness holds because successful
leaves check all free degrees of the full
ANF. No guess is taken as a proof of a
degree drop.

The number of candidate guards at budget
\(q\) is at most \(2^{3q+1}\), from fewer than
\(2^{q+1}\) tested vectors and fewer than
\(2^{2q}\) support covectors per accepted
two-form; the small-support case has at most
\(2^q-1\). Thus the whole search takes
\(2^{O(k^2)}\operatorname{poly}(L)\) bit time,
where \(L\) is the explicit input size with
its variable count, at fixed \(D\).
Each bounded-degree substitution keeps the
written coefficient size polynomial. If a
known list of necessary nonzero three-forms
has independent direct-sum support spaces,
each demands one independent guard. The
checker uses that optional pruning; it is
not needed for the time bound or correctness.

A simpler special case finds a common
totally isotropic subspace of codimension
at most \(k\) for supplied alternating
two-forms. At a failed current space pick
a nonzero restricted two-form; its rank must
be at most \(2q\) and its support must be hit,
so branch only on its at most \(2^{2q}-1\)
nonzero support covectors. In particular
this can supply candidate data guards to
the [guarded transport construction](FactorSignedShearGuards.md)
when several polar differences need to vanish
on the retained directions.

Once a full physical phase has its accepted
chart, average all \(2^k\) guard responses
and compute signed quadratic Gauss sums,
including radical zeros, on their free
fibres. Use the actual multiplier
\(\Gamma'\) in \(\beta=\Gamma'\mathbb E(-1)^F\).
Thus any uniformly supplied bounded-degree
physical representation having \(k=O(\sqrt{\log L})\)
fixed Gaussian guards is deterministically
evaluable in polynomial time **without**
supplying the guards. An exponentially
large dyadic multiplier described by a
polynomial-size circuit does not change
the bit bound for the exact rational sums.
There is no proof that a general BQP
circuit admits such a representation.

## 3. A real decision-gap family missed by top separation

Use three independent parities \(A_0,A_1,A_2\)
on disjoint sets of flag bits, and independent
matching quadratics \(Q_1,Q_2\) each of rank
\(2p\), \(p\ge2\), on two disjoint data blocks.
Take \(F=A_0A_1Q_1+A_2Q_2\).
The quartic top form sees no direction from
the entire \(A_2,Q_2\) block. Any subspace
satisfying the strict exterior rank separation
would have to contain that entire contraction
radical, including the block; but that would
leave its nonzero cubic term on a free fibre.
So this example has **no** chart satisfying
the earlier strict separation assumption.
The new exhaustive search nevertheless
finds three guards. Two cannot suffice:
the top exterior wedge annihilator is
exactly \(\operatorname{span}(A_0,A_1)\)
by the [dense matching case](FactorAffineQuadraticGuards.md),
and that only two-space leaves the
lower cubic free.

This is a polynomial-size diagonal sign
circuit by reversible evaluation of its
parities and Boolean products and
uncomputation. Its one-bit interference
has exact physical bias
\((3+2^{-p})(1+2^{-p})/8>3/8\),
by independent signed Gauss averages.
A sign flip gives the opposite decision gap.
It does not use postselection. The recursive
chart keeps the full physical bias, including
the part the top indicator cannot see.

## 4. Exact minimum guard counts in the two physical fixed ANFs

Use the reduced 47- and 60-variable ANFs
from the [signed Gaussian census](FactorSignedGaussCensus.md),
in its written flag-then-data order, with
zero-based coordinate indices. The following
certificate does not depend on a long global
branching run. It uses exterior top forms,
an isolated cubic, and two concrete mixed
second differences.

### A divided exterior lower bound

For an even-degree exterior form \(\omega\),
its \(r\)th divided exterior coefficient
\(\gamma_r(\omega)\) is the sum of wedges
over unordered sets of \(r\) distinct
coordinate monomials, with their coefficients.
It is the basis-natural integral polynomial
\(\omega^{\wedge r}/r!\): the integral
polynomial identity is proved in characteristic
zero, where all permutations of the even
factors agree and repeats vanish, and then
specialized modulo two. Thus no division by
a vanishing factorial in \(\mathbb F_2\)
is performed. This is the usual
[hyperpfaffian coefficient construction](https://scholarsbank.uoregon.edu/server/api/core/bitstreams/673bdbcd-5946-47bb-a6ca-d57263881ee6/content).
If a four-form \(\omega\) has no monomial
with more than two free factors, each of
its monomials uses at least two guards.
A nonzero \(\gamma_r(\omega)\) then
requires at least \(2r\) guard covectors:
surviving wedges have pairwise disjoint
supports and hence consume that many
distinct guard covectors in any adapted
basis.

The quartic support hypergraph in each
written ANF has a disjoint component
decomposition. For a full chart with
guard space \(A=W^\perp\), let \(S_i\)
be the coordinate covector space of
one quartic component, and project
\(W\) to its argument coordinates.
This projection has guard
\(A\cap S_i\). The component's top
form must have at most two free factors
relative to this projected direction
space: its three projected free
arguments lift to \(W\), and the
fourth argument can be chosen entirely
inside this component. All other
component contributions then vanish.
Therefore any local top-only minimum
consumes that many guard dimensions
in \(A\cap S_i\); these intersections
sum directly.

| Echo | Quartic component sizes | Exact local top-only guard minima | Sum |
|---|---|---|---:|
| 9 | 4, 4, 4, 10, 12, 4, 4 | 2, 2, 2, 4, 6, 2, 2 | 20 |
| 12 | 4, 16, 4, 7, 10, 4, 4, 4 | 2, 8, 2, 3, 4, 2, 2, 2 | 25 |

For each listed even minimum \(2r\),
the checker exhibits nonzero
\(\gamma_r\) by a finite disjoint
support coefficient collection.
For the seven-coordinate component,
the common exterior wedge annihilator
has dimension one, excluding two
guards by the two-space top criterion.
The matching local upper bounds are
coordinate guards, explicitly tested
against every top monomial. The
10-coordinate component of the 12-wire
case uses local coordinates \(0,4,6,9\)
for its upper bound; the other blocks
use the originally written flags within
that block.

Let \(S\) be the direct sum of all
quartic component covector spaces
and \(L=S^\perp\) the remaining
coordinate direction space. On \(L\),
the only cubic monomial is the one
with indices \(18,45,46\) in the
9-wire chart, or \(0,29,31\) in the
12-wire chart. In either case the
restriction cannot be quadratic
without at least one guard on \(L\).
Since \(W\cap L\) is a quadratic
fibre space for the restricted
phase \(F|_L\), and the rank of the
restriction of \(A\) to \(L\) is
\(\dim A-\dim(A\cap S)\), this adds
one to the 20 and 25 lower bounds.
The 9-wire bound 21 is attained by
its original chart.

### Eliminate a 26-guard possibility in the 12-wire chart

If \(\dim A=26\), all the above lower
bounds are saturated. In particular
each local intersection \(A\cap S_i\)
has its listed minimum dimension,
and the restriction of \(A\) to
\(L\) is one-dimensional.
That one guard covector on \(L\)
must be in the span of covectors
with indices \(0,29,31\), because
it divides the exterior form
of the single cubic monomial on
\(L\). Thus directions
\(e_{36},e_{38},e_{39},e_{40}\)
are all in \(W\). Direct differences
of the full written ANF give
\[
    D_{e_{36}}D_{e_{38}}F=x_{11}+\text{constant},\qquad
    D_{e_{39}}D_{e_{40}}F=x_{10}+\text{constant}.
\]
The third difference with any
direction in \(W\) must vanish
for quadratic fibres. Hence the
two covectors \(x_{11},x_{10}\)
belong to \(A\). Both lie in the
10-coordinate component, as local
covectors \(e^1,e^0\), respectively.

That component must therefore have
a four-dimensional guard space
containing \(e^0,e^1\). In the
quotient by their span the remaining
quartic is
\[
             e^4\wedge e^9
                \wedge(e^2\wedge e^5+e^3\wedge e^8).
\]
Its wedge annihilator is exactly
\(\operatorname{span}(e^4,e^9)\):
the two-form in parentheses has
rank four on disjoint coordinates.
The only possibility for the other
two guards is that span modulo
\(e^0,e^1\). This fixes the entire
local guard span. But the original
local nonzero monomial
\(e^0\wedge e^2\wedge e^5\wedge e^6\)
then has only one guard factor,
a contradiction. Thus \(k\ge27\).
The original chart is an upper
witness with 27 guards, proving
equality for this representation.

These are exact barriers to
replacing the selected residual
with a *single global choice* of
a smaller affine predicate set
whose every fibre is already
quadratic. They are not bounds
on an adaptive signed splitting
tree, nor on the zero-support
and sign-orbit reductions already
played in other representations.

## Verification

Run `python3 verify_factor_fixed_affine_guard_search.py`
from the full research directory in normal Python mode.
It compares the unconditional branching algorithm
to exhaustive truth-table tests over all candidate
guard subspaces on 62 small exact phases; checks five
physical mixed-degree examples outside top separation;
verifies divided-power transport under 36 changes
of coordinates; then replays the short component,
difference, and exact upper certificates for both
real guard minima. No floating-point optimization
or long search budget enters the latter certificates.
