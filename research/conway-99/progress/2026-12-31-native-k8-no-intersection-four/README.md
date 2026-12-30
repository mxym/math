# A matched-clique native eight-word meets every other eight-word in at most two labels

Zhang, Yongxian

Assume station 7-rank 38; no monitored shell, cardinality or centered-span condition. In the dependency code of any family of different original-native Hoffman 22-cocliques, **every eight-word of matched-clique type K meets every other eight-word in at most two labels**. The singleton graph on a K word consists of two 4-cliques joined by a perfect matching; an edge means the two label sets meet in one station.

For distinct eight-words the sum would have weight 10,6,4,2 at overlap 3,5,6,7 respectively. The [absence of weight ten](https://github.com/mxym/math/commit/fecde6cea3e2a64c965f2c0f2b247a82e706bcc3), minimum weight six and [disjointness of sixes from eights](https://github.com/mxym/math/commit/1992ab38a3bc6f0ca3c2182de05f12dd33c577c7) exclude these cases. Suppose the overlap is four. The [marked 4,4,4 atlas](https://github.com/mxym/math/commit/f37ea2c7d2990b5cb90201640187797fc3862f9e) leaves 15 singleton graphs on three named blocks of four. Only one of these has a triangle in any of its three eight-label panels. Its graph code is (2,11152808977013861022), with three K panels.

**Gluing the actual 99 stations.** Number the 12 labels from zero in atlas order and use masks in little-endian order. The panels have masks 4080,3855,255. In standard matched order the [actual K marginals](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d) permit just two populations: either one common all-eight station, or the separated configuration with six four-label stations. Generate all isomorphisms to each of the three panels, identifying only identical weighted mask tables. Each panel has two resulting tables. Project each pair onto their four common labels; requiring the same four-label marginals leaves only two triples of tables from the eight choices.

In the first triple each panel has a common station. On the 24 possible 12-bit masks the first all-panel mask can only extend to 4095. This is impossible already in the real station projection: the 12-label Gram has diagonal 22, off-diagonal −5 (singleton) or 4 (otherwise), each singleton degree six. The sum of the 12 Gram vectors has norm squared 12(22−30+20)=144. A station in all 12 has inner product 12·7=84 with this sum and norm squared 28. But 84²>28·144.

In the separated triple let n_b count stations of mask b. Only 51 masks are possible by intersecting the three panel tables. On the first panel the masks 816 and 3264 each occur once and extend only to x=821 and y=3274, respectively. Thus there are actual stations of both these complementary masks, each containing six labels.

For panel m and submask a write [m:a](b) for the indicator that b restricted to m equals a. On all 51 masks the sum
```
[4080:1360] + [4080:1440] + [4080:2640] + [4080:2720]
+ [255:0] − [4080:1536] − [4080:2304] − [3855:1280] − [3855:2560]
```
is at least the empty-mask indicator. Its actual sum over stations is 4+17−2−12=7, so n₀≤7. Every nonempty mask disjoint from x has at least three labels, and the same holds for y (checked on the 51 masks). Every neighbor of x has disjoint label mask since labels are independent. Its total number of neighbor incidences with the six labels missing from x is exactly 24, four on each such label. Consequently at most eight nonempty-mask stations neighbor x. At least six of its 14 neighbors have empty mask. The same holds for y. These two distinct stations therefore have at least 6+6−7=5 common neighbors, impossible since every pair has at most two. This excludes the entire last chart. No numerical optimizer or relaxation is used.

**Shortening consequence.** With an actual K word, project the binary dependency code onto the positions outside its eight labels. The projection kernel consists of zero and K: no six-word can be supported there, and no shorter or odd word can be supported there. The image has minimum nonzero weight at least six. Indeed a putative image of weight at most five has one of its two lifts meeting K in ≤4 labels, hence total weight at most nine. It would have to be an even six-word or eight-word (odd words of weight ≤9 are absent). A six-word would meet K instead of being disjoint; an eight-word would meet K in at least three, just excluded. In particular outside a K in a 23-label family of centered dimension ≤17 one obtains a binary length-15 code of dimension at least five and distance at least six.

**Replay:** `python3 -IBu verify.py` in the published layout, or pass the marked short-word atlas's prices.json as the only argument. Rechecks all 15 atlas identifiers, all 8! assignments for each panel, the two joins, and every mask in both physical contradictions.
