# The two possible profiles at an edge with seventeen ordinary axes

Zhang, Yongxian

Assume a station-rank-38 Conway candidate, with no palette restrictions. Every physical edge has at most **17** through ordinary 016 axes. If equality holds, **all 72 remote sites are used**, 64 twice oppositely and eight once. The twelve private squares through the edge have the following necessary occupancy profiles:

* **A:** three fives and nine fours. One of the seventeen axes is singled out; the other sixteen are one balanced component.
* **B:** four fives, seven fours and one three. The edge produces a genuine 020 with an internal edge on each shore, distinct from the four fivefold-square owners.

If a and b count actual physical edges of types A and B, and n₅ counts the physical fivefold ordinary squares, then

    7a + 8b ≤ 6 n₅ ≤ 6 L20,

where L20 counts unoriented genuine 020 axes. The theorem does not assert that either profile is realizable.

## Private and remote positions

Use the [through-edge kernel](../2027-01-01-ordinary-six-through-unused-123/), the [individual remote capacity](../2027-01-01-ordinary-far-slot-budget/) and the [unique balanced component](../2027-01-01-ordinary-unique-balanced-component/). Orient through axes positive at p and negative at q on a fixed edge pq. Let U be their sum and L=d_p−d_q for station columns d_x=(3I−Adj)e_x. Each axis uses four positive and four negative sites on the 72 sites remote from both endpoints. Each remote site occurs at most twice, and then with opposite signs. Thus the number of axes is at most eighteen, and at eighteen they are balanced. A balanced sum must have cardinality divisible by four, so eighteen is impossible.

Now assume seventeen axes and put Z=U−4L. This is an integral neutral −4 field, with values +1 at p, −1 at q, zero at their unique common neighbour. There are 68 remote incidences of each sign. Let t be the number of remote positive singles; there are also t negative singles, so 68+t sites are used and t≤4.

The private neighbours of p and q (excluding each other and their common neighbour) form two banks of twelve tips each. Each bank has a perfect matching internally. Across them there is a unique matching, by the common-neighbour rule. Label the banks Aᵢ and Bᵢ, with Aᵢ adjacent to Bᵢ. Let m(i) denote the mate index **within** the A bank. The common triangle point sees none of these private tips.

Let cᵢ and dᵢ count uses of Aᵢ and Bᵢ. Each bank has total 51. If either count is at least two the corresponding square is forced by the same-shore rule, and the counts are equal: two axes agreeing on Aᵢ and q must share both p and Bᵢ as well, and conversely. All counts are at most five by the [ordinary square bound](../2026-12-31-ordinary-fivefold-square-all-dark/). On the banks Z has values −(cᵢ−4), dᵢ−4. Let Rᵢ be the sum of the Z values of the remote neighbours of Aᵢ. The eigenfield equation gives

    Rᵢ = 4(cᵢ−4) − 1 + (c_m(i)−4) − (dᵢ−4).

If cᵢ≤1 this is at most −8, and if cᵢ=2 it is at most −6. Both contradict |Rᵢ|≤t. Hence **cᵢ=dᵢ≥3** for all i. In particular every axis uses three full core squares through pq. Write yᵢ=cᵢ−4 in {−1,0,1}, with sum three. Then

    Rᵢ = 3yᵢ−1+y_m(i),       ||Z||² = 2+2 Σ yᵢ² + 2t.

## Eliminating the other profiles

Two different A tips have at most one common remote neighbour, since p is already common to both. Two negative deviations would each need at least three of the t negative singles, requiring at least five between them. So at most one deviation is negative.

If there is none, there are three positive deviations and ||Z||²=8+2t. The neutral minimum is fourteen. At fourteen Z is a Fano axis, so the [mixed product bound four](../2027-01-01-ordinary-edge-class-inventory/) gives Z·U≤68. But Z·U=||Z||²+4 Z·L=14+56=70. Therefore t=4, and Z is an ordinary 016 through pq. It is already in the complete through family, and removing it leaves a balanced sixteen-set. The unique-component theorem forces one component of size sixteen, not two of size eight.

With one negative deviation there are four positive ones. The negative deviation must be paired to a positive one in the A bank. Otherwise its remote sum is −4 and that of its zero mate is −2, again requiring at least five negative singles. Let j count pairs of two positive deviations in the A bank. The total of the positive Rᵢ is 7+2j: the positive deviation matched to the negative contributes one, the others two each plus one extra if matched to each other. Each remote positive single sees at most two A tips by its codegree with p. Thus 7+2j≤2t≤8, forcing j=0 and t=4. This argument applies in both banks. Now Z is signed-unit with norm twenty. The tip of occupancy three gives an internal positive edge with p and an internal negative edge with q. Each fivefold square gives a different [genuine 020 blind to that square](../2027-01-01-ordinary-fivefold-owner-unique/), and none of these is Z, which is nonzero at p and q.

## Charging across actual edges

Call an ordinary core edge eligible if it lies in three squares of that core. The [ordinary core counts](../2027-01-01-ordinary-unique-balanced-component/) show that any square has two or three eligible edges and every eligible edge is on at least one square with only two eligible edges. A fivefold square S can meet at most three edges carrying seventeen axes: such an edge must be eligible on every one of the five occupants. In type A, the axis Z picked out above uses precisely the three positions with occupancy five. Hence at least one of the three corresponding squares can meet at most **two** seventeen-edges, by looking at Z alone.

Let w be the number of fivefold squares meeting at most two seventeen-edges. Then a≤2w. Counting all incidences gives 3a+4b≤3n₅−w, proving the claimed inequality. This charge counts actual edges on a square, not arbitrary contributions of a 020 at unrelated sites.

Run `python3 -IB verify.py` with the standard library to rebuild the mate-multiset test and check the local square counts. The arithmetic test uses only one bank and the necessary conditions above; its two surviving profiles are not completed graphs.

