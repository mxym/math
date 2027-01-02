# Twelve active tips at 22 axes: every edge carries at most nine

Zhang, Yongxian

In a hypothetical station-rank-38 SRG(99,14,1,2), let p belong to 22 ordinary 016 axes and suppose they use twelve active tips among its fourteen neighbors. Then at most **nine** of those axes traverse any one edge through p. No restriction is imposed on any other field family. The result does not assert existence for nine or exclude all twelve-tip stars.

The [eleven-edge exclusion](../2027-01-02-ordinary-eleven-edge-excludes-twenty-two/) and the preceding caps leave only ten to exclude. By the [twelve-tip theorem](../2027-01-01-ordinary-twelve-22-requires-36/) the active set has five complete mate pairs. Thus the two unused tips are not mates of one another. Their pair is a remote label that cannot be full or one of the extra positive labels, as the latter each use a selected tip. There are at most 83 available labels. Since the 22 axes use 44 distinct extra positives, the final number of different full labels is at most 39.

## Ten old triples

Assume there are ten axes on pq. Use the old and new axis conventions of the eleven-edge exclusion, with the ten through-axes old. Each of the twelve new axes omits q. The ten triples on the twelve exclusive labels use at most eleven different labels since q is active. They use at least ten:

* Each triple uses three label pairs and no pair is repeated. Eight labels cannot give thirty.
* Among nine labels there are at least three mate pairs. Thirty used pairs would force exactly three missing pairs, a matching. This is impossible because every label has even used degree, twice its triple count, while a label in the matching would have used degree seven.

Each label has degree at most five because its partners are distinct and cannot include its mate. A fivefold label uses ten other labels; it therefore requires the eleven-label case and its mate is the unused twelfth label. Two such labels cannot occur together. This argument uses the actual tips, including private ones.

Use all positive degree histograms on the ten or eleven labels satisfying these conditions and total degree thirty. The pinned rooted construction is applied with a maximum-degree label first, as in the [twelve-edge front](../2027-01-02-ordinary-twelve-endpoint/). When its degree is five its ten partners still fit in the rooted list; the remaining labels of degree zero are left present for the matching test. The four-anchor screen, bipartite canonicalization and three-anchor Gram search are used for ten blocks. A missing four-anchor clique is not a reason for rejection. The same-shore rule and the [no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/) determine the allowed products. The lower bound on total far cancellations is now 8·10−72=8, the upper bound per axis still eight.

| Used labels | Fivefold labels | Canonical lists after screening | Gram records | Of rank five |
|---:|---:|---:|---:|---:|
|10|0|16|533|59|
|11|0|732|35,403|2,524|
|11|1|5|48|48|

All other Gram records have rank six modulo seven.

## Twelve new axes

Use the same projection and joint clique test as in the [eleven-edge proof](../2027-01-02-ordinary-eleven-edge-excludes-twenty-two/), with these changes:

1. Ten old rows and twelve new rows. The missing norm at rank five is tested with both square roots and a common residual form, just as before. The unused mate of q in the old blocks remains available to new axes.
2. At most eleven different tips besides q may be used by the combined blocks. This is tested against the actual union at each extension, not just singly against the initial ten.
3. For l selected blocks and A their union of unordered pairs of tips, use |A|−l≤39. A new block can therefore add at most 40+l−|A| new pairs. As before it must introduce a new private option and preserve an option for every previously selected block.

The program checks all 35,984 Gram records. None admits the twelve additional axes even with these relaxed criteria. This proves the claim.

Run `python3 -IBu verify.py` with the two source directories in their repository locations, or pass the common progress directory as the first argument. The verifier pins the upstream source hashes, reconstructs all three inputs in fresh storage, checks their digests, and compiles and runs the specialized extension test. Python 3.10+ and a C++17 compiler with 128-bit integers are sufficient.
