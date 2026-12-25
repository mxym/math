# An actual 022 in the exclusive wings determines at most one physical four-cycle

Zhang, Yongxian

Let L022 count unoriented genuine signed-unit neutral norm-22 fields. At every rank, with no palette restriction, each such field f can be covered exactly once by the roots of **at most one** induced square T (its support is disjoint from T and every support vertex has precisely one neighbor in T). This proves the following joint physical inventory results for the square 226 records:

    Σ_T #{unordered pairs of records at half-distance 11 on T} ≤ L022,
    #{T : u_T=4} ≤ L022,
    Σ_T u_T ≤ 3·2079 + min(2079,L022).

The second and third claims use [the true-020 obstruction and the four-record packing](../2026-12-25-square-wing-020-and-five-record/). The first also uses its all-rank half-distance ≥11. The first counts unordered pairs for one diagonal convention per square, not both diagonals separately: the paired opposite-diagonal description yields the same difference up to sign. Weighted 333 multiplicities w_T are **not** included in L022. These bounds neither exclude every 022 nor prove the whole graph impossible.

## 1. A high station can pay only once

Use any covering square. As in the four-wing argument, a wing point in the graph has 5−2c wing neighbors, where c is its number of cap neighbors. Every support point of f needs 4+2a signed neighbors (a is its same-sign degree). Thus its shores S+, S− of eleven points each are independent, 4-regular across, and no support point meets any of the four square edge caps. Every zero station z has equally many neighbors h(z) on each signed shore. The root heights h_i sum to 11. A vacant wing and its opposite must both be vacant (degree four is impossible in the remaining bins). For a wing of maximal height a the 4a opposing incidences have capacity 11+h_opposite. This gives a≤3 and forces root heights 3,3,3,2.

Call an actual height-three vertex high. For one such z the three positive and three negative neighbors induce at most m=3 edges between them, because every vertex neighborhood is a matching. There are eight positive points outside N(z); each has exactly two common neighbors with z. Already the three signed negative neighbors of z contribute 12−m common incidences at these eight positives. The remaining budget is at most 4+m≤7. Any zero neighbor of z whose signed footprint is disjoint from that of z pays its entire positive height from this budget. This bound applies across **all** squares on the same f, not just one.

The three high roots of a covering square form a path in T, with one high middle and two high ends. The high middle has two distinct high neighbors with disjoint signed footprint, needing 6 of the budget. There cannot also be a disjoint-footprint low (height-two) neighbor, since the cost would be 8. A high end, on the other hand, has one high and one low such neighbor and cannot have a second high. Thus middle and end cannot exchange roles, a middle has at most two possible high neighbors (hence only one square as those two have just two common neighbors), and an end identifies its only possible high middle. Every high vertex is used in at most one covering square of f.

## 2. Two coverings force too many common caps

For f with independent eleven-point shores, the 77 zero sites have total height 110, since each positive has ten zero neighbors. They have total unordered height-pair count 44: each of the 55 positive pairs has two common neighbors, of which the eleven opposite-signed vertices use 11·C(4,2)=66. Writing n_i for the zero-site height distribution yields

    n_0 + Σ_{h≥3} C(h−1,2) n_h = 77−110+44 = 11.

On each covering square the four distinct caps all have height zero. Two different covering squares would require at least six distinct high roots by Section 1. Then n_0≤5, so the two four-element sets of caps share at least three vertices.

All three high roots of the second square are far from the entire first square. They are not any of its roots by the preceding uniqueness and their height, they are not its blind caps, and in an exclusive wing each outside vertex sees at most five signed sites (hence h≤2). At any such far high root y, the sum of codegrees with the first four roots is exactly eight. Its six signed neighbors already each use one unit, and each first-square edge cap adjacent to y would use two more. Hence at most one first-square cap is adjacent to y. In the second square, however, at least three edges have a shared cap, so at least two roots are on two such edges (take any three edges of a four-cycle). At least one of these roots is high; it sees two different first-square caps. This contradiction proves full uniqueness.

## 3. Counting actual radius-eleven exchanges

On one T the difference between two genuine 226 records, both oriented to the same diagonal, is signed-unit and supported on the forty exclusive wing sites. If equal up to orientation for two record pairs, orient the two differences to agree. On all 22 coordinates where the difference is nonzero the two starting 0/1 encodings agree. Different starts would therefore give a nonzero neutral signed-unit field supported on at most the remaining 18 wing sites, impossible by the all-rank minimum half-distance at least eleven. Thus not only T, but also its unordered record pair, is uniquely recovered if present. Finally there are 2079 induced squares: the 4158 unordered nonneighbor pairs have two common neighbors which cannot be adjacent (their adjacency would have two common neighbors), and each square has two diagonals. No signability of a candidate 337 exchange has been presumed.

The short verifier exhausts the integer profiles, high-root pricing and the cap pigeonhole. The geometric proof above supplies the meanings of the counts and is independent of a search.
