# Per-vertex 016 census and a pure-red overlap price

Zhang, Yongxian

In the rank-38 fourth entry with genuine 125 and 230, on **both** surviving supports, each vertex belongs to at most **36** ordinary 016 axes and D≤222. If Q0 is absent the maxima improve to **24** at each vertex and **148** for D. Q0 is the actual number of unordered pure-red same-shore, zero-opposition, angle-two ordinary pairs, not the number of 228s or of arbitrary red pairs. Even with Q0 present the following simultaneous restrictions hold, where h_fg counts all physical stations common to two distinct **unoriented** ordinary axes:

    Σ_{f<g} h_fg ≤ 184D+25Q0/2,     Σ_{f<g} h_fg ≤ 280D,
    16D ≤ 2376+Q0,              48D ≤ 7227+2Q0.

These conditions do not exclude the whole entry.

## Singles are local to the same physical vertex

Fix a vertex x. Let m count its supporting axes, each oriented positive at x. In the eight positive sites of the ordinary nucleus, the other seven are nonneighbors of x. Five pairs rooted at x contain both common neighbors in the negative shore; two contain exactly one. This is the actual [016 nuisance-free nucleus data](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701), and also yields the usual forty full diagonal incidences and sixteen single incidences per **unoriented** axis globally.

For each of the 84 nonneighbors y of x, let s count full sources and a,b count the two possible singleton-cap types. Each a,b is zero or one, and s>0 excludes either single by the [clean three-agreement hinge theorem](https://github.com/mxym/math/commit/70d7c1d8b2c287657b1810cac909173b4fc5b2ea). Write q_x for the number of y with ab=1. By the [pure-red interpolation](https://github.com/mxym/math/commit/ebfacdfac5911e5e084edb7114b1fe2e74b87223), these are exact Q0 endpoints: Σ_x q_x=2Q0. There are exactly 2m-q_x nonedge slots used by singles, with q_x≤m. The 5m full uses, at most five at a slot, need at least m other slots. Hence m≤42 always, and m≤28 if q_x=0.

At each incident edge e=xy put d_e=12−n0, the number of occupied square labels at that edge, and use the published r_e (through axes), u_e (through axes using two squares). Every occupied square through x is incident with two of its edges, and corresponds to one full nonedge slot. The exact disjoint-slot inequality is therefore

    Σ_{e at x} d_e + 4m − 2q_x ≤ 168.

Let k count nonempty incident edges. If m>0 then k≥4. By the clean hinge theorem, at x an active e uses d_e+u_e distinct other incident edges; all are active, hence d_e+u_e≤k−1. We also have Σ r_e=4m, Σ u_e=2m from the ordinary core. The [physical two-wing degree table](https://github.com/mxym/math/commit/66699a58e4fd74cc7f86ba114d221430bdeb2b65) and [clean integer edge-price proof](https://github.com/mxym/math/commit/2c9b0e0aea743895bddd7fe540011d4051932112) supply the necessary (r,u,d) profiles, including r≤17, u≤12−d and the impossible u=12−d=1. We also use the verified [thirteen-source column exclusion](https://github.com/mxym/math/commit/f1d4fd142e7294ca152f80613bf9e1156b5018d7). Empty edges have r=u=d=0.

## Finite integer price

For each 4≤k≤14, use exactly k nonempty edge profiles independently (a relaxation). At r-sum 4m and u-sum 2m minimize their summed d subject to d+u<k on every profile. For a fixed (r,u), retaining the minimum d does not exclude any graph, since that profile only weakens both d inequalities. The seven matched neighbor pairs at x sharpen the domain. If j of them have both neighbors active, then k−2j are mixed and 7−k+j are entirely inactive. At most k−2j of the active slots can have d+u=k−1 (such a slot cannot be matched to another active neighbor). Of the 84 unmatched neighbor pairs, at least binom(14−k,2)−(7−k+j) have both ends inactive; their fourth-point full/single slots cannot be used by any axis through x. In the preceding 168 bound subtract twice that count. Repeated k-fold addition tracks the number of saturated ports as well as the r,u sums. Take the least integer q_x permitted, minimized over j, with floor zero. An empty state cannot describe a vertex. The largest m per k is respectively

    k       4  5  6  7  8  9  10 11 12 13 14
    q_x=0   1  0  3  6  8 11  14 19 24 24 24
    any     1  0  3  6  8 11  14 19 25 29 36.

For m=25,…,36 at least 2,5,8,11,14,17,20,23,26,29,32,35 distinct Q0 endpoints at that vertex are forced. In particular 2(m−24)≤q_x and 2m(m−24)≤25q_x, and 3m≤73+q_x everywhere (trivial for m≤24). Finally Σm=16D and Σ binom(m,2)=Σ_{f<g} h_fg. Summing the two local inequalities and using m≤36 gives exactly the assertions. Do not multiply a pair-station overlap by another orientation factor.

Run `python -IB verify.py`. This self-contained standard-library verifier regenerates the prior edge domain, tests candidate minima against the exact three-graph degree conditions, runs the integer convolutions for every k, and verifies all stated implications.

