# The clean-low-empty corner is impossible: disjoint Fano holes in the 016 triple cover

Zhang, Yongxian

**Result.** In both remaining rank-38 fourth-branch supports without a true 125, **at least one clean genuine native 028 has both shores matchings with at most one edge each**. This excludes the entire X=0 corner, including the previously required 111 actual matching octads, not the X>0 candidates. It does not assert the existence of a completely edgeless 028 at low N or eliminate either whole support.

## Physical hole lemma

An ordinary 014, called a Fano here, has two independent seven-site shores. Each site has four neighbors in the other shore. Every two points in the same shore exhaust both their common neighbors in the opposite shore: the seven opposite points use 7·choose(4,2)=42=2·choose(7,2) incidences. In particular every point outside the Fano has at most one neighbor in either shore. A genuine 016 likewise has independent 8+8 shores with four neighbors in the opposite shore. See the [Fano-016 signed intersection and geometry](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-23-fano-support-and-016-signed-mass.md) and the [rank-free angular bounds and unit test](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md): |F·U|≤6, and for different Fano lines |F·F′|≤4. These statements concern all genuine fields, not just the original class.

Fix a Fano root p and choose three of its four opposite neighbors Q. These three are mutually nonadjacent, so this is a physical transversal triple at p. Suppose an ordinary 016 occupied the same triple. Orient F and U so p is positive in both. All three Q are negative in both. Aside from p, the three Q have 3·3=9 incidences with at most seven further positive U-sites. Some two have a second common U-positive r. Since both belong to the negative F-shore, all their common neighbors are in the positive F-shore. Hence the two sources share at least two positives and three negatives.

Among F-positive points that are U-negative there can be at most one: none can see the shared U-negatives, and two choosing four F-negative neighbors each from at most 7−3=4 would share at least three. Likewise any F-negative/U-positive avoids all shared U-positives; two such sites would choose four each among at most 7−2=5 F-positives and share at least three. Both contradict μ=2. Therefore a=F·U is at least 5−2=3.

For a≥3, the neutral field F−U has squared norm 30−2a≤24. It cannot have either sign of double: removing its signed station would leave absolute charge one with norm at most 24+23−28=19, below the known floor 21. Thus **all** sign contacts agree, and a is the actual number of common sites, at least five. If a=5 there are exactly two shared positives and three shared negatives. The latter need 12 U-positive neighbors counted with multiplicity. The six U-positives outside F contribute at most six, since each sees at most one F-negative. The two shared positives contribute at most five: all six edges would give them three common neighbors. Contradiction. The only remaining value is a=6; then F−U is a genuine signed-unit neutral 018. **On any face without a genuine 018 this is forbidden.** No assumption on raw 018, native Fano, or true 026 is needed for this local lemma.

## The holes from different Fanos do not overlap

Suppose two Fanos occupied the same rooted triple p,Q, with p positive in both orientations. Each pair of Q has a uniquely determined second common positive in both Fanos. The three resulting sites are distinct: a repeated site would share all of Q with p. Thus they have four common positives and three common negatives. No F-negative point can be positive in the other Fano: it would need four F-positives outside the four common ones. In the opposite sign cell there is at most one point, as two would exhaust the same four remaining F-negatives and have too many common neighbors. Their product is at least 7−1=6, contradicting the distinct-Fano bound 4. So the common triple determines its unoriented line.

There are 14·choose(4,3)=56 **different rooted triples per unoriented Fano**. The graph has 99·choose(7,3)·2³=27720 transversal rooted triples, since each neighborhood is seven disjoint edges. Rank 38 has no repetition of such a triple between distinct 016 lines ([full rank-38 source chain](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca)). Each unoriented 016 occupies 16·choose(4,3)=64 distinct triples. With D the unoriented true 016 count and G014 the **oriented** 014 count (all cost-14 fields are unit by the same double removal),
```
64 D + 28 G014 <= 27720
```
in rank 38 without a true 018. The new local Fano hole and cross-Fano disjointness proofs themselves did not require rank 38.

## Exclusion

If X=0 in either fourth-branch no125 support, N=0, E=0 and the original 221-coordinate dense-corner rows are justified, as proved earlier [d56283a6](https://github.com/mxym/math/commit/d56283a688617e15f36e00ccde1bfaff0a3a9fcb). Two exact new prices from the same complete inputs give
```
G014 >= 53310/2261 > 23,
64 D + 28 G014 >= 9143544/323 > 27720.
```
The latter bound directly contradicts the proved holes. Equivalently D≥427 by the earlier price, whereas the physical inequality allows G014≤14 in that range. The certificate does not use the physical hole inequality as an input.

## Reproduce

`python verify.py source.zip base.py replay.tar.gz joint.b64 H0-directory`
uses the four hash-pinned source artifacts and previously published baseline proof from the dense-corner package. It replays all seven prerequisite goals and the two new positive/signed exact certificates, checking the 221 original coordinates, including zero residuals. No floating optimizer is needed.
Independent cold replay: all four H0, seven dense-corner, and two new prices PASS. The final 221-coordinate price uses 45 positive and 52 signed rows and has exactly zero residual. The physical hole proof was also independently checked. Exit status 0.
