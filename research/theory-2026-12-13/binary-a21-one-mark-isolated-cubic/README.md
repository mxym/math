# A one-mark isolated cubic with three four-mark neighbours

Let a set of 44 even binary words of length 21 with minimum distance at least ten have exactly four unordered pairs at distance twenty. Remove their eight endpoints $Y$ to obtain $Z$. Within $Z$ call distances twelve, fourteen, sixteen, eighteen contacts, marks, arms, H-pairs. Write $q_v,p_v$ for contact and mark counts at $v$. Degree and neighbour refer to arms. A cubic has degree three, a K-row degree two. A TT4 is a K-row with four marks and both neighbours cubic. For a cubic $u$ put $l_u$ equal to its number of neighbours of smaller degree; it is saturated if $p_u=l_u$.

**Local theorem.** The following configuration is impossible.

* A cubic $C$ has one mark and at most three contacts. Its three neighbours $o,l,r$ are TT4 with at most one contact each.
* The other neighbours of $o,l,r$ are $B,v,w$ respectively. The cubic $B$ is saturated, and both its neighbours other than $o$ are cubics or K-rows.

The degrees of $v,w$ are essential; neither is assumed saturated. There is no hypothesis on either energy or on the total contact count in this theorem.

**Application.** In the last profile of 382b022fe84438ca5c4f629f1bc367090321a2de, Section 4, the only possibility now has exactly two isolated cubics, **both with two marks**. This is a restriction, not an exclusion of that profile or an improvement of the overall code-size bound.

Run **sh replay.sh short** to regenerate the eleven-row charts, check the full twenty-interval ledger, recover both pilot subsets and independently verify all 1,079 dense residual pools by scanning the literal 21-bit domain. Run **sh replay.sh** from a clean copy to include a new search through all charts and byte comparison of all logs and pools. Python 3.10+, GNU C++20, sha256sum, cmp; assertions enabled. The new chart search took about 141 CPU seconds in the original environment. The optional argument 235 of run.py on the original run was a cumulative CPU stop limit, not a search parameter; the rerun has no time limit. At the first completed code the program writes the dense record and exits nonzero. The earlier theorems used in Section 4 are not rerun.

## 1. Eleven-row entry

This is the TT4 geometry of 8e0ee9b, Sections 2–3, f1a0326, Section 1, and 7eef29a, Section 3 (the last archive SHA-256 c9c1d5169c0eb74d5343d19ebca5745ad1dece8fdded3798c6f5eb07cf627a8b). Here are the coverage details.

Any triangle has perimeter at most 42. Thus an H-pair cannot touch an arm. At any row the agreement five-sets of its arm neighbours are disjoint, since their symmetric differences have size at least ten, and siblings have distance ten. There is no arm triangle. In an arm square the four sign vectors sum to zero by squared norm, since both diagonals have distance ten. Each exterior row then has sum one of the four quantities $(d-10)/2$, so an arm square cannot contain a cubic. In an arm pentagon each coordinate has an odd number of agreements with no two consecutive, hence exactly one, contradicting 25 agreements in 21 coordinates.

Translate $o$ to zero and put the disjoint five-sets of agreement with the two children first and second. Use the eleven anchors: $o$, its children, their two further neighbours apiece, then all four marks of $o$. In isolate.cpp these are a[0], a[1..2], a[3..6], a[7..10]. Try both choices h=1,2 for $C$; its children $l,r$ have indices $2h+1,2h+2$.

Each mark of $o$ has a seven-set of zeros intersecting either five-block in at most one place and any other such seven-set in at most two. Each grandchild has support its branch's five-block and five more positions, by distances ten to $o$ and sixteen to the child. Of these extra positions at least two must be in the opposite block. Each grandchild support meets every seven-set in at least three positions. Within a branch the two extra five-sets are disjoint by the sibling distance; between branches impose minimum distance.

The old gen.py takes each successive seven-set by counts in cells of equal incidence under earlier sets, choosing initial positions in each. It sorts patterns within blocks over permutations of the sets. After choosing grandchildren, reduce.cpp identifies only actual equal column multisets after exchanging branches with descendants, exchanging siblings and permuting marks. No contact count or side designation enters the reduction. With parameter 4 we regenerate 421,150 lists then 18,986 charts, with the two hashes in CHARTS. Outside the eleven a word of $Z$ has weight ten or twelve (arms and marks of $o$ exhausted), distance ten through fourteen to the children (arms exhausted), ten through sixteen to the grandchildren (all have arms), ten through eighteen to the four marks.

## 2. Two extensions

Translate locally to a cubic child $D=0$, with three disjoint agreement blocks for $o$ and the two grandchildren. A further arm neighbour of a grandchild, called a descendant, has support the grandchild's block plus five additional places by the sibling distance and its arm. The other two blocks each contain at least two of the five places: the respective distance is $6+2b$ for intersection size $b$. Thus $b$ is two or three, giving distance ten or twelve to the other two neighbours of $D$.

