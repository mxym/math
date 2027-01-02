# Eighteen coherent ordinary fields cover at least 98 sites

Zhang, Yongxian. In any hypothetical SRG(99,14,1,2), let eighteen ordinary 016 axes admit orientations with every mutual product +2. **At most one of the 99 sites is uncovered.** No palette or station-rank hypothesis is used. In particular, if the rank-42 two-bucket extremum 18+18 exists, each 18-family misses at most one site. This is not an exclusion of either extremum.

Use the [438-edge cut theorem](../2027-01-02-ordinary-eighteen-cut-438/README.md): fields agree in sign on intersections, every two meet in exactly two sites, and every extension e of the local signs to the empty sites has 438 cut edges, sign sum L of absolute value 1 or 3, and an independent empty set whose points see seven occupied neighbors of each sign. Here d is the opposite-sign degree, q=9−d, m the occupancy. The published sign moments are Σm=288, Σm²=900, Σem=0, Σq=15, Σ(2q²−7q)=L², Σeq=9L, Σmq=0. With A the adjacency matrix, A(em)=−4em and A(eq)=3eq+L.

Write l_e for the number of these eighteen fields using a cut edge. Each ordinary core has 8·4=32 edges, so Σl_e=576. Of the 153 pairs of fields, let a have a nonadjacent pair of common sites. Every other pair shares exactly one physical edge, so Σ binom(l_e,2)=153−a. If U is the number of unused cut edges and B=Σ_(l_e>0) binom(l_e−1,2), the integer identity binom(l,2)=(l−1)+binom(l−1,2) for l≥1 gives

    U + a + B = 15.

The empty sites are independent and each contributes seven different unused cut edges. Thus there are at most two empties. If there are two, choose the signs on the occupied sites, up to global reversal, to make their sum 1: indeed inserting signs −− and ++ must both give allowed total sums, so the intervening sum is ±1. Set both empty signs to +, obtaining L=3. The three possible (U,a,B) are (15,0,0),(14,1,0),(14,0,1). Loads are at most three and there is at most one triple-loaded edge.

For an occupied site x put t=number of empty neighbors, c=number of nonadjacent-intersection pairs of fields meeting at x, w=number of incident triple-loaded edges and g=number of incident unused cut edges *between occupied sites*. All of c,w,g are zero or one, with respective bounds a,B,U−14. At x the numbers n₂,n₁ of incident cut edges used by two or one fields, respectively, are

    n₂=binom(m,2)−c−3w,       n₁=4m−2n₂−3w.

They are nonnegative. In particular binom(m,2)≤2m+c+3w/2, so m≤5 as c+w≤1. At a twice-used incident edge at least seven opposite neighbors are required, and at a thrice-used edge at least ten *occupied opposite tips* are required: away from its fixed tip, the three-tip sets for distinct traversing fields are disjoint (otherwise the fields would share a third site). Its own tip and those other tips all have positive edge load. Therefore when w=1, n₁+n₂+w≥10; when n₂>0, d≥7. Finally

    d=n₁+n₂+w+g+t[e=−1].

At either empty site set (m,e,t,c,w,g,d)=(0,+,0,0,0,0,7). The two nonadjacent empties have exactly two common neighbors. Sum their fourteen-neighbor equations against each of the vectors 1,e,em,eq. They give Σt=28, Σet=0, Σtem=0, Σteq=18; also Σ binom(t,2)=2. At the whole graph level Σc=2a, Σw=2B, Σg=2(U−14), and Σew=Σeg=0 since any contributing edge crosses the sign cut. These sums and the sign moments are the twenty equalities in verify.py.

The three small integer prices in prices.json are nonnegative on every possible site column but strictly negative on the required total. Run `python3 -IB verify.py` (no dependencies or external data for the arithmetic). The 61,55,49 site columns include all possible choices in their respective cases. The prices rule out both empty sites simultaneously.
