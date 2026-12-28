# No three-edge 026 difference of two 016 fields, at any rank

Zhang, Yongxian

**Theorem.** In a putative strongly regular graph with parameters (99,14,1,2), let f and g be genuine 016s oriented so that f·g = 3. The 13 positive sites of f−g cannot span three edges. The same holds for the 13 negative sites. Consequently each shore spans **one or two** edges.

There is no rank assumption and there is no assumption about the presence of 018. The conclusion concerns 026s with this particular decomposition. A general 026 need not have such a decomposition.

Write T for the number of unoriented genuine 026s, E for the sum of e over those lines (one shore per line) and b₃ for the number of unordered pairs of ordinary 016 axes at absolute product three. By [016 Sidon](../2026-12-24-all-016-sidon/) the b₃ differences use distinct 026 lines. Their contributions to E lie in [1,2] and all other contributions in [0,4], giving

    b₃ ≤ E ≤ 4T − 2b₃.

The upper bound improves the previous 4T − b₃. The normalization here is the [one-shore convention](../2026-12-28-genuine026-original-edge-stock/).

## Reduction to ten joins

We use the following existing results.

* By the [angle-three theorem](../2026-12-27-allrank-016-angle-three-unit/), the supports meet at exactly three sites with agreeing signs, so the difference is a genuine signed-unit 026. Both shores have the same internal edge count e by summing the eigenvector equation on each. The cases [e = 0](../2026-12-25-all-rank-016-angle3-no-edgeless-026/) and [e = 4](../2026-12-25-all-rank-026-four-edge-split-cap/) are already impossible, and e ≤ 4.
* Suppose e = 3. By the [anchor census](../2026-12-25-all-rank-016-angle3-double-root/), after a simultaneous change of sign the common sites are two positive leaves and their common negative center. On each of the two [signed C8 decks](../2026-12-21-mixed-fano016-injects-018/) the marked triple is in one of six orbits 0, 1, 6, 14, 18, 20. In the fixed 16-site numbering the sole triple of internal leaf codegree one is orbit 14, with representative (0,3,13). All five other orbits have internal leaf codegree two.
* The [nonunit double-root exclusion](../2026-12-25-all-rank-016-angle3-e3-unit-root/) rules out two copies of orbit 14. Two copies of internal codegree two would put the second common neighbor in both supports, contrary to the intersection size. This leaves exactly one orbit 14. The other triple is (0,1,8), (0,1,10), (0,2,8), (0,5,10) or (0,5,13), respectively. We take both bijections of the leaves. Reordering the sources and relabeling the two local decks do not assume any automorphism of the graph.

In the joined numbering the leaves are 0,1 and the center is 2. The first support has positive sites 0,1,3,…,8 and negative sites 2,9,…,15. The other has positive sites 0,1,16,…,21 and negative sites 2,22,…,28. Generate the 29-site induced graphs by the [two-deck join](../2026-12-25-all-rank-016-angle3-no-edgeless-026/), with e = 3 and two edges on the common path. The fixed generator originally used (0,3,c) on its first deck. The driver generalizes its second index and the corresponding codegree test together.

The height of a first-deck private vertex on the second deck is the common number of its positive and negative contacts there. For each of the six private positives count its contacts with the **negative** shore of the second deck. These give 4−2 contacts with the shared center and e edges to the private negatives of the second deck, within the positive shore of the difference. For the seven private negatives count contacts with the **positive** shore of the second deck. These give 8−2 contacts with the two common leaves and e edges to the private positives of the second deck. The sum is (4−2)+e+(8−2)+e = 14. Interchanging decks gives the second height sum.

As in the cited join, all private neighborhoods have height at most two on the other deck. Check reciprocal edges, codegrees and the [independence and forest conditions](../2026-12-20-independent-height-two/). The eight exterior height-two sites of a signed deck use all eight same-shore deficiency pairs of each color, with a bijection between the colors. For each of the 1,820 locally allowed bijections the stocks of height-one masks follow by subtracting these uses from the opposite-color codegrees. Check that the private masks already used fit some bijection. Each further exterior mask must fit some remaining choice. The 70 exterior masks must supply all remaining degrees and common-neighbor counts. On each deck they must also supply the numbers of height-two and height-zero sites and the difference of their incidences at each vertex as in the cited join. These are necessary integer constraints. The first pass uses only interval propagation on them. All surviving 29-site graphs go to the next pass.

