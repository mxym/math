# Unconditional partition and count of overlapping negative 444 triangles

Zhang, Yongxian

Let L count, over actual charge-four norm44 all-negative markings h, the **unordered pairs of distinct negative triangles meeting in one vertex**. Let U121 count genuine positive-charge 121s, and U026 count oriented genuine 026s. All results are graph-wide or in one fixed maximal seven-extension. No absent family is assumed unless expressly specified. Write B1 for 337 fields with a zero common neighbor, B2 for all their marked one-positive two-zero triangles, and E026 for isolated negative positive-capped edge flags of oriented true026 (the stock in the published 234 positive-edge identity).

Write Ddup for the number of flags consisting of an oriented unit026 and an **unordered pair of distinct isolated negative edges with the same positive cap**. Then the 444 overlaps are partitioned into exactly Ddup isolated-edge-type overlaps and a separate positive-path-type stock L121. The latter satisfies 2L121≤3U121. Moreover
```
Ddup ≤ min(E026/2, U026−B1),
2L + 2B1 ≤ 3U121 + 2U026,
2L + 2B1 + B2 ≤ 3U121 + 4U026 .
```
The last uses E026=Σe(Neg026)−2B1−B2≤4U026−2B1−B2 from the published [234 positive-edge census](2026-12-21-234-positive-path-switch.md) and [026/337 transport](2026-12-20-unit-26-37-transport.md). In the no026 case the first row recovers the earlier 3U121/2 bound.

## The partition and consistency at both endpoints

For an overlap T,T′ at x, the [444 triangle switch](2026-12-21-135-234-444-triangle-switch.md) gives genuine u=−h−1−D_T of type234. The pair e=T′∖{x} becomes a positive edge of u capped by the negative x. The two cases of the unconditional positive-graph classification in [234 positive-edge census](2026-12-21-234-positive-path-switch.md) are a marked isolated matching edge, or an arm of the unique positive P3. (The zero-capped edge class cannot occur at this marked edge.)

In the isolated case τ=u−D_e is genuinely unit026 by that edge transfer. It has positive x, and e is an isolated negative edge capped by x. The other pair e′=T∖{x} is also an isolated negative edge with cap x: it was on the isolated negative triangle T of u, and it misses the new negatives e, since those outsiders meet T only at x. Thus this gives a Ddup flag. Conversely from τ and two isolated negative edges e,e′ capped by positive x, lift u=τ+D_e. The triangle T=e′∪{x} is negative, and h=−1−u−D_T has both T and T′=e∪{x} negative. Indeed the e-endpoints in u are positive and meet T just at x. The resulting h=−1−τ−D_{e∪e′∪{x}} is independent of which edge is lifted. Starting at the opposite endpoint T′ therefore gives the other lift, with its marked edge isolated also. This shows exact bijectivity on unordered overlap pairs and proves that if either endpoint is of positive-path type, then both are.

## Bound the positive-path endpoints

For a path-type endpoint let a−m−c be the positive P3 of u with marked arm a–m capped at x∈T. The three sites of T each see exactly two u-positives, so c meets a distinct site y of T, and r is its third site. Under the established path inverse v=D_{a,m,c}−u, the endpoints a,c are isolated positive in the resulting 121, and x,y,r have values −1,0,+1. Indeed they have two, one, zero contacts respectively in that P3. The zero y sees positives c,r. The standard 121 two-step fact (a zero seeing two positives has four negative neighbors exhausting its two-step walks to the positives) implies that its nonnegative neighbor r cannot itself see a positive. Thus r is the third isolated positive. The zero y is the pair's unique zero common neighbor of c,r, and x is the unique negative common neighbor of a,r.

This encodes the mark by one incidence from the isolated-pair zero label for {c,r} to the isolated-pair negative label for {a,r}. The common isolated positive r of the two labels identifies a,c; their unique common zero m recovers u, and T={x,y,r} recovers h and the marked overlap. It is injective. In any fixed 121 let y be the zero label for one pair of isolated positives. Its four negative neighbors supply exactly its eight positive two-step walks. The counts at the two isolated positives it touches, the third isolated positive, and the two positives on the unique positive edge are respectively (1,1,2,2,2). If y saw both cross negative labels, they would exhaust the first three quotas, requiring both other negative neighbors to meet both endpoints of the positive edge. An edge has only one common neighbor. Thus each of the three zero labels gives at most one endpoint flag. Each path-type overlap supplies two endpoints, proving 2L121≤3U121.

