# Three and four native Hoffman cocliques bound the Fano family by eleven and nine

Zhang, Yongxian

At station rank 38, for every palette, the presence of at least three distinct original-native Hoffman cocliques forces **F≤11**, and at least four force **F≤9**. The conclusions are hereditary in the selected axes. These are upper bounds and not existence claims.

Select n Fano axes. On each physical site write k and w for its selected support and blind occupancies. Every native Hoffman 22-coclique avoids all the blind sets; two different native cocliques meet in 1 or 8 points. For the absolute-one, two and four contacts the two blind sets have intersection 3,2,5 respectively (all four contacts heavy). See the [native rules](../2026-12-31-rank38-native-fano-global-prices/), [blind-intersection table](../2026-12-31-fano-venn-cubic-native/) and [heavy contact theorem](../2026-12-31-fano-four-no-cheap-edge/). Writing b,h for the numbers of two- and four-contacts gives

    W=Σw=15n,    Σw²=15n+6 binom(n,2)−2b+4h.

The [maximum strong degree three](../2027-01-01-fano-strong-degree-three/) gives h≤floor(3n/2); [every twelve contain an absolute-two pair](../2027-01-01-fano-twelve-force-two/) gives b≥1 when n=12. Also Aw=3(n−k−w): each bright site sees three blind neighbours; blind and support sites see none.

Let U be the outside of the union of the chosen native sets (also used for its size). If t>0 sites are common to all, their neighbours all lie in U. With a denoting the number of neighbours in these t sites, their independence gives A₁=Σa=14t and A₂=Σa²=14t+2t(t−1). Moreover V=Σaw=3nt−3Σ_common k≤3nt. Whenever 3nt≤A₁W/U, orthogonal projection onto the constant and a gives

    Σw² ≥ (A₂W²−2A₁W·3nt+U(3nt)²)/(UA₂−A₁²).

Indeed as a function of V the numerator decreases up to A₁W/U. The denominators below are positive. We also use β(M,L), the minimum sum of squares for L integers of total M. Zeros can be appended if the available set has fewer than L sites.

**Three cocliques.** Select n=12. The upper bound is 646. With any singleton pair, inclusion–exclusion gives union size at least 66−(1+8+8)=49; the blind columns then have Σw²≥β(180,50)=660. If all pairs meet in eight, the [rank-free three-Hoffman theorem](../2026-12-21-three-Hoffman-triple-intersection/) gives triple intersection t=3 or 4. Here U=57−t; the projection gives at least 648 or 16416/23 respectively, again above 646.

**Four cocliques.** Select n=10; now the upper bound is 480. If at least two of the six pair intersections are singletons the union has size at least 88−(4·8+2)=54 (the triple-minus-fourfold correction is nonnegative). If exactly one is a singleton the first two inclusion–exclusion terms give 47, and there are two triples avoiding this single pair, each contributing at least three. The other two triples each contain the fourfold intersection, so the full union has size at least 53. Both cases have Σw²≥β(150,46)=498, a contradiction.

Thus all pairs meet in eight. Each of the four triple intersections must have size exactly three: size four is excluded already on its own triple by the projection with U=53 and n=10. Write q=0,1,2,3 for the fourfold intersection size. Inclusion–exclusion gives union 52−q and U=47+q. When q=0, β(150,47)=486>480. When q=1,2,3 the projection with t=q gives a strict contradiction in every case.

    python3 -IB verify.py

The checker verifies the numerical projection and all integer comparisons. For N=0 the [original native inventory](../2027-01-01-native-deficit-fano-25-21/) can use F=11,9 as the upper bounds at J=3,4 respectively, continuing the two-native bound; exact integer ceilings are printed.
