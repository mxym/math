# A ninth axis on an unmatched tip cannot use just nine partners

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station 7-rank 38 suppose the station p lies on 22 ordinary 016 axes using twelve active tips. Let q be an active tip whose mate in the fourteen-neighbour graph is inactive. If nine of the axes use q, **their triples away from q cannot use exactly nine different tips**. This paper treats the nine-partner case alone. It does not require a bound on the rank of the nine-row Gram.

In fact nine is a lower bound: the nine triples have 27 distinct pairs, so would need at least eight tips. On eight tips each point would belong to at most three triples, insufficient for 27 incidences. Thus a nine-occupant unmatched edge would have to use ten or eleven partners.

## Reduction to small sets

Use the [twelve-tip 22-axis theorem](../2027-01-01-ordinary-twelve-22-requires-36/). Among the twelve active tips there are five mate pairs, and s≥36 full pairs. Each of the 22 blocks is a four-set of pairwise nonmate tips; it has five full pairs and one private pair not used by any other block. No triple is repeated. Thus at least s+22≥58 distinct pairs are covered. These necessary rules suffice for the computation below. No extension is required to satisfy realizability as signed fields.

Take the [edge-load upper bound of nine](../2027-01-02-ordinary-twelve-active-edge-cap-nine/), so that the other thirteen blocks avoid q. Index the nine partners by 0 to 8, and the other two active labels by 9 and 10. The nine old triples on the partners form a linear triple system. The maximum degree k is three or four. Put a maximum-degree point at 0, standardizing its k disjoint pairs as 12, 34, and so on. Insert all the other triples on labels 1 through 8 in increasing order, never reusing a pair, and require all nine labels used and the specified maximum degree. This gives 176 rooted lists for k=3 and 2,368 for k=4. Removing images by the permutations preserving the chosen star leaves fourteen rooted lists in total. We do not need inequivalence after forgetting the root.

The five mate pairs are all among 0 through 10. Try each possible unmatched point there and every matching avoiding all 27 old pairs. Reduce only by permutations preserving the old triple system and the possible interchange of 9 and 10. The driver verifies every accepted permutation on the whole list of triples. A total of 197 matched lists remain.

## An extension search without guessing full labels

The old blocks cover exactly 36 pairs, nine to q and 27 among its partners. The possible pairs among the eleven other active tips, excluding the five mates and the 27 old pairs, form a set U of size 23. The thirteen new blocks must together cover **at least 22** members of U. Each new block must have at least one private pair in U.

Make all four-sets among the eleven points that avoid mates, avoid containing an old triple and meet U. Delete any two choices occurring together if they would share a triple, by removing the second from the candidate set when the first is chosen. At every stage keep a set of possible private pairs for each current block:
* For an old block, retain the pairs of its triple. If it contains a partner of old degree one, its pair from that partner to q can never occur again; use a permanently available sentinel instead.
* For a new block, start with its as-yet uncovered pairs in U. Whenever a block is chosen remove its pairs from the private sets of earlier blocks. A set must never become empty. If only one option remains, delete every future block touching that option.

For the search order, pick an uncovered pair of U with fewest available blocks. Branch on the first available block covering it in the proposed completion, discarding earlier choices **on that pair only**. Also allow the pair to be missed, deleting all blocks covering it, provided the single omission has not been spent. A pair with no remaining choice is necessarily missed. The number of available blocks with some fresh pair, and the number of remaining fresh pairs, must each be at least the number of blocks still needed. These tests cannot discard an actual extension. At depth thirteen accept if the omission budget suffices. In particular the argument never treats all single-use pairs as private.

The complete search ends with **no extension**, after 41,911,873 recursion nodes. This proves the stated nine-partner obstruction.

## Reproduction

Run `python3 -IBu verify.py` beside `extend.cpp` with Python 3.10+ and a C++17 compiler supporting unsigned 128-bit integers. No external data are needed. The digest checks the ordering of the regenerated matched lists, not an input catalogue. All computations use integers; there is no node cutoff or solver feasibility assumption.