| Orbits | Leaf swap | Joined | After initial tests |
|---|---:|---:|---:|
| 0,14 | 0 | 34,290 | 6,076 |
| 0,14 | 1 | 35,514 | 6,442 |
| 1,14 | 0 | 11,470 | 1,346 |
| 1,14 | 1 | 13,117 | 1,693 |
| 6,14 | 0 | 19,146 | 3,059 |
| 6,14 | 1 | 20,215 | 4,283 |
| 14,18 | 0 | 24,009 | 3,681 |
| 14,18 | 1 | 22,831 | 3,983 |
| 14,20 | 0 | 18,305 | 3,175 |
| 14,20 | 1 | 16,976 | 2,792 |
| **Total** | | **215,873** | **36,530** |

These are enumeration counts. Distinct rows of the generated lists do not need to represent nonisomorphic graphs.

## Complete one of the two positive leaves

The second pass uses the [single-root extension method](../2026-12-28-rank38-pure-red-two-edge-complete/METHOD-single.md) with the following changes. Its real Gram argument works at every rank over the field of seven elements.

Choose either common positive r. It already has seven neighbors, four on each deck with only the center in common. Generate every outside mask by taking a pair of the 129 possible one-deck masks (empty, 64 opposite pairs, or one of eight deficiency pairs of each color together). Require them to agree on all three shared bits. In particular there is no inherited restriction excluding a mask just because it meets both of two designated sites. Apply the actual codegree checks.

Seven more vertices must complete the neighborhood of r. **Their masks are distinct.** A mask touching r must also touch a negative on each deck. The only possible two-site mask is r and the shared center. Those two sites are adjacent, so they have at most one common neighbor. A repeated mask of size at least three would give its two vertices at least three common neighbors.

Write B for a current induced board and set
```
G(i,i) = 14 − deg_B(i)
G(i,j) = 2 − B(i,j) − |N_B(i) ∩ N_B(j)|     (i ≠ j).
```
The seven masks containing r must sum to row r of G. Each chosen mask consumes one unit from every entry indexed by two of its sites, including diagonal entries. The recursion picks a deficient entry in row r and tries every subset of remaining eligible masks that fills it, rejecting overuse. This includes every possible unordered seven-set. The neighborhood of r is a matching since every neighbor has one common neighbor with r. Enumerate every matching on the new neighbors not already matched to an old neighbor, and check the resulting 36-site graph.

## Finish each 36-site graph

Every vertex outside the 36-site graph sees exactly two neighbors of r, forming a nonmatched pair. Each such pair has one common neighbor besides r. After accounting for the known vertices, exactly 63 pairs are missing that common neighbor. Each requires one vertex. Extend every allowed 29-site mask avoiding r by all subsets of the seven new bits bringing its number of contacts with the neighborhood to two. Group the surviving masks by the pair they fill.

For each remaining degree and codegree requirement, count the groups where every mask contributes and the groups where some mask contributes. They bound the requirement below and above. Equality forces the corresponding restrictions. For a branch still passing these tests choose a smallest group and try every one of its masks as an actual vertex. On every remaining mask try both possible adjacencies to it. Empty groups, failed quotas or a failed positive-semidefinite test give contradictions. An exhausted search budget fails the verifier with OPEN.

The Gram matrix tested is K = 27I + J − 9A. From the graph equation it is 63 times an orthogonal projection. The code checks principal matrices and their proposed one-point extensions. Floating arithmetic proposes witnesses. Rejection requires a negative quadratic form evaluated on an integer vector, or the [exact inverse and projection test](../2026-12-28-rank38-pure-red-two-edge-complete/METHOD-single.md) with its matrix identities checked over the integers. The same size bounds apply here. The 29+7 initial size is 36 and the recursion adds at most eight points. All 36,530 cases close with no use of a modular rank bound. The [recorded run](replay.txt) checked 844,000 neighborhood completions and tried 761,623 further extensions.

## Reproduction

Run `python3 -IB verify.py -j 3` here with Python 3.10 or later and a C++17 compiler with signed 128-bit integers. Omit `-j 3` for a serial run. The script verifies the SHA-256 digests of both earlier sources in the repository and makes the indicated substitutions in a temporary directory. It checks the enumeration counts, the hash of the concatenated 29-site boards and a complete successful check of every board. The four numerical output columns count joined boards, tested boards, completed root neighborhoods on the chosen side, and individual further extensions tried. The last number can depend on the order and the available exact witnesses.

Each row of `roots.txt` is a group identifier and a base64 string. Bit k in little-endian order selects positive leaf 0 or 1 for board k, starting with k = 0. These bits only choose the proof order. The checker independently constructs and exhausts the full neighborhood list at the selected leaf. It reads no precomputed contradiction flags.
