# Height-four neutral 020s inject into a recognizable unit 234 subclass

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), let f=1_S−1_R be an oriented neutral norm-20 field with both ten-site sign shores independent. Call a site outside S∪R height h when it has h neighbors in each sign. Suppose some p has height four. Then f determines a true unit234 u. This is an injection **without keeping p as a mark**, and the six-site sum below characterizes its image. No rank or other marking absence is imposed, beyond the expressly assumed independent shores. In particular it applies to the 020 differences in the no228 branch, where independent shores follow from the edge shift.

## Forward map

Each signed site has four opposite-sign neighbors. For an exterior site of height h, its exterior neighbors have total height 20−5h by A²=12I−A+2J on 1_S. Thus h≤4, and the six exterior neighbors of p are all height zero. The [height first and second moments](2026-12-21-angle2-no-height-four/README.md) are 100 and 30 on 79 exterior sites, giving n0=9−n3−3n4. Consequently n4=1, n3=0, n0=6 and (n1,n2)=(48,24). Thus p is unique.

Set A0=N(p)∩S and B=N(p)∩R, both of size four. In the neighborhood matching of p, the six height-zero neighbors are paired among themselves, and A0 and B mate across signs. Any far S site has exactly two common neighbors with p, both in B, since it misses the height-zero sites and has no same-sign neighbor. Its B-pair is unique: two sites of B already share p, so each B-pair can have only one further common neighbor. Thus the six sites P=S∖A0 give the six distinct two-subset labels on B. Each b∈B sees precisely three of P. The analogous facts hold for the six far R sites and A0.

Write D=3I−A_graph. The integer field
```
h=A_graph 1_S−3·1_R−1=−D_S+3f−1
```
has charge −1 and squared norm 49: D_S²=410 by independence and f·D_S=70, so (h+1)²=170 and the sum of h+1 is 110. Set u=d_p−h. Its charge is two and its norm is 23+49−2·19=34, since h(p)=3 and h·d_p=7·3−2=19.

On S the intermediate h is −1, on R it is zero, and outside it is height minus one. Accounting for the station vector d_p shows that u is +1 exactly on P and −1 exactly on B and the 24 height-two exterior sites. All remaining values are zero. Thus u is genuinely unit234 with six independent positives. Its negative sites incident to exactly three positives are precisely B: each height-two exterior site sees at most two old S sites, while all four B sites see three P sites. Equivalently the B sites have negative internal degree three, since the charge-two row of a negative site equates its positive and negative degrees.

Recover f from u by reading those four B sites. Each pair of B has a unique positive cap label in P, and its *other* common neighbor is p. The p-neighborhood matching with B gives A0. The six R sites outside N(p) are the second common neighbors (besides p) of the six A0 pairs. Together with S=A0∪P and R equal to B plus those six sites, this is the exact inverse on the image. There is at most one preimage, not merely a bounded number of possible roots.

## Six-site exact converse

Take any true unit234 u with six independent positives P. Let B be the negative sites seeing exactly three of P. The following are necessary for an image: B consists of four independent sites, their six distinct pairs each share exactly one P site and these P labels are all distinct; the other common neighbor of every B-pair is the same site p. Suppose these conditions hold. Every p–P edge is forbidden by its two shared B neighbors. The site p cannot be negative because then it misses P but has a negative neighbor in B; it cannot be positive since each P label has only two B-neighbors and p touches all four. Thus u(p)=0. Its zero row then gives exactly four negative neighbors, namely B.

Let A0 be the four p-neighborhood mates of B, and C the six sites given by the second common neighbors of pairs of A0. The inverse predicate explicitly checks that u(p)=0, u vanishes on A0, p misses P, S=A0∪P is independent, and C is disjoint from S∪B; it also checks that the other negatives have P-height at most two. These inexpensive predicates all hold in the direct images. The six C sites are distinct and nonadjacent to p: a nonneighbor of p has exactly two common neighbors with p, while no neighbor of p can hit two A0 sites in the neighborhood matching. Thus every r∈C sees exactly two A0 points, and R=B∪C is a separate ten-set.

The scalar test is
```
                         L=Σ_{r∈C}(d_P(r)+u(r)).
```
One always has L≤12 under the preceding predicates, with equality if and only if this u is a forward image. To prove it, put h=d_p−u (charge −1, norm 49) and w=h+D_S+1. We have h=-1 on S, h·D_S=-90, w neutral and w²=180. On S the value of w is 3; on B it is −3. On C it is −1−u(r)−d_P(r), since each such r misses p and sees exactly two A0 sites. For f=1_S−1_R, of squared norm 20, this gives
```
                 w·f=48+L ≤ sqrt(180·20)=60.
```
Equality means w=3f, hence f is an actual neutral eigenfield. The equal-size-shore eigen-equation gives e(S)=e(R); since S is independent, so is R. The root p then has height four. The forward formula h=−D_S+3f−1 returns precisely u. Conversely the forward image makes w=3f and L=12. This tests just six known outside sites in the final step; the equivalent pointwise equality is u(r)=0 and d_P(r)=2 at each r∈C.

