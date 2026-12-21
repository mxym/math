# A four-family direction–population trade at every Seidel rank

Zhang, Yongxian

For any hypothetical Conway graph, fix any maximal determinant-49 extension H and let N_i(H) count actual eligible signed-unit fields of type i, with both signs counted at neutral charge and only positive charge otherwise. The following inequality requires **no absent type or graph automorphism**:

    N016(H)+(29789/654940) N024(H)+(1/66) N026(H)+(5/33) N121(H)+(4/33) N125(H) ≥708/11.

The standard-library checker gives a 30-term positive combination of original inequalities of the [universal 120-coordinate, 3,591-column three-station chart](../2026-12-20-conway-allrank-three-color-census/README.md). Each of the five true count forms is 8U, because it has nonzero residual norm. The verifier checks the combined row directly with no absence equalities, rather than recovering it from a floating optimum. In particular this new trade does not require absence of 228; the distinct result using norm-16 projective constellations to force a hit among five types should not be conflated with it. Any H missing the four types 024,026,121,125 must have at least 66 oriented 016: its N016 is even.

Write p=7^((44−r)/2)+1. Any one non-isotropic residual direction is eligible at a fraction 8/p of all H, by the usual orthogonal space incidence counts. Thus the same linear form in the **whole-graph actual** N's is at least 708p/88. At rank 38 this is 30444/11. If only 026 of the five displayed families appears, the true graph-wide 026 count is at least 182,664 at rank 38. If only 125 appears, the per-H 125 lower bound is 531, hence whole-graph rank-40 125 is at least 3,319. These are population requirements, not case exclusions.

Let D4 be the number of **distinct native residual projective directions** occupied by the indicated four types (one native projective direction can support many fields). The fraction of H seeing any such directional hit is at most 8D4/p, by the union bound. Summing the 66 clean-H requirement and applying the exact 016 incidence factor yields

    N016 + 66D4 ≥ 66p/8.

In rank 38 this reads N016+66D4≥2838. If 020 is absent, the [prism-corrected 016 bound](https://github.com/mxym/math/commit/ee2f0b214a4dc9f436fced41015a32d2e491ca1e) N016≤1536 proves D4≥20. If N016=0, every maximal H sees at least one of the four. Through each singular point of the rank-38 residual minus space there are 50 maximal beams H, and any nonsingular d in its perp covers only eight such beams (the quotient is the four-dimensional minus space). Hence every singular point sees at least seven distinct native directions. Counting 2,752 points and 400 per nonsingular direction gives D4≥ceil(7·2752/400)=49. At rank 40 the same clean-H assertion by itself gives at least seven directions if there is no 016. These bounds concern realized projective directions, not the number of marked graph vertices.

If the five-family hitting directions in rank 38 comprise exactly eight, the [five-family pencil theorem](../2026-12-21-five-family-hit-ranks36-38-40/polar-cover.md) places them on an anisotropic line. Each such direction is eligible at 400 H, and the common eligible H of any two are the 16 maximal planes in the split four-space perpendicular to the whole line. Thus exactly 3088 H see a direction from the five families and at least 14112 H miss all four counted by D4. In this special case N016≥2330, by rounding 66·14112/400 up to an even integer.

Replay: `python3 verify.py ../2026-12-20-conway-allrank-three-color-census/allrank-trip-joint-reduced.json.gz`; the checker pins the public 120-coordinate source, SHA-256 f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686. Checker SHA-256 4c8a6e1dafc2a80530ff9c755ed9cf113f0f8458898144278b64294047d7fafc.
