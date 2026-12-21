# Double-site prices for a high-angle rooted 337 pair

Zhang, Yongxian

Work on the last no121 six-type face, with no genuine018, 024, 026, 121, 228 or 230. The discussion uses physical fields, not eligibility in one extension. Let b,b′ be distinct true337s sharing a closed-star seed p,O, with \(q=b\cdot b'\ge17\). Their neutral difference d=b−b′ vanishes on the star and has squared norm 74−2q. The only possible ±2 sites are the second positive roots of the two fields, and a difference with a double has q≤23 (all neutral shells of norm at most 24 are signed-unit). With or without doubles, q=24,25,28 are forbidden by raw026→true026 or 121, true024, and true018 respectively; the [separate Fano midpoint argument](2026-12-21-common-star-337-high-angles-29-30.md) rules out q=30 on any common seed.

## One double, or two adjacent opposite doubles

Orient d with d_u=+2. Write \(D_u=(3I-A)e_u\) for the station vector; put \(g=D_u-d\). It is charge one of norm 69−2q and (g_u=+1). At p it is zero, and throughout N(p) it takes −1 exactly at the two common neighbors of p and u and zero elsewhere. In particular **from (g,p), u is determined**: it is the other common neighbor besides p of those two negative sites. This does not by itself recover the seed O or the two original fields.

If d has no negative double, or has one at v adjacent to u, then g has no positive double or triple. (Away from u the only possible positive double would be a nonadjacent v with d_v=−2; adjacency lowers it to +1.) A negative double at x shifts g+d_x to charge two and norm (69−2q)−1. The outputs are as follows; a row listing an auxiliary shell means it is the only possible negative-double route, not that it must occur.

| q | g shell | If g has −2, after adding its station | Consequence |
|---:|---:|---:|---|
| 17 | 135 | raw234 | retain |
| 18 | 133 | raw232 | retain |
| 19 | 131 | true230, absent | g true131 |
| 20 | 129 | true228, absent | g true129 |
| 21 | 127 | true226 | retain |
| 22 | 125 | putative true224, impossible | g true125 |
| 23 | 123 | putative 222 with a positive, impossible | g true123 |

For charge-two norms 24,26,28,30 a +2 shifted down gives charge-one norm at most 17 (below 21), and a −2 shifted up gives charge-three norm at most 33. Equality at 33 is pure nonpositive, whereas the distinguished −2 becomes +1. A larger magnitude is still worse. Thus these charge-two shells are necessarily unit, before applying the established independent impossibility of 224 and the face's absence of 228/230. For q=23 a negative double would give a charge-two norm22, which is already pure nonpositive by its signed-sum floor while the shifted coordinate would be +1. In particular q23 of this type is a true123 with a specified positive u and old root p having precisely two negative neighbors in its closed star. The global true123 bound is separate and cannot be used as a direct bound on the number of seeds or decompositions per g.

## Nonadjacent opposite doubles

If d_v=−2 and uv is a nonedge, g_v=+2. Then \(F=g-D_v=D_u-D_v-d\) is neutral of squared norm 60−2q. Values q=17,18,21 would give respectively raw026, true024, true018 and are excluded; q=19,20,22,23 give true022,020,016,014 respectively. These have no doubles by the short neutral degree bound. At q=23 the two sites u and v have Fano values +1 and −1 and are nonadjacent. Thus a Fano direction determines at most 21 unordered candidate differences d of this case, via its opposite-shore nonedges (choose one orientation of the direction; reversal just reverses d). This bound is on candidate differences only.

## Safe reconstruction cap with both oriented difference and rooted seed fixed

For fixed (d, p,O), every possible pair reconstructs an integer complement (V=b+b′+τ) of norm 2+2q through the [common-star switch](2026-12-21-common-star-337-shell-switches.md). Its closed star is fixed, of squared norm eight, and its far signed seat incidences are always (3,−3,0) on O,A,B. The far projection into the incidence row space has squared norm six (it is an antisymmetric seat vector, eigenvalue 12, of squared incidence norm 72). Thus the varying residual part has squared norm 2q−12.

For distinct reconstructions V−V′=2(b−b_new), at squared distance at least 56 by the minimum nonzero neutral norm. If d has a double +2 at u, every corresponding first field has the fixed positive pair p,u. On this last face the already proved common-positive-pair exclusions rule out exchanges 7,8,9,12,13; the minimum is at least ten, so the distance between complements is at least 80. Taking the squared norm of the sum of these equal-radius residual vectors gives, in the double case,
```
       # reconstructions ≤ floor(40 / (52−2q)),   q=17,...,23,
                          = 2,2,2,3,4,5,6 respectively.
```
Without a double the corresponding bound is floor(28/(40−2q)) for q=17,18,19, giving 4,7,14. None of these estimates sums over distinct seeds even for a fixed g or d; they are local multiplicity prices, not global population upper bounds.


## The nonadjacent reciprocal q=23 subcase: Fano anchors and a unit 040

Write (g_i=b_i-d_u), (g_j=b_j-d_v) with the two distinct second positives u,v, each negative of the opposite marking. Then (F=g_i-g_j=1_S-1_R) is a true014, with u∈R, v∈S. The two 234s are raw, of norm34, and each has a unique negative double at its own second root, plus five positive singles: the shared root p and the four old zero neighbors of the doubled site. No other nonunits occur in these raw 234s. Let s count the positives of g_i in S, and t its ordinary negatives in R. Comparing the norms of g_i,g_j on both shores (including the exceptional positions) gives (s+t=6). Outside F the two fields are identical. The respective g_i sums on S,R are (s-1,s-8).

With (h=A_{graph}1_R-3·1_S-1), of charge two and squared norm 22, the product (g_i·h=29-7s), giving (g_i-h) neutral of norm (14s-2). The small neutral floor and absent raw026 (true026 or forcing121) give \(s\ge3\). Also s≤4 because p is a positive outside the Fano support.

There is more geometry at the common star. The two parent masks of u,v among N(p) must meet in one seat γ. If disjoint, F has two positive and two negative coordinates in N(p), contrary to Fano exterior height at most one; and equal parent masks are impossible for distinct far vertices. Let α be u's other parent and β v's. Then α∈S with (g_i(α)=0), and β∈R with (g_j(β)=0). Since α is adjacent u, (s=4) would make all four of u's Fano S-neighbors positive in g_i, impossible. Thus (s=3), and the S positives of g_i are exactly (N(u)∩S\setminus{α}); symmetrically the R positives of g_j are (N(v)∩R\setminus{β}). Their common two positives outside F are p and one additional site z. This z must meet both doubled roots, and their two common neighbors are γ and z (γ is zero in both raw234s). Thus, **given F,u,v,p, both positive shores and the local zero fours at the doubled roots are uniquely determined**. This assertion does not determine their negative shores, nor their common seed O.

Finally (g_i-h) is genuinely unit040 in this case. In the Fano support h is zero on S and −1 on R, so it removes the sole negative double at u. Outside the support h=height−1 is zero or −1; the only g_i-positive sites there are p,z, both of Fano height one, so no positive double is created. Its twelve positive height-zero sites are the fifteen Fano height-zero sites minus the three g_i-negative sites there: count the other eight positive sites (three in either Fano shore, plus p,z). Its positive shore has no triangles: the six signed Fano members induce a bipartite graph; both p,z are anticomplete to those six and to each other; height-zero Fano sites miss the support and are independent. These are necessary physical refinements, not a global pair count.

## Optional exact cross-edge penalty for independent-shore neutral fields

For independent-shore unit neutral fields f,g with supports U,V of sizes m,n, write r=|U∩V| and (c=1_U^T A1_V) (oriented occurrences as indicated by the matrix product, so when U,V are disjoint each cross edge is counted once). The vectors (a_f=(A-4I)1_U) and (a_g=(A-4I)1_V) vanish on their respective supports and are elsewhere even. Using ((A-4I)^2=28I-9A+2J) gives
```
 ||a_f||²=2m²−8m,   ||a_g||²=2n²−8n,
 a_f·a_g=2mn+28r−9c.
```
Thus c≡0 mod4; when m=n, Cauchy–Schwarz gives \(9c\ge28r+8m\). For two disjoint independent 020 supports this gives at least 20 cross edges, and in fact at least five for each of the four pairs of signs, since each exterior signed contact degree is balanced. This does not by itself price the rooted high-angle population.

For the reciprocal nonadjacent q=23 case, a fixed oriented F and fixed ordered opposite roots (u,v) allow at most 32 possible common roots p. The single-parent witnesses α and β are chosen respectively from the four Fano neighbors of u and the four Fano neighbors of v; each ordered choice has at most two possible common neighbors p. This does not bound the total number of rooted seeds or reconstructions by 32, since p need not determine the four zero seats O.

