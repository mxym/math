# Eleven two-contacts among six Fano axes through a station

Zhang, Yongxian

In a putative rank-38 SRG(99,14,1,2), among any six distinct Fano axes through a vertex, at most **eleven** of their fifteen unordered pairs have absolute product two. No palette restriction is needed. On any selected family of F Fano axes in the graph, the number b of two-contact pairs satisfies 6b≤77F. In the whole graph let N and T count the genuine unoriented 018 and 026 axes. We obtain

    T+9N ≥ 365,    T+10N ≥ 403,    T+11N ≥ 433,
    T+12N ≥ 442,   T+13N ≥ 443,    and   T≥447 when N=0.

These are necessary conditions only.

## Local replay

By the [previous six-axis theorem](../2026-12-31-fano-six-twelve-contacts/) we need only disprove equality at twelve. The [twelve-contact proof](../2027-01-01-fano-twelve-contact-threshold-381/) already gives at least two four-contacts then. For a standalone check of this new step we also regenerate those two smaller domains. Follow the same six-field specialization of the [signed terminal checker](../2026-12-31-fano-seven-light-sixteen/): use all six-label non-two graphs with exactly three edges, colored one or four, and apply the mod-seven rank and discriminant restriction. Choose every permissible multiset of fourteen terminal columns, then each pairing into disjoint mate pairs subject to the one-overlap crossing test. Canonical keys use one additional empty field only for renaming; its bit is deleted before generating the private negative matchings. Each real field has exactly four tips while the additional one has none. The seven physical mate pairs and 84 remote sites are kept. The no-cheap rule, blind lists and template filters are identical to the prior six-axis proof.

The columns are the local four-contact count, the Gram inputs, tip multisets, mate lists, keys, signed diagrams, and survivors after template, blind-set and joint propagation.

    h   Gram   tips    mates   keys    signed     templates    blind    joint
    0     4       0        0      0         0           0         0        0
    1    11      10     3208    706      5536        4124      1546        0
    2    12     122    25574   2292    105464       86675     26883        0
    3     3      96     7581   1122     50277       34565     15186        0

No timeout proves an exclusion. Incomplete individual blind domains are ignored as a whole; an unfinished joint search keeps the diagram. There are no joint-limit exits. For h=1,2,3 the numbers of incomplete individual lists were 1,175, 4,066 and 1,585, respectively. The checker asserts that every output list is empty.

## Station weights

At a site with k selected Fano axes let b_x be its two-contact pairs. By the station cap, the [five-axis obstruction](../2027-01-01-fano-five-at-one-no-ten/), this six-axis bound and the [seven-axis bound](../2027-01-01-fano-twelve-contact-threshold-381/), the respective upper bounds B(k) for k=0,…,7 are

    0, 0, 1, 3, 6, 9, 11, 12.

Hence 6B(k)≤11k and 42B(k)≤72k+5k(7−k). Let p=binom(F,2)=a+b+h where a and h are counts at absolute products one and four. As in the seven-axis proof,

    Σ k=14F,     Σ b_x=2b,    Σ k(7−k)=2(a−F(F−43)−2h).

Summing the two pointwise bounds yields

    6b ≤ 77F,        47a+32h ≥ 26F²−740F.

Now take the entire family. The existing T≥a+2h gives the two lower bounds T≥p+h−floor(77F/6) and 47T≥26F²−740F+62h. Also use T≥2h, T≥F(F−43)+4h, F≤45 and 0≤h≤min(p,4F), with [4h²≤F²(F−1)](../2026-12-31-fano-no-four-cycle/). The [half-square transfer inequalities](../2027-01-01-ordinary-half-cancellation-446/) add

    2399T ≥ C+292(p−h)−18600F−30223N,

where C=1629492 if N=0 and C=1614733 otherwise. For each N=0,…,54 and each allowed F,h take the maximum of the integer lower bounds. Larger N suffice alone for all the stated slopes.

Run `python3 -IBu verify.py` with the seven-light-sixteen sibling directory in place or supply its path as the first argument. The verifier checks the eight upstream input hashes and rebuilds all cases. Python 3.10+ and GNU C++17 with unsigned 128-bit integers suffice. Run `python3 -IB frontier.py` separately for the final integer comparisons.

