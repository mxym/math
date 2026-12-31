# An ordinary opposite triple spends only an independent-shore 018

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), **no ordinary opposite triple is paid by a genuine 018 with an internal shore edge**. For each remaining 018 the different paid nonedges use disjoint, mutually nonadjacent endpoints. If the 018 has even one exterior station of height three, it pays at most three nonedges. In particular, on every palette,
~~~
P₃ ≤ 4N − 4E₁₈ − H₃.
~~~
Here N counts unoriented genuine 018 lines, E₁₈ is the sum of one shore's number of internal edges, and H₃ counts independent-shore lines which have an exterior height-three station (once per line). P₃ counts physical unordered nonedges supporting three opposite ordinary lines. We do not exclude four payments to an independent-shore 018 with no height-three site.

## Data on one source

Use the [opposite-pencil structure and matching](../2027-01-01-ordinary-opposite-triple-blind-matching/README.md). Fix the orientation of the paying 018 B with positive shore P and negative shore M, both of size nine. A paid pair (x,y) is a nonedge of blind vertices. Its three ordinary sources are positive at x and negative at y. Apart from the two roots, their supports are disjoint. For each source its private three P and three M points partition the two shores across the three sources. Its four neighbors of x and four neighbors of y in the ordinary core are exterior to B; together across the three sources these are exactly the twelve exclusive neighbors of each root.

The following small **rank-free**, two-root calculation uses only the [canonical ordinary C8 board](../2026-12-29-018-angle10-four-hit-stars/README.md). In one source let the three positive privates be the other positive sites not adjacent to y; define the three negative privates with x likewise. Count at each of the four neighbors of x how many positive privates it sees. Sorted, the counts are (1,1,1,2) or (1,1,2,2); the four neighbors of y have the same sorted counts on the negative privates. Delete any private that is adjacent to a tip seeing two such privates on its side. In the first case precisely one point per private shore remains, these two points being adjacent; in the second case no private remains. The verifier tries all 64 admissible ordered opposite roots, without isomorphism reduction.

## The real blind graph

For an exterior station t write h(t) for its number of neighbors on either shore (equal by the −4 eigen-equation). Blind means h=0. The first core count shows every exclusive neighbor of x or y has positive height. Thus the two endpoints have **identical open neighborhoods in the blind graph**; their common blind neighbors are among their two physical common neighbors.

For completeness write e for the number of internal edges on either shore, equal on both by summing the eigen-equation. The [blind-root estimate](../2026-12-28-no026-opposite-pencil-018-blind-roots/README.md) gives e=0 or 1. Put h=A1_P also on the two shores: there it is the same-shore degree on P and four plus the same-shore degree on M. For t outside the support, the total of h over N(t) is 18−h(t) by A²=12I−A+2J. The in-support part is at least 4h(t); hence h≤3. At a height-three site the exterior neighborhood has eight vertices and their total height is at most three. In particular it sees at least five blind vertices.

Write n_i for the exterior height-i populations and η=n₃. Summing h outside gives 90−4e. Count pairs in P by their common neighbors: 72−e in total, of which the B support contributes 54+8e. Thus
~~~
n₂+3η=18−9e,     n₀=9−5e−η.
~~~
The blind graph has **no four-cycle**, whether or not there is a payment. Indeed any four-cycle is induced (a diamond exceeds the adjacent-pair codegree). Every one of its vertices has at least two blind neighbors. At a blind x, the sum of h over its fourteen exterior neighbors is 18, so the sum of h−1 on its neighbors of height ≥2 is 4 plus its number of blind neighbors. The cycle therefore needs at least 24 weighted incidences. Each exterior point not on the cycle meets at most two cycle vertices; a double meeting must use a cycle edge, since each diagonal pair already has its two common neighbors. Each of the four edges is used at most once. The total weighted supply is consequently at most
~~~
(n₂+2η) + 4 + η = 22−9e.
~~~
This is impossible. Two different paid pairs are endpoint-disjoint by the cited matching theorem. An edge between them would force all four cross-edges by their identical blind neighborhoods, giving the forbidden cycle. In particular all endpoints paid by one B form an independent set.

## Excluding an internal shore edge

When e=1, mark the two incident points of each shore, four in total. Let b be a marked positive point. On N(b) the sum of A1_P is 12+18−1=29. Its one positive mate has value one; its five negative neighbors each have value at least four; its eight exterior neighbors all have height at least one since they meet b. Equality is forced in 1+5·4+8=29. Consequently **no marked positive is adjacent to any marked negative**, and all exterior neighbors of a marked positive have height one. By switching shores the same exterior restriction holds on the negative marked points.

In any of the three ordinary sources a private seeing a tip that meets two same-shore privates cannot be marked: this is an actual exterior tip of height at least two. By the 64-root calculation the only possibly marked privates in one source are either none or one per side with those two adjacent. As opposite marks are nonadjacent, each source accommodates at most **one** mark. Their private sets partition all of B's eighteen sites; three sources cannot account for four marked sites. This excludes every such payment, not just a repeated one.

## Independent shores and a height-three site

Suppose e=0. The matching gives at most floor((9−η)/2) payments. If η≥2 this is already at most three. If η=1 and there were four payments, the eight endpoints would exhaust the eight blind vertices. The height-three station sees at least five blind vertices and hence both endpoints of some paid pair. Each of the three groups of four x-exclusive tips has total height at least five by the C8 count. The weight 18 on N(x) therefore leaves at most three for the two common neighbors of x,y. One is the height-three point, so the other must be blind. But all blind points are among the eight mutually nonadjacent endpoints, a contradiction. This proves the asserted bank.

Run `python3 -IB verify.py`. It checks the complete ordinary-core root table and the integer counts without external inputs.
