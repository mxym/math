# Two further rank-38 global four-type supports fail the physical positive-edge count

Zhang, Yongxian · December 2026

Assume Seidel rank 38 over F7 and no global 018 or 026. From the five four-type possibilities, remove (024,121,230,337) and (121,125,230,337). Only the companion triples 016/127/230, 020/024/121 and 020/121/125 remain. These are graph-wide, not pointwise-in-extension conclusions. In particular **if 020 is globally absent, then the only possible four-type support is {016,127,230,337}.** No claim of realization or of full exclusion.

## Lower count from the 138-coordinate rank-38 chart

The objective 344 U121 is the graph-wide number of charge-positive (1,21) fields. On the first support it is at least 297802070300585424/30737846131033 (>9688); on the second it is at least 860838249967779007/103605289509074 (>8308). Each exact certificate has 52 positive multipliers. Besides the published ordinary rank-38 nonnegative rows, the only rows are -U_k for globally absent selected types k. No root, triangle-distribution or raw040 condition is imposed. The attached standard-library verifier checks exact identities in every coordinate and checks that absence multipliers are used only for unlisted types.

## Upper count on both supports

Fix the unique positive edge pq of a charge-one cost-21 field u. The physical reflection u' = d_p+d_q-u has the same positive edge. The centered representative is z=u-(d_p+d_q)/2; reflection negates z, and z²=12. Choose one representative per reflection pair, coding it by its six signs on the mate pairs in the p-wing. On the p- and q-wings the signs are half-integral and the other nonzero sites are the six far cycle vertices with entries ±1. Reversal complements all six bits. These facts do not presuppose absence of 125 (see the published cost-21 six-cycle proof).

On the first support, 016,020,026,125 are absent, so the existing physical-edge parity theorem applies verbatim, giving at most four fields per edge. Here is, independently, a parity proof **covering both supports simultaneously** without using the absence of 125. All that is needed for the argument below is absence of 016, 018, 020 and unit 026; **024 need not be absent**. Orient distinct pairs z,w so d=z·w≥0. Both z-w and z+w are nonzero actual integral neutral graph fields of norms 24-2d and 24+2d; their inner product parameter d is integral, and the neutral minimum 14 gives 0≤d≤5. Every neutral field of norm ≤24 is signed unit. Thus absence of 016,018,020 excludes d=4,3,2, respectively. For the rest, let k be the Hamming distance of the six-bit words and h the count of common far vertices. Oppositely signed far overlaps are impossible: z-w would double there, violating its signed-unit condition. Hence d=6-2k+h.

* d=0: z+w also has norm 24, so there are no same-sign far overlaps either. Thus h=0 and k=3.
* d=1: z+w has norm 26, and it cannot be a unit by hypothesis. Any norm-26 vector has at most one +2 and one -2; subtracting the graph site column at any +2 produces (up to sign) a 121 unit, and another +2 at another site would remain at least +2. A larger coordinate is ruled out by the same norm change. The argument for -2 is symmetric. The doubles in z+w are exactly common far vertices, so 1≤h≤2. Since d=1, h is odd, giving h=1 and k=3.
* d=5: z-w is a norm-14 signed Fano root. The original wing endpoint p is outside its support and sees k positive and k negative sites in the p-wing. Any exterior site sees at most one of each Fano sign, because every pair on a sign shore already exhausts its two common-neighbor slots on the opposite shore. Thus k≤1. The case k=0 would give d≥6, so k=1.

All distances are odd. Reversing a chosen representative replaces k by 6-k, preserving parity. Consequently any three distinct pair representatives would have three pairwise-opposite word-weight parities, impossible. Each physical edge therefore supports at most two reflection pairs, i.e. at most four fields. With 693 edges the graph-wide count is at most 2772. This contradicts both lower bounds. On the second support 125 is explicitly allowed, but no 125 absence appeared in this argument: the old proof used it only in the d=3 subcase, here removed by absence of 018 instead.

Sources for the physical inputs: [six-cycle and reflection](../../unpublished-neighbor-sieve/shared-norm-18/cost21-cycle-edge-cap.md), [six-bit description, raw norm-26 doubles and Fano endpoint](../../unpublished-neighbor-sieve/shared-norm-18/cost21-edge-parity.md). Run `python3 verify.py` beside `duals.json.gz` to check both numerical parts using exact arithmetic.

## Exact replay archive

Files: README.md, verify.py, duals.json.gz. Deterministic gzip tar; SHA256 and length: 1627ec5688d8cbc994819a27f58c7fcaff449932f694d23a6efc1585daf97beb 14425.

