# Joint pricing of the two directions of an unused edge

Zhang, Yongxian

For station rank 38 in a hypothetical Conway graph, let N and T be the numbers of genuine unoriented 018 and 026 axes. We prove

    T=0  implies  N≥54,
    N=0  implies  T≥546,
    T+13N≥538  always.

In particular this excludes **N=53 without 026**, in addition to the [previous exclusions](../2027-01-01-ordinary-nonlinear-transfer-539/). It does not exclude any entire entrance. The method keeps the two opposing transfers on *the same physical edge* instead of pricing each directed load separately.

## The inequality being improved

Use the definitions, geometry and integer local bounds of the [one-direction tariff](../2027-01-01-ordinary-nonlinear-transfer-539/). Let F count genuine Fano axes, h their number of absolute-four pairs, p=binom(F,2). Let M₃ be the number of Fano/ordinary 016 pairs at absolute product three. We may retain M₃ in the inventory:

    2399T + 18600F + 30223N ≥ 2354099 + 292(p−h+M₃) + Σ C / 4.

Indeed [the ordinary square identity](../2026-12-31-rank38-ordinary-square-stars-313/) has coefficient 292 on L24−b4; the [double-edge separation](../2026-12-31-double-121-hoffman-separation-346/) uses L24−b4≥M₃+p−h+2H and absorbs 2H into the local estimate. The M₃ term was previously dropped. We do not add a further 024 source that might overlap the double-edge companions.

At each vertex m counts ordinary axes through it, k counts active tips, j the active mate pairs, s the different full labels and P the number of pairs of ordinary occupants counted per full square. Then C=19012k+292P−13133m. Keep the full-neighbor test, the capacity domain, the ordinary transfer bounds and empty-middle identities unchanged; `tip.cpp` is included to reproduce the same 2,523-row table without a network dependency.

## Pricing a pair of loads

The 14 tips are the seven matched pairs in the neighborhood. An edge xy is unused if no ordinary axis contains both endpoints. For such an edge, a(x,y) counts lines through x with external height two at y. At x the outgoing and incoming totals on unused edges are O and I. Let O₀ be the part sent to empty vertices, b the number of empty neighbors of a nonempty x, d=14−k−b, z the number of external height-two ordinary lines at x, and π the number of single half-filled squares with middle x and empty opposite corner.

The individual load caps at x are

    U=min(m,12,k−[k−j=7]) outgoing,     V=min(z,12) incoming.

The only extra observation over the earlier domain is that k−j=7 means every mate pair has an active tip. In this case every inactive tip has an active mate, which cannot be the other tip of one of the transferred nonmate labels. Thus at most k−1 labels can be sent to it.

Choose a 13-by-13 integer matrix W, antisymmetric and nondecreasing in its first argument. It is therefore nonincreasing in its second. For each nonempty x charge

    10000 C + Σ_y W[a(x,y),a(y,x)] + γ(O₀−2π) + β(2z−m+π),

where y ranges over the d nonempty neighbors on unused edges. Charge zero to empty vertices. The W terms cancel in pairs, without requiring W[u,v] to have the special form f(u)−f(v). The last two terms sum to zero by the [empty-middle counts](../2027-01-01-ordinary-empty-middle-price-468/): over nonempty vertices Σ O₀=2Σπ and Σ(2z−m)=−Σπ. Thus the charges sum to 10000 Σ C. A matrix, γ and β are fixed globally once the case is chosen.

For clarity, the local ranges used after fixing m,k,j,s are as follows. Write g=4 generally, g=3 when N=0, v₀=7−k+j, B=binom(14−k,2)−v₀, R=84−2m−s−B, w=min(v₀,floor(d/2)), v=binom(d,2)−w. At a nonempty vertex use

    0≤b≤14−k,    0≤2z≤84−m−s,    0≤π≤min(m,R),
    O* = max(2[m=1],s+2m−binom(k,2)+j+π),
    I* = min(dV,4z,z+gv+12w,2z+min(B,binom(d,2))).

Set b=π=0 if there are no empty vertices. The earlier bounds give I≤I* and

    O* ≤ O ≤ min((14−k)U,2m,m+R,I+m−2z+R,m+R−z+(g−1)v+12w).

Reject if this interval is empty even at I=I*. When minimizing the charge we can reduce the outgoing loads to total O* and increase the incoming loads to total I* within their individual caps. This cannot increase the charge, by monotonicity and γ≥0. This is a relaxation: changed edge loads need not come from actual axes.

For these fixed caps define D(0,0,0)=0. For feasible sums, compute

    D(i,r,s) = min { W[x,y]+D(i−1,r−x,s−y) :
                       0≤x≤U, 0≤y≤V, remainders feasible }.

Here r,s denote load sums, not the earlier label count. The minimum for the edges including the payment to empty neighbors is the minimum of

    D(d,r,I*) + γ(O*−r)

over 0≤r≤dU with 0≤O*−r≤bU. This recurrence accounts for all possibilities for assigning incoming loads to the same edges as the outgoing ones. The 78 entries in each call to check in `tariff.cpp` are the lower triangle W[1,0], W[2,0], W[2,1], …, W[12,11], followed by the two separate coefficients γ and β. The diagonal is zero. The checker verifies monotonicity. The rates were found by optimization; their construction, precision and optimality are irrelevant to verification.

## Integer verification and consequences

Minimize the local charge at each m, then combine the 99 minima by the same residue recurrence as in the previous proof. The number of even m's is at least nine, and Σm is zero modulo 16. If an empty vertex is present preassign one zero; otherwise disallow zeros. The resulting lower bounds on 10000 Σ C are

    g      no empty          with an empty
    4     −24191128232        −24122979536
    3     −23136989220        −23444088845

Dividing the lesser entry of each row by 40000, rounding up and adding 2354099 gives the constants 1749321 in general and 1767997 without 018. The latter improves to 1775675 when no vertex is empty.

If T=0, then F≤8 and h=0 by the [all-blue bound](../2026-12-31-fano-two-clique-cap-eight/). Thus

    30223N ≥ 1749321−140624 = 1608697 > 53·30223.

At N=54 this also requires F=7 or 8, with M₃≤23 or M₃≤79 respectively.

Use [the 31- and 32-axis bounds](../2027-01-01-fano-31-and-026-price-517/): 292(p−h)−18600F≥−459712, improving to −454252 if F≤31. Hence

    N=0: 2399T ≥ 1308285 > 545·2399,
    N≥1: 2399(T+13N) ≥ 1290573 > 537·2399.

At the endpoint T+13N=538 we must have N=1, F=32, h=32 and M₃=0. Indeed a second 018 costs a further 964 and lowering h by one or raising M₃ by one costs 292; the slack is only 89. With N=0, T=546 requires F=32 and h≥27; T≤548 requires an empty vertex. These endpoint conditions are necessary only.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. The proof uses only integer arithmetic, no solver, external table or stored search. A cross-check with reversed edge-sum enumeration and the full total Σm in place of its residue gave the same four minima.

