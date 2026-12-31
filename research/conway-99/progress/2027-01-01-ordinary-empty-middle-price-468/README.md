# A uniform ordinary-line price using the middle opposite an empty station

Zhang, Yongxian

Let N and T count genuine unoriented 018 and 026 axes in a putative station-rank-38 SRG(99,14,1,2), F the Fano count, p=binom(F,2), h the number of Fano pairs at absolute product four. We obtain

    2399T + 18600F + 30223N ≥ C₀ + 292(p−h),
    C₀ = 1653335 in general, or 1684949 if N=0.

In particular **T=0 implies N≥51** and **N=0 implies T≥468**. The new estimate does not split into cases by the number of empty vertices or require a classification of their induced graphs. Nor does it need a stronger bound on F than 45. It does not eliminate either entrance.

## Accounting for the two ends of an uncovered diagonal

Use the notation and geometric inputs of the [half-square price](../2027-01-01-ordinary-half-cancellation-446/). A station is empty when it belongs to no ordinary 016 line. At a nonempty station write m for the number of through lines, k for the number of active tips and j for the complete mate pairs among them. Let s count distinct full labels, z external height-two lines, and O,I outgoing and incoming transfers on unused edges. Write b for the number of empty neighbors, all inactive, and O₀ for the amount sent to these neighbors. We use

    U=84−s−2m,     B=binom(14−k,2)−(7−k+j),    R=U−B,
    A=s+2m−binom(k,2)+j.

Of the U missing remote labels, B correspond to nonmate pairs of inactive tips. Define π to count the single half-filled squares on which this station is the middle and its opposite station is empty. Each uses the unique private tip pair of a through line, so π≤m. The label opposite the middle is missing, since its vertex is empty. Its two tips are active, and the labels are distinct by uniqueness of the square on a given diagonal. Thus π≤R. Among the s+2m occupied labels at most binom(k,2)−j−π use two active tips. None uses two inactive tips, and each with just one inactive tip is counted in O by the [transfer bijection](../2027-01-01-ordinary-height-flow/). Thus

    O ≥ max(0,A+π),       O₀ ≤ min(O,bk).

At an empty station every incoming height-two line contributes four transfers, one from each of its four supported neighbors, since all incident edges are unused. Its two same-shore pairs give exactly two half-filled squares missing this station. They are single: another half would have to contain the empty vertex or violate same-shore uniqueness. Conversely every such half comes from one of these height-two lines. Its middle is nonempty. Therefore, writing + and 0 for nonempty and empty stations,

    Σ₊(O−O₀−I)=0,     Σ₊ O₀=4 Σ₀ z,     Σ₊ π=2 Σ₀ z,
    Σ₊(2z−m)=−2 Σ₀ z.

In particular for any prices a,c,β the sum over nonempty stations of

    a(O−O₀−I)+c O₀+β(2z−m)+(β−2c)π

is zero. This treats empty stations exactly, not merely as possible sinks.

## Local minimization

Let g=4 in general and g=3 when N=0. Put d=14−k−b, w=min(7−k+j,floor(d/2)), v=binom(d,2)−w. By [cancellation of double halves](../2027-01-01-ordinary-half-square-transfer/) and the transfer bounds,

    0≤2z≤U+m,
    I≤Iₘₐₓ=min(4z,dz,12d,z+gv+12w,2z+min(B,binom(d,2))),
    O≤L=min(m+R,Iₘₐₓ+m−2z+R,m+R−z+(g−1)v+12w).

For the last term, add O−I≤m−2z+R−R* to I≤z+(g−1)B′+12t+R*, where t≤w counts mate pairs among the d tips and B′=binom(d,2)−t. The R* terms cancel. Increasing t to w weakens this upper bound and the one with coefficient g; for the 2z term use R*≤min(B,binom(d,2)) instead.

Use the earlier integer price C=19012k+292P−13133m, where P counts pairs of ordinary occupants per square at this station. Retain all the local ranges of the half-square price; also 5≤s≤5m at a nonempty station since every through line has exactly five full labels. In particular the lower bound for P is the maximum of 5mi−binom(i+1,2)s for 0≤i≤5, also at least 125 at k=12,m=23. There are at least nine stations with even m, counting zero.

Add 100C−e[m even] to the zero-sum price above, using just −e at empty stations. Choose 0<c≤a, e≥0 and 2c≥a+β. To lower-bound this local value take I=Iₘₐₓ and O₀=min(O,bk). The remaining increasing cost of O has slopes c,a. Thus take O=max(0,A+π), retaining only L≥max(0,A) and 0≤π≤min(m,R,L−A). The objective is now nonincreasing in π since both slopes are at most 2c−β, so it suffices to take its largest allowed value. No assertion that these simultaneous choices are realizable is needed.

The integer verifier gives these minima y and the resulting lower bounds for ΣC:

    g      a       e       β       c        y        ΣC ≥
    4    93708   592127   26481   80000   −2885203   −2803059
    3    91655   591614   24941   78000   −2757423   −2676603

Indeed 100ΣC≥99y+9e. Substitute into the [previous inventory formula](../2027-01-01-ordinary-half-cancellation-446/): the left side of the claimed inequality is at least

    1049215 + 900172 + 292·1386 + 292(p−h) + ΣC/4.

Rounding up gives the stated constants.

## Marker bounds

For T=0, [the Fano clique bound](../2026-12-31-fano-two-clique-cap-eight/) gives F≤8 and h=0. The right side for 30223N is smallest at F=8 and equals 1512711, exceeding 50·30223. For general T, retain the F,h domain and the lower bounds from the [six-axis calculation](../2027-01-01-fano-six-eleven-447/), replacing only C₀. Minimizing over the integer domain gives 468 if N=0, and the respective lower bounds 375,415,447,456,457,458 for T+iN with i=9,…,14. It suffices to check 0≤N<60 because larger N suffice without T.

Run `python3 -IBu verify.py`. It checks all local integer comparisons, global prices and final marker bounds with the Python standard library alone.
