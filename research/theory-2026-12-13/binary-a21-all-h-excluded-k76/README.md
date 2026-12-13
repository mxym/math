# No all-H code on the fifteen-clique contact graph

**Author:** Zhang, Yongxian

**Local theorem.** Suppose 36 even binary words of length 21 have minimum distance at least ten and each has a mate at distance eighteen (all H). Suppose there are more than 72 unordered marks (pairs at distance fourteen). Their contact graph (distance twelve) cannot be the disjoint union of nine isolated edges and six triangles. The proof of this theorem uses no removed pairs and no column-energy hypothesis.

**Consequence for 44 words.** Suppose a code of 44 even words of length 21 and minimum distance at least ten has exactly four unordered pairs at distance twenty. Delete their eight endpoints, leaving $Z$. If the number of unordered contacts in $Z$ is at most 27 and the number of unordered marks in $Z$ is greater than 72, then $Z$ cannot be all H. In particular **at column energy 76 with exactly four distance-twenty pairs, at least two words of $Z$ have no distance-eighteen mate**. This leaves the non-all-H case; it does not exclude 44 words or all codes with four distance-twenty pairs.

## 1. Forcing this graph in the remaining case

For the consequence only, assume all H. Use the following results:

* **One**, A common difference of repeated contact rows cannot occur in the all-H case, README SHA-256 f5c955893f57adb934041fc543ac00834003ebc69485f7ef64ffdd3b5faff911.
* **Two**, A plane of repeated contact differences is impossible in the all-H case, commit 39bf5dbdc100bd87c82ec7600c58649a4f111896, README SHA-256 6a6d9af276bb77dc2e3dbfe7e19e4c4a5dbf2eb3a661aadf5435b403ff1a6358.

Write $M=I+\operatorname{Adj}(G)$ over the binary field for the contact graph on $Z$, and let $d_0$ be the dimension spanned by the word differences between distinct words with equal rows of $M$. One gives $d_0=2$ or $3$, and Two excludes $2$. When $d_0=3$, there cannot be sixteen independent contact vertices, by One Section 1: their independent labels would have six-dimensional polar complement of negative signed sum, which cannot contain the totally singular space of three repeated-row label differences. Thus $\alpha(G)\le15$.

Turán applied to the complement gives at least $9\binom22+6\binom32=27$ edges. Equality is necessary; by its equality case the graph is **exactly** $9K_2+6K_3$. Hence it suffices to prove the local theorem. In particular no assumption about the weights of the seven nonzero elements of a three-space is necessary.

For the energy application use **Exactly four distance-20 pairs and column energy 76: at most 27 contacts**, README SHA-256 1b2247004f124cf7d53713a44266b86555ed8348b30886f628d197321158ca83. For sign rows with positive constant column adjoined let $U^\top U=44I+2P$, $K=\sum_{i<j}P_{ij}^2$. The mark count under all H is exactly 76 at $K=76$, as in the application paragraph of Two. Indeed the ordered sum of $\binom{D}{2}$ with $D=(d-10)/2$ off the diagonal equals $(1716+K)/4=448$. The deleted endpoints contribute 80 and the eighteen remaining H-pairs contribute 216. Their long mates preclude any distance-sixteen pair and any mark touching the deleted endpoints. This leaves 152 ordered marks. The count does not assume the exact contact graph. The number of words without an H-mate is even because H-pairs are disjoint.

## 2. Anchors

We now work just with the assumptions of the local theorem. The triangle bound (sum of distances at most 42) implies H-pairs form a matching and the only distances between distinct words are ten, twelve, fourteen and eighteen. Some H-pair has at least nine marks because the sum of mark degrees exceeds 144. At most ten marks can belong to a pair $x,x'$: they are all opposite to the signed half-sum $g=(x+x')/2$ on its agreement triple. Thus the squared norm of the sum of $s$ such sign rows is at least $3s^2$ and at most $s(s+20)$.

