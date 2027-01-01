# Deficits around fivefold ordinary squares

Zhang, Yongxian.

Assume station rank 38 and **no ordinary light pair** (two ordinary 016 axes with a common alternating square and absolute product two). This is an explicit hypothesis throughout. No field shell is assumed absent. Write D for the number of ordinary axes, b₄ for the number of their unordered heavy (absolute product four) pairs, and nⱼ for the number of physical squares carried by exactly j ordinary axes. Write nⱼ(x) for such squares containing x, mₓ for the number of ordinary axes through x, and Pₓ for the sum of binomial(n,2) over squares through x. Then

    33n₅ ≤ 4(3n₁+2n₂+n₃),
    8b₄ ≤ 240D−13n₅−8n₂−8n₃,      b₄ ≤ 30D;
    2Pₓ ≤ 15mₓ−3n₅(x)−2n₂(x)−2n₃(x).
    
Each axis has at most 61 heavy neighbors. Global equality b₄=30D requires every occupied square to have four occupants, in which case every axis has 60 heavy neighbors. These are necessary bounds, not realizations.

**On a fixed edge e=pq of a quintuply occupied square S.** Use [edge-disjointness of all fivefold squares and its signed common-edge rule](../2027-01-02-fivefold-ordinary-edge-packing/README.md). Write the other S-neighbor of p as a. Orient five occupants f₀,...,f₄ and all distinct outside axes meeting e positively at p. Then q,a are negative on the five. Its ten other used neighbors at p are partitioned into pairs, one pair for each fᵢ. They are precisely all remaining neighbors of p except the mates of q,a. An outside axis through e must use three further negative tips. It cannot use a (same-shore completion on q,a would put it in S) or the mate of q. It therefore uses either three of the ten wings, or two wings and the mate of a. It cannot use both wings belonging to one source because the two axes would then agree on three negatives. If it uses a wing of fᵢ it is heavy with that source: two common negatives give the whole square through e. Conversely, any heavy meeting shares such a wing. All other products are 0,1,2 by the cited common-edge rule.

Thus its five products v have exactly h=2 or 3 entries equal to 4, the other entries in {0,1,2}. For each 4 record precisely which wing is used. This gives a mask of three tips in positions 0,...,9 for the ten wings and 10 for the mate of a. With respect to the nonsingular five-source span and its norm-one perpendicular line in the six-dimensional mod-seven space, the additional residue z must satisfy

    3v·v+4(Σv)²+z² = 2 (mod 7).

All coordinates retain the fixed edge orientation. The 1,480 flags are explicit in each verifier. An outsider is not reused as multiple flags, and two different outsiders cannot have the same tip mask (three additional common negatives are impossible). Two flags with two or more common extra tips are incompatible. With one common extra tip they must pair to 4, and with no common extra tip their product must be in {0,1,2}. Compute it as 3v·w+4(Σv)(Σw)+zz′ mod seven. The scalar only encodes a necessary residue; the algorithm does not require every flag to be realizable.

The ten wings are paired by the physical matching on the neighbors of p. No pair from a single source is matched to itself, since its negative shore is independent. Contracting those five source-pairs in the matching produces a loopless 2-regular multigraph on five labels. Its only possibilities are C₅ and C₃ plus a doubled edge. Relabel the five sources and independently reverse their two wing names to put the matching in its canonical cyclic order. No outsider may use both tips of a matching edge. For the single-source calculation we test representatives both on the three-cycle and on the doubled edge, not just one position.

Call source fᵢ peripheral at e if its support contains only two squares on e, central if it contains three. These are the only cases in the signed ordinary C8 support. Each additional square through e in fᵢ uses a different one of its two wings (the two common neighbors of q and that wing are unique). Thus for every peripheral source one of its wings is forbidden in all outsider masks. Exhaust all 3⁵ assignments (no blocked tip, left blocked, right blocked) after each mate normalization; r denotes the number of peripheral sources.

The complete graphs of compatible candidate flags give the following upper bounds. The count is the number of outsiders; the weight is the sum of their h, counting all (source, outsider) heavy incidents on e. Columns are r=0,1,2,3,4,5.

    C₅       count   7  7  6  4  3  2       weight   19 19 15 11 8 5
    C₃+C₂    count   6  6  6  4  3  2       weight   17 17 15 11 8 5

The count of actual axes through e includes its five initial sources. These are maxima of necessary flag graphs. To verify an upper bound, repeatedly greedily extract independent color classes of the candidate graph. A prefix containing several complete classes and a partial last class contributes at most the sum of their maximum vertex weights, using just its own prefix maximum in the partial class. Branch in reverse order on the last selected vertex, retain its earlier neighbors, and prune only with this integer upper bound. The three searches use weights 1, h, or restrict to masks hitting a specified fᵢ wing. An incumbent is shared only among instances grouped for the same reported upper bound. No external computer algebra or solver is used.

**Paying the physical deficits.** Across the five S sources there are 10−r other squares Q on e, all different: two sources cannot share both S and Q. By fivefold edge-disjointness none is fivefold, so 4−n(Q)≥0. An outsider on Q is counted exactly once for this (Q,source); contributions on the other sources are intentionally counted in its h. Therefore their total deficit is 3(10−r) minus the actual total h. At r=0,...,5 this deficit is at least 11,8,9,10,10,10. Each source's four internal edge multiplicities on S have profile 2233 or 2333 (12 or 8 of its 20 squares). Hence r summed over the four S edges is at least 5, so the four deficits total at least 33. Across all pentads any Q can be charged at most four times, once per edge, by fivefold edge-disjointness and uniqueness of the common source on Q. The same counting at a fixed station x charges its Q at most twice, not four times, and gives at least 16 per pentad through x. Thus

    33n₅ ≤ 4(3n₁+2n₂+n₃),     8n₅(x) ≤ 3n₁(x)+2n₂(x)+n₃(x).

Finally Σ jnⱼ=20D, as each axis has 20 squares, and 2b₄=Σ j(j−1)nⱼ because a heavy pair has exactly one square. Locally the same two sums are 5mₓ and 2Pₓ. Subtract three times the first incidence sum from the second and apply the deficit bounds. This gives precisely the three displayed upper bounds. If b₄=30D the strengthened bound forces n₅=n₂=n₃=0; the original incidence identity also forces n₁=0.

**The single-axis bound.** For any central source on e, restrict to outsiders hitting one of its wings. There are at most five (see both owner searches). The two other squares Q,R of that source on e cannot therefore both be fourfold. In the 20-square core of a fixed ordinary axis select its actual set of pentads, an edge-disjoint subfamily. On the remaining squares put an auxiliary edge QR for each such condition. The squares Q with n(Q)≤3 must cover all these edges. If the pentad family has t members and minimum vertex-cover size τ, the heavy degree is at most 60+t−τ. Exhausting all edge-disjoint subfamilies and minimum covers gives the largest value **61** (only four size-five pentad sets with cover number four give that number). This does not assert that this last type is physically realizable.

Run `python3 -IBu verify.py` (Python standard library and a C++17 compiler); input-free. The verifier rebuilds all physical core squares from their eight masks, enumerates the covers, and recomputes all constrained clique maxima.

