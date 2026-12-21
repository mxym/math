# Rank 38 without actual 018 and 026: 109 of 120 exactly-seven supports excluded

Zhang, Yongxian

The designated selected family universe is 016,018,020,024,026,121,125,127,226,228,230,337. At rank38 with no unit018 and no unit026, there are 120 formal exactly-seven supports among the other ten. By the unrestricted force proofs for [016](../2026-12-21-rank38-force016/README.md), [127](../2026-12-21-rank38-force127-and-six-supports/README.md) and [337](../2026-12-21-rank38-337-collision9/README.md), there must be a genuine 016,127 and337 (irrespective of support size). This removes 85 supports directly; the remaining 35 choose four of {020,024,121,125,226,228,230}. An exact chart rules out a further 24. These sets are disjoint. Consequently at most eleven of the original 120 remain. They are not asserted to be feasible. This is not a graph or whole-rank exclusion.

The eleven remaining seven-supports are uniquely specified by the following triples **absent from the seven auxiliary families**, with 016,127,337 present throughout:

    020,024,228     020,125,228     024,121,228     024,121,230
    024,228,230     121,125,228     121,228,230     125,226,228
    125,226,230     125,228,230     226,228,230

In particular 228 and 230 cannot both occur at exactly seven on this branch. In each listed survivor any product-four Fano pair is excluded: absence of 230 suffices directly; if 228 is absent, absence of 026 also eliminates its other wing pattern. Thus all surviving seven-supports have at most sixteen Fano lines by the zero-or-two-angle theorem. This final deduction is not used in the enumeration.

The verifier uses the same 138-coordinate public station atlas plus the six nonnegative counts of ordered Fano pair types in the companion Fano transfer package. All 24 certificates test physical **unit** populations 344U, and each uses the sum of the three omitted masses as the objective. Some also use necessary conditional rows valid when those three types are absent: in particular [N016≤1594 if 020 is absent](../2026-12-21-no020-norm16-cap1594.md), and N121≤1386 if 024 is absent. For the latter, [two coedge lines supply an independent 024](../2026-12-21-orth121-independent024-price-one/README.md) after the [all-angle-two exclusions](../2026-12-21-all-rank-two-direction-cap/README.md), leaving at most one line on each 693 edges and two fields per line. A positive bound obtained with an absence-specific row is only a contradiction under that stated absence, not an unconditional lower bound on a sum across other faces.

Remaining nonstandard rows: the published no018 collision incidence 52N016+84N014≤83160+9N020; the new separate 026 and 228 inventories; z40≤G444; 2m0≤(G123−99−7G014)/2; the [Fano endpoint matching](../../marked-coset-shells/README.md); and z0+z1+z4−N014+16≥0 because removing one endpoint from each non-2 edge leaves only pairwise ±2 directions, at most eight at rank38. The final expression uses ordered pair counts and physical oriented N014, not numbers per marked extension. The single n=1 counting tangent is (n−1)(n−2)≥0. Each of the 24 witness files is separate, and the checker recomputes the twelve-label set difference, not an accumulation of prior release tallies.

Run python verify.py reduced-public-rank38-atlas.json.gz unrestricted-colored-cover/replay.tar.gz six-type-convex/replay.tar.gz (or their named certificates.json.gz). The signed equality and positive inequality weights are verified in the rational numbers on all 144 affine coordinates. The 85 logical exclusions use the already checked support-size-independent 016 and 127 implications and positive 337 population; this package does not need the exactly-six census.


Extract `replay.tar.gz` and run the indicated command from its `seven-sieve/` directory. Archive SHA-256: `c4b08c91e659434303f088211a0536ffdf27951c2cd35a2b6948b1785a185ba2`.
