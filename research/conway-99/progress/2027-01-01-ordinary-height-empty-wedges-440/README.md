# Ordinary transfers and empty-star wedges: 49 in the first entrance, 440 in the second

Zhang, Yongxian

Let N,T,F count actual unoriented genuine 018, 026 and Fano axes of a putative station-rank-38 SRG(99,14,1,2). Write p=binom(F,2) and let h count the Fano pairs at absolute product four. Across **all palettes**,

    2399T + 18600F + 30223N ≥ 1600825 + 292(p−h).

When N=0 the constant improves to **1614634**. Consequently

    T=0  ⇒  N≥49,       N=0  ⇒  T≥440,
    T+10N≥391,          T+11N≥422,       T+12N≥435.

These are necessary counts, not an exclusion of a whole entrance. The change is to count height-two incidence simultaneously at both ends of unused edges. Stations on no ordinary axis require separate treatment: they cannot send a transfer, and other stations must miss their remote labels.

## Local notation and inputs

Use the [ordinary square-star inequalities](../2027-01-01-ordinary-missing-labels-square-residues/) and their cited inputs. At each station x write m for its number of ordinary 016 axes, k for the number of incident edges used by these axes and j for the complete mate pairs among the k active tips. The 14 neighbors are the tips and induce seven mate edges. Write s for the number of distinct full labels, P for the number of pairs of ordinary occupants counted per square. An empty star has m=k=j=s=P=0. There are at least nine sites with m even, including all empty stars. The retained lower bound on the left hand side before the station calculation is

    1049215 + 900172 + 292·1386 + 292(p−h) + Σ C(x)/4,
    C(x) = 19012k + 292P − 13133m.

For nonempty stars keep 4≤k≤14 with m caps 1,0,3,6,8,11,15,19,23,23,23 respectively, max(0,k−7)≤j≤floor(k/2) and the [inactive-mate bound](../2027-01-01-ordinary-twelve-tips-inactive-mates/) m≤20 if k=12 and j=6. We use

    m ≤ s ≤ min{binom(k,2)−j−m, 84−2m−binom(14−k,2)+7−k+j},
    P ≥ max_{0≤i≤5} (5mi−binom(i+1,2)s),

and P≥125 also when (m,k)=(23,12). All costs increase in P, so the checker uses the smallest P allowed by these tests.

## Empty stars and wedges

Fix the actual number n of empty stars. At x let b be its number of empty neighbors, ε=1 if x itself is empty and 0 otherwise. Set r=14−k and d=r−b. All b edges are unused. There are n−b−ε empty stations remote from x. Each ordinary star has U=84−s−2m remote labels not covered by its positively oriented ordinary supports, so

    0≤b≤min(n−ε,r),      U≥n−b−ε.
    Σb = 14n,            Σ K = 2n(n−1),     K=b(b−1)+εb.

For the second sum, count ordered pairs of distinct empty stations by common neighbors. Each gives two unless adjacent, when it gives one; Σεb restores the missing units.

Define H=1 if k=12, j=5 and U=n−b, and 0 otherwise. The two unused tips of a station with H=1 are nonmates. Their remote label (their other common neighbor) cannot be occupied positively in any axis through this station, because every two same-shore sites of the ordinary core have at least one common neighbor in that core. Thus the label must be empty. At each of the two intermediate tips y the resulting length-two path joins an empty neighbor to a nonempty neighbor through two unused edges. There are b_y d_y such paths there; the path determines the charged station. Hence

    Σ J ≤ 0,     J=2H−bd.

This bound also holds if some intermediate tips are empty. No assumption of twelve active tips at the intermediate stations is made.

## Balancing the two ends of transfers

Apply the [ordinary height transport theorem](../2027-01-01-ordinary-height-flow/). Write O for the sum of outgoing transfers from a station and I for its incoming transfers, along unused edges only. Write z for its **actual** number of external height-two ordinary axes. We have

    ΣO=ΣI,       Σ(2z−m)=0,       z≤Z=floor((84−m−s)/2),
    O≥A=max(0,s+2m−binom(k,2)+j).

For a nonempty station, only the d nonempty unused tips can send anything to it. Among these d tips the number of mate pairs is at most w=min(7−k+j,floor(d/2)). For each pair of tips the number of shared sources is at most 12 for mates and g for nonmates, where g=4 always and g=3 if N=0 by the [opposite triple theorem](../2027-01-01-ordinary-opposite-triples-all-palettes/). Since each of the z axes meets at most four tips, and each contribution of t tips satisfies t≤1+binom(t,2),

    I≤min{4z,12d,z+V},      V=g(binom(d,2)−w)+12w.
    I−z≤M=min{3Z,9d,V}.

Indeed min(3z,12d−z)≤9d, with the two linear bounds meeting at z=3d.

What about transfers into empty stars? Write O₀ for the part of O going to empty neighbors. Each unused tip i can receive only labels formed with an active tip that is not its mate. Of the b empty tips at least max(0,b−2(7−k+j)) have an active mate. Thus

    O₀ ≤ min(O,L),     L=bk−max(0,b−2(7−k+j)).

At an empty station I≤4z, so I−z≤3I/4. Empty stations send nothing. Summing O−I+z−m/2, which totals zero, we may therefore debit at most 3O₀/4 at each nonempty sender to cover all empty receivers. The function t−3 min(t,L)/4 is increasing. It follows that

    Σ Q ≤ 0,
    Q = 4(A−M)−2m−3 min(A,L)    for m>0,    Q=0 for m=0.

No external axis is assigned to just one terminal: the identity uses actual incoming and outgoing incidences with all their multiplicities.

## Short integer certificate

For each n=0,…,5 the two tables in verify.py supply integers a,e,t,l,u, with a,e,t nonnegative. At each site take the price

    Y = 4000 C + a Q + 4(−e·[m even] + t J + l b + u K).

Minimize Y separately for ε=0 and ε=1 by the complete small ranges above; denote the minima by y₀,y₁. The unused y₁ at n=0 has coefficient zero. Then

    4000 Σ C ≥ (99−n)y₀+n y₁ +4(9e−14nl−2n(n−1)u).

For n≥6, each nonempty site has C+1752b≥−29239 by the same local enumeration with n=6. For b>6 take b=6 in that test: the missing-label condition is then just U≥0, and decreasing b only decreases this price. Therefore Σ C≥−29239(99−n)−1752·14n≥−2866395. The integer lower bounds from the two tables are

    n       0          1          2          3          4          5       ≥6
    g=4  −2974411   −3004026   −3013099   −3010682   −3008595   −2970608   −2866395
    g=3  −2879431   −2923204   −2944623   −2952159   −2957862   −2937912   −2866395

Substitution, rounding the lower bound up since the stock inequality has integer left hand side, proves the constants claimed above.

## Conversion to the two entrances

Retain the [twelve-contact bounds](../2027-01-01-fano-twelve-contact-threshold-381/) F≤45, 0≤h≤min(p,4F) and

    T ≥ max(0,2h,F(F−43)+4h,p−14F+h),
    18T ≥ 11F²−347F+30h.

Taking integer maxima with the new price gives 440 when N=0. For the three unconditional slopes use only g=4 and N=0,…,49; larger N suffice alone. If T=0 all distinct Fano pairs have absolute product two, by the same [026 bank and clique argument](../2026-12-31-fano-two-clique-cap-eight/); hence h=0 and F≤8. Substitution then gives N≥49.

Run `python3 -IB verify.py` with Python 3.10+ to check all local prices, the two tables and the final integer comparisons. No solver, input archive or floating-point judgment is required. The cited geometric and prior inventory inequalities are inputs.

