# True 018 incidences on doubly centered edges: a signed edge-Gram demand

Zhang, Yongxian

Consider the rank-38 entry with genuine 018s and no genuine 026. Let L count **all unoriented** genuine 020 axes, including both internal-edge types, and B count the positive-charge 337 fields. On the B=0 face the following necessary lower bounds hold simultaneously:

|Additional hypothesis|Minimum number R of true 018–double-edge incidences|
|---|---:|
|L≤115|101,631|
|L≤125|57,396|
|L≤150|26,077|

An incidence is an unoriented genuine 018 **and a physical edge** joining its shores that carries two independent centered 121 directions; it is counted just once, not once for each of those directions. This does not prove that such an incidence is impossible, or that every high-018 case satisfies any one of these L caps. No absence of 016, 125, 228 or 230 is used. The object R here is not the (16,26,30) box count.

## Global signed-edge moment

For a real edge e=pq choose either endpoint ordering. Sign each of its t_e actual through-018s positive at p and negative at q; write F_e for their sum. Every true 018 has two independent nine-site shores, each site joined to four opposite sites, so Σ_e t_e=36N, N the number of unoriented 018s. With d_p=(3I−A)e_p, one has (d_p−d_q)²=56 and F_e·(d_p−d_q)=14t_e. Thus ||F_e||²≥7t_e²/2, including on edges that carry no 121.

Write a_j for unordered distinct 018 pairs of absolute product j. Orient one such pair f,h to product j≥0. Their common signed sites break into the two agreement groups (++ and −−) and two disagreement groups (+− and −+). Any edge in both fields either joins the two agreement groups or the two disagreement groups, since each field alternates on its support edges. Thus the pair contributes j(c_agree−c_disagree) to the *half off-diagonal* expansion of Σ_e ||F_e||². Let S be the sum of these contributions. Then

    C = Σ_e binom(t_e,2) ≤ (522N+2S)/7.

Indeed Σ_e ||F_e||² = 18·36N+2S and Σ_e t_e²=36N+2C. This is a bound on collision **incidences**, not on the number of distinct 018 pairs.

For j=0,1,2,3,4,5,6,7,8,10, respective upper bounds on the single-pair weight j·c_agree, dropping the nonpositive term, are 0,4,8,15,28,35,42,63,96,160. At j=1 use 2 except if the support intersection is 7; at j=3 use 12 except at intersection 7. The [unrestricted signed intersection theorem](../2026-12-25-all-rank-018-slot-and-support/README.md) gives at most 9G228 and G339[independent genuine positives], respectively, of these exceptions. Raw positive-charge G228 and G339 majorize the corresponding actual counts and need not be genuine on every term. Consequently

    S ≤ 2a1+8a2+12a3+28a4+35a5+42a6+63a7+96a8+160a10 +18G228+3G339.

For completeness, to reconstruct the finite table let a,b be the two agreement-group sizes and c,d the two disagreement sizes; a+b−c−d=j, and their total obeys the cited support bounds. For each group size h, every t≤h satisfies 20t−2t²≤36+2j on the agreement side and ≤36−2j on the disagreement side. High angles have no disagreements, and the angle-8 and angle-10 balances are as in that theorem. The graph of common edges between agreement groups has maximum degree at most four and a vertex of degree w satisfies 2j≥−30+15w−w² (the rooted bound of the same theorem). Distinct vertices in either group share at most two actual neighbors. Enumerate all zero-one row multisets on at most five columns obeying the resulting degree and codegree constraints on **both** sides; row reordering does not change the maximum. The verifier only needs agreement edges to price S; it also recomputes a conservative common-edge bound. The marginal size checks use only necessary conditions and so do not inject any unproved realizability.

## Doubly centered edges and the 020 box graph

If g counts positive-charge 121 fields, each reflection direction accounts for two fields with the same root edge. One edge carries at most two directions in rank 38, so the number of edges that are not double is ≤1386−g/2 (the same [rank-38 edge convention and capacity](../2026-12-28-no026-ordinary-star-148/README.md)). For any integer t≥1, sum binom(t_e,2)≥t t_e−binom(t+1,2) over the non-double edges, ignoring nonnegative collisions on the rest. Therefore

    t R ≥ 36tN − (522N+2Smax)/7 − binom(t+1,2)(1386−g/2).

The genuine (20,20,32) box population Q obeys Q≤5L²/12. Its two 020 axes are distinct and orthogonal, and [a fixed unoriented pair identifies at most one box](../2026-12-24-rank38-global-small-shelf-prices/README.md). Orthogonality follows also by expanding the four equal-length 018 vectors (±u±v±w)/2 of the box, with one representative of each overall sign; their squared lengths give u·v=u·w=v·w=0. In the [rank-38 six-dimensional neutral residue space](https://github.com/mxym/math/commit/fdc1c1a9654a8734bd4fd06e42e5661ebc78f60d) over F7, the norm-20 vectors have nonzero residual norm. Thus seven pairwise orthogonal **actual** 020s are impossible: reduction would give seven linearly independent finite vectors, since taking the product with each one individually recovers its coefficient. The simple box-pair graph on the L actual axes is K7-free, even if two nonadjacent vertices have the same finite label. Turán's bound gives the claimed upper. For L≤c we use the genuine linear inequality Q≤(5c/12)L.

As an optional consequence the [previous three B,L prices](https://github.com/mxym/math/commit/ef778c3966bfc5b2374987c143f6ba49ac2f8f2a) improve B=0⇒L≥113 to B=0⇒L≥115: in each earlier identity replace the quadratic restoring bound by Q≤e(T_6(L)), the balanced complete six-partite graph bound. At L=112,113,114 the restored lower bounds on B are 61,39 and 18, respectively (see the optional calculation in verify_cap.py).

## Exact certificates

The three non-double tangents used by the exact prices are t=750,630,480 at c=115,125,150, respectively. All 221 original coordinates cancel as rational numbers and the coefficient of the separate physical R is exactly one. Inherited D bounds and the 016 receipts have the scope of the [no-026 star theorem](../2026-12-28-no026-ordinary-star-148/README.md). We do not pay the same C stock twice. Run `python3 -IB verify.py` from this directory; alternately pass the original 2986 atlas zip, the global small-shelf verify.py and three-stock check.py as three explicit local paths.

Independent full cold replay by the maintainer: all 10 pair-angle support bounds and both exceptions passed; exact 95/93/110 term certificates with every 221 residual zero and physical R coefficient 1 give 101631,57396,26077. Optional Turán replay gives positive B lower bounds 61,39,18 for L=112,113,114 and zero for 115. Exit 0.
