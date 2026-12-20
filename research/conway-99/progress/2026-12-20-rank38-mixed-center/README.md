# Three fields share a positive root, its four negative neighbors, and a specified second positive

Zhang, Yongxian.

On the same selected rank-38 support contained in {018,024,121}, there is an extended physical seed marked by at least three distinct signed norm-18/24 fields. An extended seed is a root v, four transverse negative neighbors Q of the isolated positive v, and a pair from Q whose unique second common neighbor is also positive. At least one marking has norm 24, because at most two norm-18 markings can have a fixed original seed. The extended seed is not claimed to be the same seed that bears at least five markings in [the preceding result](https://github.com/mxym/math/commit/ea6883a069700bdec6c0afa360800346991942d3). No graph or fields are constructed.

## Counting centers for a single signed field

For a good (transverse) positive root v the number h(v) of its six pair centers that are positive is the number of other positive vertices sharing exactly two negative neighbors with v. All pair centers are distinct, since a distance-two point has exactly two neighbors in the root neighborhood. A norm-18 field has nine independent points on each shore, joined 4-regularly on this support. Among the eight other positive vertices there are 4·3=12 incidences to its four negative neighbors, at most two per vertex, so h(v)≥4. Each signed norm-18 field contributes at least 36 extended markings.

Now consider a norm-24 field. Its two 12-point shores induce e≤3 edges apiece. At an isolated positive v write Q for its four negative neighbors (without yet demanding transversality). Put D(v)=Σ_{q∈Q}deg_N(q), and let z(v) count other positive vertices with no negative neighbor in Q. In the eleven other positive vertices the incidences to Q total 12+D(v); multiplicities are 0,1,2. Thus h(v)=1+D(v)+z(v) for good v. At e≤2 at least 12−3e≥6 roots are good, so their h's already sum to at least six.

At e=3 both shores are three disjoint edges and six isolated sites, by the nonnegative wedge identity in the preceding result. Mark the six matched vertices on each shore. Each 2×2 block between a positive matched edge and a negative matched edge has at most two adjacencies: a three-edge block would have a physical graph edge whose endpoints have the other two block vertices as two common neighbors, violating λ=1. The matched negatives have 30 positive-neighbor incidences, at most 18 to matched positives. Hence at least 12 go to isolated positives. On the latter D(v) is just the number of matched negative neighbors. Of the six isolated positives at most three, say b, are bad: each bad root caps one of the three negative edges, and each edge has just one cap.

For b≤2, the sum of h over the 6−b good roots is at least (6−b)+(12−4b)≥8. For b=3 put x=Σ_good D(v), so Σ_bad(4−D(v))≤x. If x≥3 then Σ_good h≥6. If x<3, at least 3−x good sites have D=0 and at least 3−x bad sites have D=4. Each such good/bad pair has disjoint negative neighborhoods (only isolated versus only matched negatives), contributing one to the good site's z. Therefore Σ_good h≥3+x+(3−x)²≥6 for integer x=0,1,2. This proves the six-mark bound in all cases.

## Population and exact checks

The [physical-edge count and minimum N18 for this face](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/cost21-edge-parity.md) give N18≥10080; the numerical argument already works with this and N24≥53458 alone: 36·10080+6·53458=683628. The three attached exact duals for the earlier two-site chart, with the valid extra row N18−10080≥0, sharpen N24 to 53872, the previous unextended joint lower bound to 252336, and 36N18+6N24 to 686112. There are 99·C(7,4)·16·6=332640 physical extended seeds. Since 686112 exceeds twice that total, the asserted triple follows. No lower bound on actual overlap between the two pigeonhole conclusions about different sorts of seeds is used.

Extract the [standard-library replay](rank38-mixed-center-replay.tar.gz) (SHA-256 `3dfb22844d971cca31be707d95d387ba4eee9a1d90592c57df2818f73bb9166b`) and run `python3 verify.py`. Regenerate the included reduced pair chart as described in the preceding note. The actual signed populations have the factor 344, and the role of N16=N20=0 for the norm-18 seed theorem is unchanged.

The [double-norm-24 follow-on](../2026-12-20-rank38-two-n24-same-center/README.md) forces two norm-24 fields at an extended seed (not necessarily the seed above) and shows the weaker flag bound separately.