All forward translations are station vectors and a constant. Thus restriction to fields eligible in a fixed maximal seven-extension preserves the injection. The converse when u is eligible also preserves eligibility: the equality gives 3f in the same residual perpendicular condition, and 3 is invertible modulo seven.

Consequently the number of **oriented independent-shore** height-four 020s is at most the number of true 234s in this recognizable subclass, graph-wide or in one maximal extension. This does not assert that a height-four 020 occurs or forbid the r10 co-positive case.

## Population strengthening from triangles and squares

Write H for the number of oriented independent-shore height-four 020s in the scoped population. On each image u, the four B negatives are independent and have internal negative degree three, so they have twelve incidences into H2. The twelve vertices are distinct: two B sites already have p and their P label as common neighbors. By the negative-triangle switch in the [135/234/444 census](2026-12-21-135-234-444-triangle-switch.md), every negative triangle of a unit234 is an isolated negative component. Such triangles therefore avoid B and these twelve H2 neighbors, leaving at most four disjoint triangles among the other twelve H2 sites.

One can price squares as well. For an H2 site, its ten exterior neighbors have total height ten; the exterior classes are H1,H2 and the six old height-zero sites, since it misses p. Hence its number of H2 neighbors equals its number of old height-zero neighbors. Each old height zero has the height-four root and its old zero mate among the 27 old vertices, and its other twelve neighbors have total height sixteen, so four of those are H2. Thus there are exactly 24 ordered H2–H2 incidences, or twelve edges inside H2. A negative square contains at most one B: B is independent, and the opposite two H2 sites in a square with two B would both be common neighbors of those B sites, which is impossible. A negative square uses four H2 edges if it misses B, and two if it meets B. Under no unit026, the negative squares of unit234 are pairwise vertex-disjoint by the [negative-square theorem](2026-12-21-234-337-negative-squares.md); all miss its isolated negative triangles. If w0,w1 count the squares without or with a B point and t counts negative triangles, then
```
3t+4w0+2w1 ≤ 12,     w1≤4,     so 3t+4(w0+w1)≤20 .
```
An ordinary unit234 has 24+e(P) negative edges, giving 3t+4w≤24+e(P) in the same no-026 scope. In particular t≤8 there because the positive edge bound is two, as cited in the 135/234/444 switch note. Our images have e(P)=0, so they save four units in this joint bound.

Use positive-charge oriented genuine counts U121,U135,U234, J for the charge-four cost-44 stock (necessarily all negative), and W for 337 negative-square flags meeting both positives, exactly corresponding to unit234 negative-square flags. The 135/234/444 switch note gives Σe(P)=9U121 for unit234 in no026 scope, 11J=Σ_135 t+Σ_234 t and t≤6 for ordinary unit135. The injective h4 census therefore gives
```
4H + Σ_234 t ≤ 8U234,
4H + 4W + 3Σ_234 t ≤ 24U234 + 9U121,
4H + 11J ≤ 8U234 + 6U135,
4H + 4W + 33J ≤ 24U234 + 9U121 + 18U135.
```
All four inequalities hold graph-wide when 026 is globally absent. They also hold in one fixed maximal seven-extension with no **eligible** unit026: the used square and triangle switches and the contradiction transfers to 026 are translations, constants, or sign changes preserving fixed-extension eligibility, as is the h4 injection. One must not substitute the count from one extension into a graph-wide row. The joint inequalities are prices on the h4 stock; they do not force any h4 input.


## Stronger paired-orientation price

Pair each input f with −f; the two distinct unit234 images have negative shores B∪H2 and A0∪H2 respectively. Negative triangles are exactly the triangle components of H2 (triangles in a unit234 are isolated, whereas B or A0 has negative degree three). Pure H2 negative squares are the four-cycle components of H2, common to the two orientations. Here H2 has maximum degree two, as checked above.

Consider a negative square containing one B site. Its other three vertices form an H2 path of length two. Each path endpoint y has an H2 neighbor, so d_H2(y)≥1. Since y sees B, the two common-neighbor slots for y and p force exactly one h0 contact and no A0 contact; thus d_H2(y)=1. The middle has two H2 neighbors, hence two h0 contacts and no signed near-p contacts. This is therefore an entire three-path component of H2. Its endpoints each see exactly one signed near-p site, which in this case is the same B site, so that component can close to at most one B or A0 site, not both. In the opposite image the endpoints have negative degree one and cannot be square corners.

If t and w0 count triangle and square components of H2 and w1^+,w1^− count the one-anchor squares in the two images, the twelve H2 edges give
```
3t+4w0+2(w1^+ + w1^−) ≤ 12.
```
Thus summed over the two distinct images, 3t(u)+4w(u) is at most 24. The paired image assertion is unconditional for any independent-shore height-four source; it does not need the no026 square packing assumption. In the population substitution retain the no026 scope and normalization above. Each ± input pair saves 24 units over the ordinary pair budget 48 for two independent-positive images, so the coefficient is 12 per oriented input:
```
12H + 4W + 3Σ_234 t ≤ 24U234 + 9U121,
12H + 4W + 33J ≤ 24U234 + 9U121 + 18U135.
```
This supersedes the coefficient 4 in the preceding joint square/triangle rows. The triangle-only prices above still hold. Pairing also preserves eligibility in a fixed extension.