At ten there is equality, all ten marks have mutual distance ten, and their sum is $-10g$. With $D=(d-10)/2$ on distinct words, the ordinary products then give, for every exterior $z$,
$$
 5(D_{zx}+D_{zx'})+\sum_{\text{ten marks }v}D_{zv}=5 .
$$
The only odd defect available is one. Therefore every exterior vertex, including a possible H-mate of a mark, has a contact to these twelve vertices. This is impossible on fifteen components.

There must thus be an H-pair with exactly nine marks. These eleven vertices are contact-free. Indeed for the nine marks the squared norm of their sum off the triple equals $18-8\sum_{i<j}D_{ij}$; each of its eighteen coordinates is odd, so these nine words have mutual distance ten. Use the 303 normalized charts of **Four-pair boundary: the nine-mark test at contact threshold 22** Section 2, commit 98af8fd0fb0295458756c44fc9d9bd4b342e320c. This is just the chart geometry, independent of the old deletion, energy and contact budgets. The original design.cpp and pointed.cpp regenerate nine.txt. Read the first entry as a central 18-bit head. Attach tail 111 to this head and its 18-bit complement, giving anchor vertices 9 and 10. The nine other entries are the nine actual mark heads with tail 000, vertices 0 to 8. The heads occupy the low eighteen bits of the 21-bit masks. There is no auxiliary vertex in the search.

## 3. Four missing groups

Every contact component is a clique. The eleven anchors meet eleven **different** components, each requiring one or two further vertices. Call the components groups. In each of the four other groups select a contact edge. Its endpoints have no contact to any anchor. Every cross distance between distinct groups must be ten, fourteen or eighteen. Outside the anchors there are no further marks to either central vertex, since their nine marks are all present.

Program groups.cpp enumerates all even 21-bit masks:
* **C** consists of the words at clean distances to all anchors, namely ten to the two central vertices, and ten, fourteen or eighteen to the other nine.
* **tags[i]** consists of words with one contact to anchor $i$ and those same clean distances to all other anchors. Words with further contacts cannot qualify.

Make the list of contact edges inside C. Two edges are compatible if all four cross distances are ten, fourteen or eighteen. For each edge store the earlier compatible edges. In **choose**, take a last edge in the current list and intersect the earlier part with this neighbour list. Thus all four-edge cliques are covered in decreasing index order, with no assumption about which edge of a triangle is selected. The rank of the four binary edge differences is recorded **only for diagnostics**. No rank is rejected and this rank is not taken to be the rank of the complete graph's differences.

For each selection the base consists of eleven singletons and four edges. For an anchored group start with its tag list and require clean cross distances to all four edges. All eleven lists must be nonempty. A triangle at such a group requires two words in that list at distance twelve; at least two anchored groups must have this option since there are only four other groups. For each of those other groups, a third word must be in C, at twelve from both ends of that group's edge and at clean distances to the other three edges. In total there must be at least six triangle-eligible groups.

| Rank of the four selected differences | Four-edge selections | All eleven lists nonempty | Two or more anchored triangle options | At least six triangle options overall |
|---:|---:|---:|---:|---:|
|1|143,355|780|318|54|
|2|2,572,806|36|0|0|
|3 or 4|0|0|0|0|

The 2,716,161 selections are not asserted inequivalent. All 816 passing the first test are in CASES.txt as **block** lines: one-based chart, rank, four selected edges, number of eligible anchored groups, and total number of eligible groups when that test is reached. For the 54 passing all three local conditions, **options** lines record all fifteen lists, in the order of anchor indices followed by the four recorded edges. As a separate check, literal.cpp reads the selected nineteen words for each such case and re-enumerates every even 21-bit mask. To be an additional member of a particular group it must be in contact with **all and only** the group's base members, cleanly separated from all other groups, with no new mark or H-pair to either centre. This reproduces all 810 lists.

## 4. The 126 terminal witnesses

Choose six eligible groups to be the triangles. At an anchored group take one word of its list for an edge, or two at distance twelve for a triangle. At one of the other four groups take no word for an edge, or one word from its list for a triangle. The only additional condition tested by conflict.py is clean cross distance between newly chosen words of different groups.

There are 42 cases with six eligible groups and 12 with seven, hence $42+12\binom76=126$ choices. For every choice **there are two groups with no pair of compatible options at all**. CONFLICTS.txt gives both group indices and, for each pair of options, a conflicting pair of words and its actual distance. For example, in case 1 (chart 1) groups 0, 1, 4, 5, 8, 13 must be triangles. The first two groups respectively require $(1574950,1827742)$ and $(1616489,1786321)$. But 1574950 and 1616489 have distance eight. The first thirty charts include six surviving cases; the full list, not just this subset, is checked.

A second terminal check in groups.cpp tries group options successively in nondecreasing option count, keeping clean cross distances and requiring exactly six triangles. It reaches zero full assignments, before any final H-pair check. These two terminal checks share the group lists. No search for removed distance-twenty pairs is needed. This proves the local theorem.

## Independent verification

The original archive has SHA-256 `5eaaf485d9feb1b527cf317fcffea1e6ed8d4caee73c598e8139f16d633d2d77`. The full replay regenerated all 303 charts and the 810 literal lists. A separate constraint search independently checked all 126 final assignments of triangle groups and found no compatible choice. Run `python3 -B -S independent-csp.py /path/to/unpacked/CASES.txt` to repeat that check. Both logs are included.

The other parts of the energy-76 implication are [the contact bound](https://github.com/mxym/math/tree/f115d8e5f6bace1ecda89ba698d37afee76a559e/research/theory-2026-12-13/binary-a21-four-pair-k76-at-most-27-contacts), [the dimension-one argument](https://github.com/mxym/math/tree/efad6eb8c9af30d112c2afb75891c1c872e2dfde/research/theory-2026-12-13/binary-a21-all-h-one-repeated-difference), and [the dimension-two argument](https://github.com/mxym/math/tree/39bf5dbdc100bd87c82ec7600c58649a4f111896/research/theory-2026-12-13/binary-a21-all-h-two-repeated-differences).

## Replay

Run **sh replay.sh** in a clean directory with GNU C++20, Python 3.10+, assertions enabled, sha256sum and cmp. This regenerates the charts, the entire four-edge search and the terminal witnesses. **sh replay.sh last** instead uses the pinned CASES.txt, still regenerating the charts, the 810 literal lists and all conflict witnesses. Both modes are offline.
