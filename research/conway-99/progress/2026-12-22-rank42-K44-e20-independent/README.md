# Twenty grid edges are impossible in the positive-independent pure K4,4 layout

Zhang, Yongxian

Assume an actual K4,4 eight-label Hoffman binary relation in one
maximal extension with no eligible Fano line. Use its remaining
pure three-plus-three layout, with the associated genuine 123
field having independent positive shore. Then the sixteen-site
cross two-label grid W cannot have exactly twenty edges.

This is only the independent-positive branch and only this
single edge count. It does not exclude the remaining grid
counts, the whole pure layout, the K4,4 orbit, or M52.

The [grid and pure-core checkpoint](../2026-12-22-rank42-K44-pure-constraints.md) fixes the exact positive,
negative, VA, VB and W populations. The four A-labels and four
B-labels here are just physical membership labels. The 28 exterior
station labels are the six within-A pairs (five stations each),
the six within-B pairs (five each), and the sixteen cross pairs
(one each). Each VA or VB station has at most two opposite
positive neighbors. Their p=0,1,2 counts are respectively
(10,16,4) and (11,14,5). The negative core has fourteen ordinary
sites with one positive neighbor in each part, a single ordinary
site n with two A positives, and the two negative-edge endpoints
x,z with one A and two B positive neighbors each. The negative
edge cap is the shared B-positive. No other positive or negative
profiles are assumed merely by analogy.

## Additional individual W-neighbor caps

Every station has an even number of W neighbors, because W is
the common binary sum of the four A and four B indicators.
At n, none of the three B positives are adjacent. Their
two common neighbors with n must be VA stations (compute on
the fixed signed core: n has no negative neighbor and no
positive is adjacent to another). Thus n needs six B-positive
contacts among its VA neighbors, and has at least three such
neighbors because each VA can see at most two positives.
The four A-label neighbor quotas total eight after its two
pure positives are removed, so 2d_VA+d_W=8 and d_W≤2.

At x or z, the three A positives require 1+2+2=5
common-neighbor incidences (one positive neighbor and two
positive nonneighbors). The negative mate contributes exactly
one and there are no P–P common neighbors, so at least four
incidences come from VB sites, each with at most two such
contacts. Hence d_VB≥2. Its two B-positive neighbors leave
two of the four quotas at each B-label, giving 2d_VB+d_W=8.
It follows that d_W≤4; only the weaker bound six is used by
the checker.

## The finite profile chart

At each site list the numbers d_j of external neighbors
of every individual two-label class j. Edges cannot share an
old label. For each permitted old label the required neighbor
quota is four minus the fixed positive neighbors already
containing that label; occupants of the given old label
have quota zero. For an exterior VA or VB site, its p
positive neighbors all come from the other pure shore and
its negative-neighbor count is p+2; W sites have p=0.
For a positive or negative core site the original old
label degrees are as stated above.

Every cross two-label class contains one site, so its d_j
is 0 or 1. Enumerate the cross-label incidence mask modulo
permutations of the available A labels and separately the
available B labels. For a fixed mask, the remaining two
small ordinary multigraph degree completions inside the
two parts are exhaustively listed. This quotient acts only
on labels and preserves the row features; it assumes no
physical symmetry. The parity on d_W and the caps just
proved are imposed.

For every two-two four-label choice S its balanced half
difference is an actual signed-unit neutral028 with positive
shore made of the exterior labels contained in S. Therefore
at every zero station for this field, the number of such
neighbors is at most five by the [proved exterior-height
bound](../2026-12-22-rank-free-neutral-028-height.md). At a support
station x the same-sign degree is at most two: if x had three
same-sign neighbors y, each y would have at least five opposite-sign
neighbors, at most one also adjacent to x. The three resulting sets
of at least four opposite neighbors missing x meet pairwise in at most
one because the three y already share x. Their union has at least
nine vertices, but x has at least seven neighbors on the opposite
shore of size fourteen. This is impossible. The
checker imposes the former in all local profiles and the
latter on VA–VB neighbors. The profile coefficients are
integer-valued and no feasibility of a candidate profile
is assumed.

## Moment equations and exact contradiction

Pair rows are aggregated by the two exterior types and the
two same-part intersection sizes of their two-label names.
For distinct exterior label classes j,k of sizes n_j,n_k,
the individual row before aggregation is
    2 sum_x d_j(x)d_k(x) + 2 E(j,k) = 4 n_j n_k.
The directed endpoint incidence gives the 2 E correction.
For a repeated label, use sum_x d_j(x)(d_j(x)−1) with
right-hand side 4 binom(n_j,2); edges inside the label
cannot occur. These are exactly the strongly regular
common-neighbor equations. All other employed rows are
station class sizes, edge balance, the positive-neighbor
histograms, and total W degree 40. The unused forest and
edge-cap rows can remain in the basis with multipliers
zero.

The supplied twenty rational row multipliers give a
nonnegative value on every one of the 289 necessary
profile columns and give right-hand side −1. Thus the
actual station population cannot exist. The certificate
is checked with exact fractions using the standard library:
    python verify.py
No optimizer is required for regeneration or checking.
