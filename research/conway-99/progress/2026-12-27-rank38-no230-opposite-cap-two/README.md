# Opposite-shore 016 cap two also holds with 228 present

Zhang, Yongxian

Throughout the **whole rank-38 fourth entry without genuine 230**, even with arbitrarily many genuine 125s and 228s, every graph nonedge belongs to opposite shores of **at most two** ordinary 016 lines. Thus in both remaining no-230 supports
```
D ≤ 259,          3 B₁ + 2 B₂ ≤ 16 D .
```
The second inequality counts the actual one-edge and two-star angle-four pairs, not all 016 pairs. The previous full no-230 stock upper bound was D≤265. Neither of these whole supports is thereby excluded. The cap holds locally even in the presence of 230 among any sources whose signed products of magnitude two at this nonedge are all +2 with only p,q shared.

## What actually used absence of 228 in the exact-eight argument

Fix a nonedge p,q, and orient all sources f with f(p)=1,f(q)=−1. Signed product zero makes δ−f−h a true 018, and signed −1 makes it a true 016 forbidden by the [pure rooted tricolour theorem](https://github.com/mxym/math/commit/91da80ad627e1830916fd73d316167417da93b15), where δ=d_p−d_q. An acute 2-pair with >2 agreement sites would have two of the same sign and so produce true 230 by the [same-shore tariff](../2026-12-26-rank38-two-eight-support-prices/). Thus, with no 230, its two agreeing sites are the entire intersection. A −2 or −4 under the chosen orientation is then impossible because these acute differences have no opposing sites whereas p,q already agree before reversing. Ordinary positive product +1 allows either exactly the two agreeing roots and one opposition (the old case), or **three agreeing sites and two oppositions**. There are not more: a near-difference of norm 30 has at most one double of each sign by the universal no-224 argument in [the three-source theorem](https://github.com/mxym/math/commit/eae67aa1196760019c6f1429add082fc9932a568). No 228 absence will now be assumed.

For three fields W=Σ f−δ has norm 6+2 times the sum of the three mutual products. The [earlier angular table](https://github.com/mxym/math/commit/14fc37089e0abb1a96c9e0b00e9fd1c8b1119c02) carries over with one item needing new work. To be explicit:
* (1,1,1), (1,1,4), (2,2,2) give norm 12 or 18; (1,2,2) gives a 016 with forbidden absolute product 5 or 6 against a source. These computations do not use the contact counts at angle one.
* For (1,2,4) or (2,2,4) the four-pair has an untipped extra agreement station. One source of the pair meets the third at pure two, so the third source vanishes there. The persistent double contradicts the unit 020 or 022 sum W.
* For (1,4,4), the third source cannot have the opposite sign at an untipped agreement of a four-pair: it has angle four with the central source and all their common signs must agree. Whether it is **zero or the same sign**, W has magnitude at least two there. This contradicts unit norm 24, including when the peripheral one-pair now shares a third agreement.
* (4,4,4) is impossible by the three untipped doubles/forbidden 224 argument, which uses only four-products. For (2,4,4) the sole two-pair is pure, so its two oppositely signed untipped roots, their adjacency, and all three overlaps are exactly those of the [eight last 40-site boards](https://github.com/mxym/math/commit/d288d37a338194e8bc3bcd5534f7fe7d7f6e01d4). Their exact exclusion uses only ordinary C8 decks, row reciprocity, real common-neighbor caps and exterior height-two independence. There is no 228 hypothesis in the actual board test.

## The only remaining angular pattern (1,1,2) is impossible

W is now a true Fano (norm 14). Let A denote one end of the path of one-products, so it meets the opposite end C at pure product two, with just the two roots in common, and the center B at one. Its C8 deck consists of p,q, their eight exclusive tips (four near each root) and six remote sites. Every W site within A has the same sign there as A, as also follows from W·A=5 and the unit norm-20 difference.

With two agreeing sites p,q in A,B the one opposite coincidence lies remotely, since agreements and oppositions are anticomplete. On A's tips no other source is nonzero, so the station shift cancels these tips, and W vanishes at the roots as well. On A there are exactly the five remote sites other than that opposite coincidence. None of the previously tested 192 layouts can be part of a Fano.

With three agreeing sites the extra u has one of the two root signs, and is **a tip**. Indeed direct the two same-sign agreements as a,b positive, and c as the negative one. If c missed both a,b, these three would be independent, so A+B−d_a−d_b+d_c would have charge −1 and norm 34+65−84=15, below 21. In the necessarily nonadjacent marked pair p,q, the only possible edge among the three is from u to the opposite root. The two opposition sites i,j, one of either sign in A, are nonadjacent to p,q,u, hence remote. They **are adjacent to each other**: orient w=A−B positive double at i, negative at j. If nonadjacent, w−d_i+d_j is a true neutral 016 (norm 30+42−56=16) and A,−B,−(w−d_i+d_j) sum to d_i−d_j, contradicting the rank-free pure tricolour theorem.

W on A now has exactly five sites: u and all six remote sites except i,j. In particular an arbitrary vertex of *A* outside these five is exterior to this Fano, and sees at most one member of either of its shores (its seven-point shores form symmetric 2-(7,4,2) blocks). The direct signed C8 test considers every ordered opposite nonedge, every allowed tip u, every remote positive i and negative j with i~j but no adjacency to u. There are exactly **464+464** cases for u on the two shores. Not a single five-site configuration satisfies the elementary Fano exterior bound. In total 1,120 candidates for both sorts of end-source are excluded. No assumptions on the exterior of B or C, floating-point computation, or chosen ambient symmetry are used.

Thus no three sources can coexist at the marked nonedge. Sum 32 actual opposite-shore nonedges per 016 over 4,158 possible slots to obtain D≤259. Each one-edge or two-star angle-four pair consumes respectively 3 or 2 of these double slots; each double slot belongs to just one pair, and there are at most half of the 32D incidences. This proves the second inequality.

Run `python3 -IB verify.py` to reconstruct both five-site enumerations.
