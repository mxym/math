# An angle-three difference of genuine 016s must have two edges per shore

Zhang, Yongxian

**Theorem.** In any SRG(99,14,1,2) take two genuine 016 fields f and g with f·g = 3. On each of the two 13-point shores of the signed field f−g the number e of induced edges is exactly two. The new exclusion below is e = 1. No rank, symmetry or 018 hypothesis is used.

The [angle-three result](../2026-12-27-allrank-016-angle-three-unit/) makes f−g a genuine 026. The supports of f and g intersect only in three agreements. The two edge counts agree by summing the eigenvector equation over each shore. Earlier work gives e ≤ 4 and excludes [zero](../2026-12-25-all-rank-016-angle3-no-edgeless-026/), [four](../2026-12-25-all-rank-026-four-edge-split-cap/) and [three](../2026-12-28-all-rank-016-angle3-no-three-edge-026/).

## Consequences for all genuine 026 axes

Let T count unoriented genuine 026s, E sum e for **one** shore of each axis, and W sum the numbers of internal wedges over **both** shores. Let b₃ count unordered pairs of ordinary 016 axes at absolute product three. Their differences are distinct projective axes by the [Sidon theorem](../2026-12-24-all-016-sidon/). Thus

    2b₃ ≤ E ≤ 4T − 2b₃,
    W ≤ 2E − 2b₃,
    W + 5E ≤ 21T − 9b₃.

Indeed the per-axis wedge count w is at most 2 binom(e,2) by counting unordered pairs of edges, and at most 21−5e by the [physical moments](../2026-12-28-genuine026-wedge-payment-stock/). Taking the smaller gives 0,0,2,6,1 at e = 0,1,2,3,4. Hence w ≤ 2e always, with a saving of two at e = 2, and w + 5e ≤ 12 at e = 2. In the original rank-38 chart W is the bad-337 count H. Arbitrary 026s need not split as differences here.

## Join enumeration

By the [double-root argument](../2026-12-25-all-rank-016-angle3-double-root/), after reversing both signs if needed the common sites are two positives and a negative. The number d of edges between them is one or two. On each individual [016 deck](../2026-12-21-mixed-fano016-injects-018/) enumerate the 22 orbits of such triples under side-preserving automorphisms. For a triple p let a(p) be the number of common neighbors of its positive pair inside its deck. For p and q of equal d require

    a(p) + a(q) − [d = 2] ≤ 2.

Only the common negative could have been counted twice. Exchange the two sources to take an unordered pair of orbits. At d = 1 match the two incident positives. At d = 2 try both identifications. This uses no graph automorphism. The labels on the union are as in the [three-edge check](../2026-12-28-all-rank-016-angle3-no-three-edge-026/), with common sites 0,1 positive and 2 negative. Site 0 is always adjacent to site 2.

An exterior vertex of a deck has height h if it sees h vertices on each shore. Heights are 0,1,2. On the 13 private vertices of one deck sum the heights on the other. For each positive private vertex count its contacts with the opposite negative shore, and for each negative one count its contacts with the opposite positive shore. The shared sites contribute 12−2d by degree four on the signed deck. The two private cross counts are exactly the two internal edge counts of f−g. Therefore the height sum on either side is 12−2d+2e.

Run the [two-deck join](../2026-12-25-all-rank-016-angle3-no-edgeless-026/) with e = 1. The generator tries all balanced masks agreeing on the common sites and enforces reciprocity, the height sums, common-neighbor bounds and independence of the [height-two vertices](../2026-12-20-independent-height-two/). A domain of length 64 uses all bits of a 64-bit word. The first screen also uses the [forest on height-zero vertices](../../unpublished-neighbor-sieve/n16-zero-star-forest.md), compatible height-two bijections, and the degree, common-neighbor and height quotas for the other 70 vertices from the cited join.

| d | Labeled joins | Boards before outer tests | Boards requiring completion |
|---:|---:|---:|---:|
| 1 | 21 | 731,588 | 295,737 |
| 2 | 12 | 795,306 | 468,736 |
| Total | 33 | 1,526,894 | 764,473 |

