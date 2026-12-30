# Sixteen native labels: complete station screen of the synchronized cores

Zhang, Yongxian

Assume station 7-rank 38, at least sixteen original-native Hoffman 22-cocliques, and centered real dimension at most thirteen for the *entire* original-native collection. The [previous profile front](https://github.com/mxym/math/commit/285eb8494099a003011117e9174dd3420de229c3) then permits choosing thirteen independent sets and three further sets and yields 734 necessary diagrams. On exactly this domain we obtain:

| labels already named | input | after integer station screen | excluded by integer price | retained |
|---:|---:|---:|---:|---:|
|12|1|1|0|1|
|13|0|0|0|0|
|14|5|5|0|5|
|15|1|1|1|0|
|16|727|515|500|15|

In particular 712 of the 727 full diagrams are impossible. The retained diagrams are necessary, not realizations. The 12-label core still needs four attachments, the five 14-label cores two each. There is no complete J16 or kw exclusion here.

**Method.** The only changes in the [published fifteen-label physical calculus](https://github.com/mxym/math/commit/1226ebd533369f3316113b88625d28a92ee9cf35) are the diagram size, possible rank, and an algebraically simplified product. Set H diagonal 22, with off-diagonal −5 for intersection one, 4 for intersection eight. A mark b at a physical station has pairing y=9b−2 with the sets and its station vector has norm 28. Use a nonsingular principal basis of the Gram to generate all possible marks, checking the dependent rows and projected energy e=yᵀH_basis⁻¹y≤28. Above e=1 the multiplicity is at most floor(27/(e−1)), since distinct station vectors have mutual product at most 1. If an actual station is common to three pairwise-singleton-intersecting named sets, the fourth actual native set forces the known pair rows and puts the station in the **total** native span; use e=28 only when the named rank already equals thirteen. A rank-r core with z labels left to attach can be rejected for r+z<13, never for being merely deficient.

For each possible additional cost-22 direction enumerated in the basis span with pair vector q (entries −5 or 4 on the basis) and α=H_basis⁻¹q, require denominator prime to 7 and integrality of (2+αᵀy)/9 on every retained mark before treating it as forced. The candidate then has an integer field with mass and squared norm both 22, hence bit values, and the cleared pairing condition puts it in the original native class. Compare it with every existing set and with other such forced directions. For two of these the centered product is α_bᵀq_a; this avoids multiplying two big adjugates. A dependency even on all allowed station marks is necessarily a genuine binary dependency, so impossible short weights can be rejected. Propagate only integer marginals on at most three sets; after forty rounds any unresolved chart is retained. The independent price verifier rebuilds all columns from the retained marks and proves nonnegative left coefficients with a strictly negative right side. No floating decisions are used in replay.

Arithmetic uses signed 128-bit fraction-free elimination and exact Python integers for the prices. For bases of size ≤13 the order-13 minor row-Hadamard bound is 28¹³ (22²+12·5²=784); for mixed adjugate minors positivity gives the geometric mean of the corresponding principal bounds. Twice the square of 28¹³ is <2¹²⁷. The one-direction contractions after clearing the denominator use only the adjugate times integral entries of absolute value at most seven, and a verified cost-22 direction has |Dα_i|≤22¹³. The pair comparison above has only 13 such terms with a factor of absolute value at most five.

**Replay.** Run `python3 -IBu verify.py FRONT SHORT_PLANES [W]`, where FRONT is the previous synchronized J16 front and SHORT_PLANES its frozen plane dependency. Without W it rebuilds all 71 profile outputs in a temporary directory. To reuse an already regenerated front, provide its writable output directory W: every one of its hashes is checked, the station executable is recompiled, and the complete physical screens and price inequalities are replayed. W receives the retained diagrams with their station-mark bounds.
