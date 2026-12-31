# Missing tip pairs and two square congruences at all 99 ordinary stars

Zhang, Yongxian

Assume station rank 38 in a putative SRG(99,14,1,2), with no palette restriction. Let T,N,F count genuine unoriented 026, 018 and Fano axes, respectively. Put p=binom(F,2) and let h count the Fano pairs of absolute product four. Then

    2399T + 18600F + 30223N ≥ 1462773 + 292(p−h).

The constant increases by 1,860 from the [full-label bound](../2026-12-31-rank38-ordinary-full-graph-364/). Two distinct improvements are needed: the unique empty star cannot absorb arbitrarily many missing labels, and in the absence of empty stars two different square counts are both multiples of four. This is a population inequality, not a branch exclusion.

## Inputs and local arithmetic

Use the notation and the retained inequality in the [station saturation argument](../2026-12-31-rank38-station-saturation-360/). At a vertex x let m be its number of ordinary 016 axes, k the number of incident edges used by those axes, and j the number of complete mate pairs among the k active tips. Use s for the number of different full labels, i.e. distinct occupied alternating squares through x, and P for the number of unordered pairs of occupants counted per square. Both counts concern ordinary axes only. With

    C(x)=19012k+292P−13133m,

the right hand side before taking local minima is

    1049215 + 900172 + 292·1386 + 292(p−h) + (Σ C(x))/4.

An empty star (m=0) has k=s=P=0. For positive stars we retain the [active-tip caps](../2026-12-31-second-active-star-tariff/): for k=4,…,14 the respective upper bounds on m are 1,0,3,6,8,11,15,19,23,23,23; max(0,k−7)≤j≤floor(k/2). By the [inactive-mate theorem](../2027-01-01-ordinary-twelve-tips-inactive-mates/), k=12 and m≥21 force j=5.

The [square count](../2026-12-31-rank38-ordinary-square-stars-313/) gives the following inequalities. There are 5m full uses and each square has [at most five occupants](../2026-12-31-ordinary-square-palette/). Thus

    m ≤ s ≤ min{binom(k,2)−j−m, 84−2m−binom(14−k,2)+(7−k+j)},
    P ≥ max_{0≤i≤5} (5mi−binom(i+1,2)s).

At (m,k)=(23,12) additionally P≥125 by the full-label bound. The minimum C is −37415, or −30706 if m is even. If s+2m≤82 is required only when k=12 and m≥21, the respective minima are −36247 and −29830. All four statements follow by integer enumeration in verify.py. At least nine of the 99 values of m are even, by the binary support argument in station saturation.

## Charging one empty star

An empty star z cannot carry a positive label for another station. Fix x not adjacent to z and different from z. The m axes oriented positively at x cover exactly s+2m of the 84 remote labels by their positive sites: s full labels and two private extra sites per axis. The label z is missing. Suppose k=12, m≥21 and s+2m=83. The two inactive tips at x are nonmates, so they form a remote label. It cannot be full or extra: each positive site of the ordinary core different from x has at least one common neighbor with x in that core. This label must therefore be z itself.

Consequently *both* common neighbors of x,z are joined to x by unused edges. They are neighbors of z. This uses two distinct unused edges from the 14 neighbors of z into its 84 nonneighbors. The number of such edges is NOT a priori 14, since a neighbor of z could have k<12. We charge this possibility explicitly below.

Suppose z is the only empty star. Each neighbor y of z already spends one of its 14−k_y unused edges on z. If r remote stations are as in the preceding paragraph then

    2r ≤ Σ_{y∼z} (13−k_y) = 14 + Σ_{y∼z} (12−k_y).

Each exceptional remote station can save at most 1168=37415−36247 compared with the restricted minimum; indeed with e_x indicating even m the lower bound there is −37415+6417e_x, versus −36247+6417e_x elsewhere among the 84. The same local enumeration gives at each neighbor

    C(y) ≥ −37415 + 584(12−k_y) + 6417e_y.

The terms in (12−k_y) now cancel since 1168/2=584. At least eight even m occur outside z. Thus

    Σ C(x) ≥ −21·37415 − 77·36247 + 8·6417 = −3525398.

For at least two empty stars we keep the previous −3548663: two stars cost zero, at least 69 more have two missing remote labels and thus cost at least −36247, and the other 28 cost at least −37415.

## No empty stars

Every actual occupied square contributes to s at exactly four corners. Likewise every pair counted on that square contributes to P at all four. Thus **both Σs and ΣP are divisible by four**. This holds even when a corner is on many other squares. We also have Σm divisible by 16 and Σk even by summing over supports and active edges.

For transparency, here is the finite recurrence. A reference row is (m,k,j,s,P)=(23,12,5,37,125). For each row put a=23−m and e=1 if m is even, 0 otherwise. Enumerate the above m,k,j,s and the first four integers at or above the lower bound for P; larger P repeat those residues at higher cost. For given m, parity of k, and residues of s,P modulo four retain just the least cost. Every row satisfies C+37415≥4500a. The total deficit is 5 modulo 16, and at least nine since e≤a. At deficit 37 or more the bound already exceeds −3560000. Only deficit 21 remains.

For this deficit a+9−e≤21 in each row, since the other rows must supply at least 9−e even counts. Charge 6117a+592e against C+37415. The remainders c are nonnegative on this reduced list, as checked by the program. Starting from 99 reference rows, accumulate arbitrary replacements with state

    (Σa, Σe, Σk mod 2, Σ(s−37) mod 4, Σ(P−125) mod 4),

retaining the least sum of c. For a>0 at most floor(21/a) copies need be tried. For a=0 only residues can change, so four copies can be deleted without increasing cost. Not enforcing the 99-row limit on replacements is a relaxation. At even population E≥9 the price is −3570300+592(E−9)+Σc. A partial sum of c above 10300 cannot improve −3560000. The terminal state must have first component 21 and last three components 0,1,1. The best relaxed value is −3565304, at E=13. This is the smallest of the three bounds. Substitution gives the asserted constant.

Run `python3 -IB verify.py` with Python 3.10+; no additional data are needed. The local inputs and prior retained inequality are the cited theorems. No equality case is asserted to be realizable.