On the $B$ side use the following **five** extra rows: all marks of $B$ and all descendants via its two grandchildren. When both grandchildren are cubic this means one mark and four descendants (I, side); for one cubic and one K-row it means two marks and three descendants (II, mixed, trying both orientations); for two K-rows it means three marks and two descendants (III, type3).

To justify the distance tests, each mark has a seven-set of agreement meeting each block at most once. If a grandchild is cubic its two descendants each have support meeting this seven-set at least three times. Their disjoint extra five-sets must supply at least four incidences together. At most two are available from the other blocks and at most one per extra five-set from the remaining six positions. Equality forces one agreement in each block, each extra set meeting each other block twice and each support meeting the seven-set exactly three times. Thus a descendant via a cubic grandchild has distance ten to the other two neighbours of $B$ and to every mark of $B$. When there are at least two marks, their seven-sets each use at least four of the remaining six positions. Since they meet in at most two, each uses exactly four and meets each block once; the marks have mutual distance ten. Thus in all three types marks have distance ten to all three neighbours of $B$. No cubic-descendant conclusion is imposed on a descendant via a K-row.

On the $C$ side take $v,w$ and the unique mark $z$ of $C$. By the descendant calculation $v$ has distance ten to $C$, sixteen to $l$ and ten or twelve to $r,o$; likewise $w$ with $l,r$ exchanged. By the triangle bound $z$ has distances ten or twelve to $o,l,r$.

These additions are outside the eleven. Their distances to $o$ exclude its marks, children and itself; distances to their own child exclude that child's grandchildren. An opposite grandchild cannot equal a descendant by the pentagon obstruction. Nor can it equal a mark of the child: from the opposite child that child is a descendant via $o$ and has distance ten or twelve to both grandchildren there. Within one side descendants through different grandchildren are distinct by the square obstruction. Marks and descendants are distinguished by distance to their child. Across the sides equality is allowed.

The routine choose checks the contact caps of $o,l,r,C$ and their mark caps $4,4,4,1$. If a cap is reached by the anchors, the initial filtering of each side already forbids additional contacts there. Additional $C$-side words not in the $B$ list cannot be marks of $B$ or arms at the $B$ grandchildren: all have already been taken. In the early pairwise contact checks the three $C$-side additions are distinct; in the final caps the **union** of the two lists is counted once. Some minimum-distance checks may allow an extra distance twenty within the chosen lists; that can only enlarge the search.

## 3. Actual removed pairs, residual quota and completion

Every endpoint of $Y$ is at distance ten or twelve from every row not in its own twenty-pair, by the triangle bound. Each pair has a weight-ten endpoint $x$ since the two weights sum to at most 22. Enumerate all such $x$ fitting the anchors. The mate complements $x$ except at one retained position, which must be a disagreement with each anchor at distance twelve. Either choice of agreement or disagreement works at distance ten. The test on the mate accepts it if its weight differs from ten **or** the mate is larger, keeping all ten/twelve possibilities and one ordering for ten/ten. The four retained positions need not differ.

Use cached bit sets to keep pairs fitting both added lists. Take every four distinct pairs with all six interpair comparisons passing (each checks the four endpoint distances). Up to 64 candidates the adjacency mask points to earlier indices, and successive intersections list the same descending four-tuples as the nested loops used above 64.

For a record with $s$ overlaps between the two lists, there are $5+3-s$ distinct additions to the eleven, hence a further
$$
 36-11-(5+3-s)=17+s
$$
rows required. Seventeen is the no-overlap threshold, not the observed minimum among the dense cases. A remaining row in the original outside pool must now have distance at most twelve to both children (arms and marks exhausted), at most fourteen to all grandchildren (arms exhausted), ten through eighteen to the added rows and ten or twelve to $Y$. Call this the residual pool.

The cubic $v,w$ each need at least three arms and $l,r$ each need at least four marks in the union of the anchors, distinct additions and residual pool. The program first checks these individually without requiring disjoint witnesses or compatibility in the residual pool. It uses lists of geometric arms and marks before applying the selected rows and $Y$ tests, then applies those tests to each possible witness. If all four quotas pass, form the whole residual pool. For pools with size at least $17+s$ (dense records), tail chooses a last word, restricting to earlier words at distances ten through eighteen, recursively testing the required size.

The interval logs count 14,307,864 / 322,181 / 16 saturated-side lists of types I / II / III generated after the anchor contact screens. They are search records, not equivalence class counts.

| Stage | Records |
|---|---:|
| Joined extensions (both lists) | 96,348,429 |
| At least four candidate twenty-pairs | 71,000,482 |
| Actual four-pair selections | 23,549,644 |
| Both cubic arm quotas | 554,043 |
| Both K-row mark quotas also | 1,160 |
| Dense | 1,079 |
| Completions | 0 |

