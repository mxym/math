# Eight blocks on an unmatched active tip require at least ten partners

Zhang, Yongxian

Take a station in a putative station-rank-38 SRG(99,14,1,2) on 22 ordinary 016 axes using twelve active tips. Suppose an active tip q has an inactive mate and **exactly eight** of these axes traverse the edge to q. Then q occurs together with at least ten different other tips in the through blocks. Equivalently, of its eleven possible active partners at most one is missed. This is a necessary condition on this load, not an exclusion of the load itself or of an entire rank.

## A covering problem

Use the [twelve-tip full-pair theorem](../2027-01-01-ordinary-twelve-22-requires-36/). The active tips include five complete mate pairs; the four tips of any one block contain no mate pair. No triple recurs. Each block has a private pair used by no other block, and five full pairs. There are at least 36 distinct full pairs, so the union of the pairs in the 22 blocks has size at least 36+22=58. We use only these necessary conditions.

Delete q from the eight blocks through it. Their eight triples have no repeated pair, hence cover 24 pairs among their ℓ partners. In particular ℓ≥8. We exclude ℓ=8,9. Among the eleven active tips other than q, five pairs are mates, and every one of the 24 covered pairs avoids the matching. Thus

    |U| = 55−5−24 = 26

pairs are free of the matching and have not been covered. The old blocks used exactly 24+ℓ pairs including those to q. None of the fourteen new blocks uses q, so they must cover at least 34−ℓ members of U. Consequently **at most ℓ−8** members of U may be omitted. Every new block needs at least one private pair in U. No old block may lose all of its possible private pairs.

## Complete enumeration

The maximum degree k of the old triple system is at least ⌈24/ℓ⌉=3 and at most ⌊(ℓ−1)/2⌋ because the pairs opposite a fixed partner are disjoint. Assign labels 0 through ℓ−1 to the partners. At a maximum-degree partner 0 normalize its k pairs to (1,2),(3,4),… . Insert triples not containing 0 in increasing order, disallowing previously used pairs. Check the union and maximum degree. Remove repetitions only by permuting the k pairs, their ends, and the unused labels of that star. This can keep several labeled copies of the same unrooted system.

One of the eleven tips left after dropping q has inactive mate. Choose that tip and generate all perfect matchings on the other ten avoiding the 24 pairs. The verifier reduces them by actual permutations preserving the selected system and by arbitrary permutations of the 11−ℓ labels outside its support. Every accepted permutation on the ℓ labels is checked on the complete triple system.

| ℓ | Rooted lists before reduction | Retained lists | Matched representatives | Recursion nodes | Surviving representatives |
|--:|--:|--:|--:|--:|--:|
| 8 | 8 | 1 | 4 | 801,587 | 0 |
| 9 | 3,708 + 3,208 | 65 | 5,614 | 3,266,933,171 | 0 |

For each representative form all four-sets avoiding mates and old triples and containing at least one pair in U. At most 120 can occur: initially there are 160 four-sets avoiding mates (80 with and 80 without the unmatched tip); each old triple extends to at least five such four-sets, and no four-set contains two old triples. Hence a 128-bit candidate mask suffices.

During extension maintain a possible-private set for every block. An old block can use its pairs inside the old triple, or, if a partner occurs only once in the old triples, the permanently private pair to q (recorded by a sentinel). A new block starts with the not-yet-covered pairs of U that it contains. Choosing a new block deletes its pairs from all previous possibilities. Reject an empty private set; if a set has just one member, every future block must miss that pair. Exclude any new block sharing a triple with a chosen one. In particular the test never assumes that every pair used just once has to be private.

Branch on an uncovered pair with fewest remaining choices. In a proposed completion either one indicated block is the first in the ordered list covering that pair, or the pair is omitted. In the former branch remove only earlier choices for the same pair and enforce the compatibility rules; in the latter remove all choices covering it and spend the omission. A pair with no choice necessarily spends the omission. The two domains have omission budgets 0 and 1. A completion still needing r blocks requires r different fresh private pairs and r candidate blocks each containing a fresh pair. At depth fourteen the uncovered count cannot exceed the remaining omission budget. These rules therefore test a relaxation of every actual star; no branch is truncated.

Run `python3 -IBu verify.py` beside `extend.cpp` with Python 3.10+ and a C++17 compiler supporting unsigned 128-bit integers. The two digests check the lists generated from scratch. The search uses no stored solutions, numerical estimates or external packages.
