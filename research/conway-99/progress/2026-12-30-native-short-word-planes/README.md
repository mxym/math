# The two-dimensional short-word atlas for native Hoffman indicators

Zhang, Yongxian

In a hypothetical rank-38 Conway graph, let two independent binary relations on the indicators of original-native Hoffman 22-cocliques generate a two-dimensional binary code. On its support distinguish the three nonzero column classes, of sizes p,a,b in increasing order. The three nonzero words use the unions of two classes. There is no palette, total-span or total-family-size hypothesis. For the seven listed types we obtain this complete *necessary* catalog of marked singleton-intersection diagrams:

|Classes|Three word weights|Joined diagrams|Real PSD|After integer propagation|Remaining|
|---|---|---:|---:|---:|---:|
|1,5,5|6,6,10|0|0|0|0|
|2,4,4|6,6,8|5|3|3|1|
|2,4,6|6,8,10|3|2|2|1|
|3,3,5|6,8,8|3|3|3|0|
|3,3,7|6,10,10|7|4|3|1|
|3,5,5|8,8,10|6|5|5|2|
|4,4,4|8,8,8|139|79|75|15|

The surviving identifiers are printed in a canonical ordering that retains the three named color classes. A hypothesis passing these tests is not asserted to occur. In particular **two six-words cannot intersect in one label; a six-word and an eight-word cannot intersect in three labels.** Together with the [single-overlap theorem for six/eight](https://github.com/mxym/math/commit/f6e28f93e714d2c7fee428f9d1719c607ede3cfa), every six-word is binary-orthogonal to every six- and eight-word: distinct six-words meet in at most two, whereas a six- and an eight-word cannot meet in five or six because their difference would be a word of weight four or two. Of the 56 preliminary length-16 profiles left by the six/eight single-overlap and the [four eleven-word exclusion](https://github.com/mxym/math/commit/bac8457ecca7a25b3c38a06bd81b9bfb64aa8289), the two new empty types together rule out 25 further profiles, leaving 31 for subsequent work. This does not close J16 or kw.

**Source coverage.** An edge means the pair meets in one, a nonedge that it meets in eight. Use the published [six/eight shapes](https://github.com/mxym/math/commit/fe65e8a63abf11157345f9ca0fe4b5a711d2c2de) and [ten-word shapes](https://github.com/mxym/math/commit/1fd307cb9219c619c5e036ce9505f1e9ad0f3887). There are two triangles in a six-word; an eight-word has one of four shapes; a ten-word is two five-cycles or a six-cycle plus four isolated labels. Thus the (1,5,5) exclusion also has a one-line proof: a six-word's triangle not containing the shared label survives intact in the symmetric difference of the two six-words, contradicting triangle-freeness of the ten-word.

The induced diagrams on the three unions P∪A, P∪B, A∪B specify **every** pair on all labels, including all cross-class pairs. Enumerate every possible labeling of each allowed six/eight shape, and for ten use the complete orbit under adjacent transpositions. Join only at consistent overlapping pairs; whenever the incidences from a label into a whole word are all known, enforce even parity. This follows by pairing the binary-zero relation with that label's incidence vector; its diagonal 22 contributes zero. After each join canonicalize only within the three original colors (and inert padding), without assuming any symmetry of the actual graph. Equitable refinement with exhaustive individualization and exact-twin pruning yields labeled representatives. Equal-sized colors are not silently identified. Test the real scaled native Gram H=18I+4J−9A for PSD by exact fraction-free elimination. All active domains have at most thirteen labels, all nonnegative principal and mixed minors of an actual PSD Gram are bounded by 22 to the minor order. For indefinite sources the row Hadamard bound is at most 28 to order ≤13, and twice the square of 28¹³ is below signed 128-bit range.

**Station proof.** For each diagram, enforce the three actual even words and all their signed half-sum pointwise cost inequalities with constant and single-station translates. The scaled station row is 9b−2 with norm budget 28 and class multiplicity at most floor(27/(e−1)) for projection energy e>1. Integral native closure and the singleton-triangle-center test apply to the actual named span without assuming it is the *whole* native span. In particular no full-span station equality is used, even for the 13-label charts of rank 13. The [six/eight single-overlap paper](https://github.com/mxym/math/commit/f6e28f93e714d2c7fee428f9d1719c607ede3cfa) gives the normalization, signed half-sum formula, and validity argument also used here. Any unfinished propagation is retained. For each priced chart the verifier constructs all station columns and checks all integer multipliers against the actual total, one/two-set marginals, physical three-set bounds and mark capacities. It requires a nonnegative coefficient at every station column and a strictly negative right side.

**Reproduce:** `python3 -IBu verify.py`. Needs C++17 and Python's standard library, no solver or downloaded graph tables.