## Completing a neighborhood

On a current induced graph B, the entries still needed from vertices outside B are

    G(i,i) = 14 − deg_B(i),
    G(i,j) = 2 − B(i,j) − |N_B(i) ∩ N_B(j)|     for i ≠ j.

A vertex contributes one to every entry indexed by two of its contacts, including the diagonal. For each deck the eight height-two vertices pair off eight deficient positive pairs with eight deficient negative pairs. Enumerating the 8! bijections and imposing internal common-neighbor bounds leaves 1,820 possibilities. Each fixes the number of remaining occurrences for each height-one contact pair. The checker keeps a bit set of compatible bijections per deck and intersects it as uses accumulate. A proposed exterior vertex must satisfy these supplies on each deck and the full common-neighbor tests on B. It cannot meet another height-two vertex on a deck where it is itself high.

Choose site 0, or choose site 2 at d = 1 and site 1 at d = 2. Each available root r has seven known neighbors. Enumerate the seven additional neighbors by their 29-site masks. Each mask containing r has at least two contacts by balance on both decks. **A two-site mask on a nonedge can occur twice.** In particular at d = 1 and r = 2 the mask {1,2} is allowed two slots. On an edge only one slot is possible. Masks of size at least three cannot repeat, since the two new vertices would have at least three common neighbors.

At a deficient entry of row r of G try every subset of available slots that fills the deficiency. Subtract all contributions and recurse, rejecting excess. Identical slots are interchangeable, so the emitted subsets use the earlier slot first. Enumerate every matching on the new neighbors still missing their mate within the neighborhood, then recheck all common-neighbor bounds. This covers every completion at the chosen root. Which root to use affects the cost of the proof only.

## The remaining 63 points

The neighborhood of r is seven disjoint edges. Every vertex still missing sees precisely two members of it, a nonmatched pair. Each such pair has exactly one common neighbor besides r. Once known vertices are subtracted exactly 63 pairs still need one vertex each. Try every allowed 29-site mask avoiding r and every subset of new neighbors producing its two contacts. Apply the upper bounds from G, height-two independence and the remaining bijection supplies. Group the masks by the pair filled. For each degree or common-neighbor quota the number of groups forced to contribute and the number able to contribute bound it below and above. Equality forces the corresponding choices.

As in the three-edge proof, use positive semidefiniteness of K = 27I + J − 9A, which equals 63 times the orthogonal projector onto the −4 space. An early test projects the seven new neighbors against the 29 old ones. Floating point proposes a direction only. The actual rejection needs an integer vector z with zᵀKz < 0 on the induced 36 points. At |zᵢ| ≤ 1,000,001 the absolute sum is bounded by

    (27·36 + 36² + 18·630) · 1,000,001² < 2⁶³.

For the main spectral test use the [checked integer inverse or negative witness](../2026-12-28-rank38-pure-red-two-edge-complete/METHOD-single.md). Recurse on a smallest remaining group, trying every vertex mask and both possible adjacencies to it for all remaining masks. An empty group, an impossible quota or a negative quadratic form closes a branch. The depth limit is eight further vertices. Hitting this or the node budget without closing a branch fails the run with OPEN.

The [complete run](replay.txt) tested 71,695,276 root-neighborhood completions and 2,091,301 further one-point extensions. No board stayed open.

## Reproduction

Run `python3 -IB verify.py -j 3` here with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers. The script checks the hashes of the earlier programs it uses. It creates sources and enumerations in a temporary directory. In [groups.txt](groups.txt) the key is e, the two triple indices and the swap bit, separated by hyphens. The next entries record the first two board counts and the SHA-256 digest of the complete list after outer tests. All 33 groups are regenerated, including the orbit list itself.

The default root has fewer neighborhood completions before spectral testing, with ties going to site 0. The one-based indices in [choices.txt](choices.txt) switch to the other root. No hint can remove a board or a neighborhood. The four numeric columns in [replay.txt](replay.txt) give the two board counts, neighborhood completions at the selected roots and additional one-point extensions tried. Parallel row order and the final column may vary. A run with `--only KEY` is explicitly marked PARTIAL.