## Bound duplicated caps and give the overlap graph girth

A 026 positive x capping two isolated negative edges e,e′ has exactly the four negative neighbors on those edges: lifting on e produces an isolated negative triangle e′∪{x} in 234, so no other original negative may meet x. The neutral row makes x isolated in its own positive shore. Moreover every τ-positive meets e∪e′: if it misses e, it survives positive in τ+D_e, and must hit the negative triangle e′∪{x}. It cannot hit x because x is isolated positive in τ, so hits e′. This precludes any second duplicated cap (which likewise would have just four negative neighbors on its own two edges, disjoint from e,e′ by uniqueness of edge caps). It also precludes a negative P3 in τ: its station lift gives a true337 with the two path endpoints as its entire positive shore, so every original positive must meet the path. The duplicated cap x cannot, since its four negative neighbors belong to the two isolated edges. There is at most one negative P3 per oriented 026, and B1 counts exactly those fields by the established transfer. Hence Ddup≤U026−B1. The cap's four-neighbor restriction also prevents a third edge at the same cap, so independently 2Ddup≤E026.

The intersection graph on negative triangles of one 444 has maximum degree three, since each site has four negative neighbors and at most two negative triangles through it (its neighborhood is a matching). It has no triangles: their three pairwise intersections are distinct, and would form a triangle whose edges are already capped in the original triangles. It has no four-cycle either: reflecting one of its triangles gives two disjoint positive arms from its two cycle neighbors; the corners of those arms shared with the opposite cycle triangle are adjacent, producing a positive P4 subgraph, impossible by the unconditional unit234 positive-graph classification. In the absence of 228, degree three is impossible by the three-edge 234→228 transfer (the three overlaps give three disjoint positive edges). None of these statements asserts any overlap or solves graph existence.


## Price the matching 234 stock in the triangle census

For a unit234 matching-type field u, let e≥1 count its positively signed edges (all negatively capped), and let a count those whose negative cap belongs to a negative triangle. Write t=t(u). At either endpoint p of a positive edge, its five nonnegative neighbors in N(p) are the only available mates of the distinct contacts of p to isolated negative triangles. Thus t≤5. If that edge's cap is not covered by a negative triangle, its other endpoint is already paired to the uncovered cap at p, leaving only four slots for triangle contacts. Consequently t≤4 if a<e, and always
```
                 6−t ≥ 2−a/e ≥ (2e−a)/3 .
```
The last inequality holds for e=1,2,3, the unconditional positive-edge range. If unit228 is absent in the chosen scope, the three-edge-to-228 transfer leaves e≤2 and the final denominator can be 2.

Over the matching stock, the exact 234 positive-edge inverse gives Σe=E026, and the isolated-edge-type overlap partition gives Σa=2Ddup: a marked edge cap covered by a triangle is one oriented overlap endpoint under the 234–444 triangle reflection. The independent-positive height-four images (number H) are disjoint from this matching stock and from the two special 121-backed classes. The unconditional 234 triangle moment theorem has ordinary t≤6, the 3U121 zero-cap edge cases t≤3 and the 3U121 P3 cases t≤4, while the H images have t≤4. With 11J=Σ_234 t+Σ_135 t and the 135 bound t≤6, summing therefore gives
```
 33J + 6H + 45U121 + 2E026 − 2Ddup ≤ 18U234 + 18U135 .
```
Under no unit228 this sharpens to
```
 22J + 4H + 30U121 + 2E026 − 2Ddup ≤ 12U234 + 12U135 .
```
Here J counts charge-four norm44 fields. These are alternative triangle-only prices complementary to the joint H/square budget. The paired h4 transfer, 026 edge-stock and this overlap partition are presently enough; no assertion that a matching field must occur.
