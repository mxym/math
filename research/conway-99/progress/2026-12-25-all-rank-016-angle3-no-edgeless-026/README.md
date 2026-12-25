# No angle-three pair of genuine 016 fields has an edgeless 026 difference

Zhang, Yongxian.

**Theorem (every rank, no missing marker assumed).** For a physical pair of 016 lines of absolute inner product three, orient their unit 026 difference t. Each 13-vertex shore of t contains at least one edge. Together with the [four-edge exclusion](../2026-12-25-all-rank-026-four-edge-split-cap/README.md), only one, two or three edges per shore are possible for this kind of difference.

This does not exclude an edgeless genuine 026 unrelated to an angle-three pair, nor the whole 016 or 026 class. In the usual notation E = 2 times the sum of shore edge counts over all unoriented true 026 lines, T their number and b3 the true 016 angle-three pair count: the [injective price](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md) now gives 2b3 ≤ E ≤ 8T−2b3. These two inequalities address opposite extremes of the same actual inventory, not independent supply.

## Physical boards

Assume e=0. By the [double-root theorem](../2026-12-25-all-rank-016-angle3-double-root/README.md), the two signed 016 decks share exactly three vertices with agreeing signs. In their C8 canonical labelling, the two majority positives are 0 and 3, and the minority negative is at 9, 10 or 12, up to the sign-preserving automorphisms of *each individual deck*. The minority is adjacent to precisely one of the majority, so the common vertices are individually distinguishable by sign and adjacency. After swapping the two decks we need just the six unordered pairs in the table. There is no symmetry assumption on the hypothetical graph.

Identify the three sites, retain every private vertex (13 on either deck), and give each its exact neighbors on its own signed 16. A private vertex outside the other deck sees h=0,1,2 sites on each of its two shores. Try all such subsets; agree on the three shared vertices, impose reciprocal edges and the common-neighbor limits 2 minus adjacency. Exterior height-two vertices for either deck are independent; its blind vertices induce a forest [at all ranks](../2026-12-20-independent-height-two/README.md).

On either deck's 13 private sites, the sum of their heights against the other deck is 12−2d+2e=10 (d=1). Indeed at a private site its same-sign degree in t equals its height against the other deck minus its neighbors in the three common sites: its own shore is independent, and any adjacent common site has the opposite source sign. Summing the latter contacts gives 3·4−2d. Every same-sign t-edge goes between private sites of *different* decks, hence the sum of the same-sign degrees over either deck's private sites counts exactly the 2e edges. The solver's arc consistency and the two sum intervals only discard values with no possible assignment, then branch on every remaining value.

For each C8 deck the pair of signs touched by each of its eight height-two vertices must match a deficiency edge on the positive C8 to one on the negative C8. Try all 8! bijections, retaining 1820 after the inside-deck common-neighbor and nonnegative cross-pair remainder conditions. For a specified matching there is one vertex of each resulting height-two word; for two singleton contacts a,b of opposite signs the number of height-one vertices of their word is exactly 2−[a adjacent b] minus the known height-two uses. The 13 private vertices of the other deck must jointly fit some matching; each additional word must fit at least one still possible matching after reserving those private uses. The two matching choices are not assumed independent in reality: allowing them to vary only enlarges the possible exterior words.

For a 29-core A let x_w be the number of the other 70 vertices having the adjacency word w. Their counts must sum to 70, fill all old vertices to degree 14, and fill every old pair i,j to 2−Aij common neighbors. For each source write H,Z for all 8 height-two and 11 blind stations and h_i for its exterior height (assign zero on its own signed support). At each of the 29 vertices we also require
     
    deg_Z(i) − deg_H(i) = 3 h_i − 2.

This follows by expanding A²1_P=(12I−A+2J)1_P for a positive shore P of size eight. For i on either signed shore it gives −2 as stated. Subtract all old contributions to obtain the 498 affine requirements. The preliminary pass uses availability of each needed neighbor or pair and integer interval propagation on x_w to reject some cores. With bounds l≤x≤u and a signed-unit-coefficient row totaling K in [lo,hi], a positive coefficient requires x≥u+K−hi and x≤l+K−lo. For a negative coefficient the corresponding interval is [u+lo−K,l+hi−K]. No optimization solver, time limit or numerical approximation occurs in these eliminations.

## Independent price for every surviving core

`stations.cpp` independently regenerates 180,051 candidate words matching the two possible heights on both decks, without any of the detailed matching-capacity filters of the preliminary pass. It discards co-degree violations, forbidden height-two adjacencies, or a blind word creating a cycle with a connected old blind component. For every remaining word w it checks a signed integer vector y satisfying y·column(w) ≥ 0 for **every** legal word and y·rhs < 0. Thus no nonnegative multiplicities can complete that core. The verifier uses no PSD projection, solver, division or floating point.

|Canonical minority pair|29-core assignments after joint sum and pair constraints|Remaining to price|Independently priced station columns|
|---|---:|---:|---:|
|9,9|102|90|169012|
|9,10|120|110|203909|
|9,12|192|0|0|
|10,10|144|122|222095|
|10,12|192|0|0|
|12,12|324|0|0|

Every one of the 322 remaining cores fails. Integer margins are at least 3, 2, 1 respectively in the three nonempty price files. Note that these are necessary core assignments, not 322 already existing graphs.

**Replay:** run `python3 -I verify.py` with Python 3.10+ and a C++17 compiler. It recompiles both programs in a fresh temporary directory, regenerates all six mother domains, verifies each ordered list against the digest attached to its integer coefficient table and checks all 595,016 exterior columns. A failed check exits nonzero. Only source code and exact certificates are stored.