The independent checker literal.cpp reconstructs every dense residual pool from all $2^{21}$ words without the candidate indices or adjacency of isolate.cpp. It verifies the selected distances, quotas and complete ordered pools. All 1,079 partial codes have no additional distance twenty; one needs 18 more rows (chart 11477 mode 21), all others 19. Every pool has a proper greedy colouring using at most **eight** colours, with adjacency for distance ten through eighteen. This gives a second terminal obstruction, not a second construction of the 18,986 charts. Mode $10h+i$ indicates child $h$ designated as $C$ and saturated type $i=1,2,3$. FULLCHECK lists chart (one-based), mode, need, pool size, no-extra-twenty flag, the selected:available counts for arms at $v,w$ and marks at $l,r$, then colour count. Chart 11801 mode 11 includes an example with pool 28, counts 2:1, 2:1, 0:4, 0:4 and seven colours.

The author directory records every actual run by consecutive intervals: nineteen groups of 950 and a final group of 936. Logs include inclusive indices, source/input SHA-256, stage counters and exit status; dense records use within-interval indices followed by mode, the two list lengths, the lists, eight $Y$ words in pairs, need, pool size and pool. The audit also recovers the disjoint 190- and 400-chart pilot subsets byte for byte. PILOT.md is a historical pre-search note; its narrower application is superseded below.

## 4. Application to the two-unit profile

Use 382b022fe84438ca5c4f629f1bc367090321a2de Sections 1 and 4. Suppose there are at most 25 unordered contacts in $Z$, 14 H-endpoints, and the other 22 rows consist of 12 cubics $T$ and ten K-rows. In ordinary sign coordinates $a=\frac12\sum_Z u$ has squared norm two. The cited result gives exactly 25 contacts; $T$ induces a forest with either three components, one of them an isolate, or four components, one or two of them isolates.

Recall the notation $A,x,B_0$ for the total mark degrees of H-endpoints, cubics, K-rows respectively. Put $\Delta=63-A\ge0$, $L=\sum_T l_u$, $r_0=L-x$, and $I$ the isolate count. Then $x+B_0=51+\Delta$, $I\ge1+\Delta$. The incidence weight at each cubic $u$ along a K-row edge is zero if $p_u=l_u$, one if $p_u=l_u-1$ and $l_u\ge2$, and two otherwise. Every TT4 spends at least two units on its two endpoints and no K-row has more than four marks. Put $N$ equal to the number of TT4. Since there are at least $L-10$ K-rows with two cubic neighbours,
$$
 51+\Delta-x=B_0\le 40-(L-10)+N,\qquad N\ge r_0+1+\Delta.
$$
Write $I_1,I_2$ for counts of isolates with respectively one and two marks. If $R$ denotes the sum of all incidence weights, the same vertexwise count gives $R\le 2r_0+2I_1+I_2$ (only these two types have positive excess). Thus
$$
 0\le R-2N\le2I_1+I_2-2-2\Delta.
$$
All waste on the left is accounted for by charging each non-TT4 its full incident weight from cubics, and each TT4 the sum of its two weights minus two. Both charges are nonnegative.

Suppose $I_1>0$. Each one-mark isolate contributes weight two at each of its three K-neighbours. If $I_1=1$ the total waste is at most one, so all three are TT4. If $I_1=2$ the total waste is at most two, so again **some** one-mark isolate has all three neighbours TT4: a non-TT4 at each would cost at least four even if it were the same K-row, since both incidences are charged in full. At the chosen isolate $C$, a TT4's waste equals the weight of its opposite cubic. The three wastes sum to at most two, so at least one opposite cubic $B$ is saturated.

Finally every four-mark K-row $u$ satisfies $u\cdot a=-2q_u$, hence $q_u\le1$. For $C$ the product is $6-2q_C$. If $q_C=4$ it has negative signs relative to $a$ on both active unit positions. Each of its three K-neighbours has product nonpositive and so agrees with $C$ on at least one of those positions, contradicting disjoint arm agreement sets. Thus $q_C\le3$. These are all the local hypotheses, a contradiction.

It follows that $I_1=0$, hence $I_2=2$ and $\Delta=0$ by the same inequality. The forest has four components, $L=20$, all ten K-rows have two cubic neighbours, and all seven H-pairs have nine marks. The two-isolate case with two marks each is **not** excluded here.

## Archived verifier

```
printf '%s  %s\n' c2cda1c587263d7678dfb6b4afa55bee1b1336466add507f2abd03d3db1e3731 binary-a21-one-mark-isolated-cubic-20261213.zip | sha256sum -c
unzip binary-a21-one-mark-isolated-cubic-20261213.zip -d a21-one-mark-replay
cd a21-one-mark-replay
sha256sum -c SHA256SUMS
sh replay.sh
```
