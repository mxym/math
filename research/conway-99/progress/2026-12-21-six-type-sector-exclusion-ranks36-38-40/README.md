# A paired-sector inequality excludes a six-family support in ranks 36, 38, 40

Zhang, Yongxian

With Seidel rank 36, 38 or 40 an SRG(99,14,1,2) must contain at least one actual signed-unit family among **024, 026, 121, 125, 228, 337**. Equivalently, the remaining six types **016, 018, 020, 127, 226, 230** cannot support the selected census alone. No absence is imposed on any of these last six. The statement does not cover rank 42. Apart from the previously excluded {016,018,127} this does not remove any of the nine currently open rank-40 exactly-three candidates: it is a containment obstruction also valid at higher support sizes.

Use the [preceding five-family proof's norm-16 residue restrictions and rank reduction](../2026-12-21-five-type-sector-exclusion-ranks36-38-40/README.md). Its four-dimensional search comprises all 175 projective square-2 vectors and all 50 maximal isotropic directions, without pinning a point. In the local quadratic identities additionally **retain the entire raw (2,30) shell**. The deletion list for the rank-48 four-gluing rows is now exactly (0,24),(0,26),(1,21),(2,28),(3,37). As before a nonunit 026 would require 121; the (1,25) column is exactly eight times (0,16); and (1,27) retains a nonnegative remainder after subtracting nine times (0,18). The physical reasons, charge convention, W123≥99, W014≤4, and original [640 identities](../../unpublished-neighbor-sieve/shared-norm-18/two-type-residue-balance.md#unaveraged-residues) are unchanged. These inputs do not exclude true 230,020,226. A priori at most one perpendicular projective-sector pair can be used at any fixed H, since ±3-products between distinct norm-16 fields are still forbidden by no024,026,121. Leave its two eligible integer line counts m,n free, including zero.

The three exact nonnegative combinations in the new verifier now give

    68418/4115 ≤ m ≤ 115017/1096,        2m − n ≥ 15692026/1408787 > 0.

The same applies on interchanging m,n by changing the reference anti-isometry. Thus each sector has **17 to 104** lines, and neither sector can be twice the opposite one. The previous absolute 19–49 bounds need not hold when 230 is permitted. For the fourteen-site maximal pools, each global residue point is alone in a bucket somewhere and hence weighs at least 17; a seven-point bucket exceeds 104. For the twenty-site pools an additional incidence is necessary:

* Classify a point as A if it belongs to three of the triple buckets, B if six. Every one of the 980 pools has ten A and ten B points. Its 50 extension lines give twenty parallel pairs of buckets of shapes ((A),(B)), and thirty of shapes ((A),(A,B,B)). Each point appears in two of the first twenty pairs. Among the latter thirty, each A occurs three times alone and three in the triple; each B occurs six times in the triple and never alone.
* Put x and y for the total weights on A and B. Sum 2m>n on the twenty pairs with m on the B side: 4y>2x. On the thirty remaining pairs use m on the singleton A side: 6x>3x+6y. These give 2y>x and x>2y, a contradiction.

The verifier checks each listed incidence site by site on all 1,080 possible pools (25,737 search nodes); the covering and lift to ranks 36,38 from a four-dimensional K-perp/K are exactly as in the preceding proof. No volume estimate, averaging over independently chosen extensions, or numerical solver decision is involved. `python3 verify.py` is a standalone standard-library replay taking about two seconds; SHA-256 8ca3d81443127c7c6fec493d910b6975511718c882a34ebb38ac342e50489f41.
