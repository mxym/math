# No Fano refund at any rank; a two-length tree and surviving real rectangle stocks

Zhang, Yongxian

**Zero exceptions at Fano length.** Take d=14 in the [neutral rainbow-tree theorem](https://github.com/mxym/math/commit/7a5ef58bab77b09ad6081344f1ed4db3f6bd5434). Any four-corner coupon would give two perpendicular physical Fano directions. The [all-rank physical nonorthogonality theorem](../2026-12-24-no-orthogonal-fano/README.md) excludes these: its last section places two perpendicular physical class vectors jointly in an even determinant-49 extension, where its actual two-line case is ruled out. Thus, on the entire neutral ledger at every rank, with no omitted size or cost,
```
                  M_i + E_i + J_i(14) <= P_i,
                  sum_i J_i(14) <= O <= 55440 .
```
All pure and mixed extras are paid once, every selected pure 014 difference twice, with no refund and no assumption on 026. In particular even pure-026 cost 71 has no gap here. This closes the refund in this particular expense rule, not an entire Seidel rank.

**One tree, both short distances.** One can instead put all pure differences of squared length 14 **or** 16 in the same special color. All the same rainbow and mixed-leaf proofs apply, with the only failures now entire minimal blocks of exactly four sources comprising a rectangle with mutually perpendicular side vectors of squared norms **14 and 16, or 16 and 16**. A non-heavy diagonal and two suitable sides again give an injective tree in each exceptional block. In this single ledger
```
 M_i+E_i+J_i(14)+J_i(16) <= P_i + A_i + D_i ,
```
where A_i and D_i are respectively the actual 14x16 and 16x16 exceptional rectangles. Each such block refunds exactly one actual surviving diagonal, at squared distance 30 or 32 respectively (pure-026 costs 69,67). Size 16 cannot contain either rectangle as its same-slot diameter squared is at most 29; size 18 cannot have a Fano edge since two physical 018 lines cannot differ by a 014 (all-rank absolute product 11 between 018 lines would be required; see [same-slot 018 difference proof](../2026-12-24-unrestricted-slot-j7-distinct-blind-root-cube-price.md) and its inputs). Neither statement forbids all 16x16 squares of larger source sizes. In particular a theorem excluding a common four-cycle **in the graph supports** of two perpendicular 016s is not by itself an exclusion of an additive rectangle in field space.

For detail on the new heavy set: a heavy triangle has two sides of equal cost, and those two directions at their common vertex would have product at least (14+14-16)/2=6, above the same-shell line bound 4. When the greedy tree has two nonheavy edges with a shared sum, their four endpoints are a rectangle and a nonheavy opposite side-pair again prevents use of both diagonals. The only bad rectangles have both side lengths heavy. In a heavy rectangle write the side vectors u,v and their squared lengths a,b. An outside point with heavy distances h²,k² to opposite corners must satisfy 2h.(u+v)=a+b+h²-k²>=26. It cannot be collinear with either side: at the same starting corner the negative of a forward step cannot reach the same sphere; and genuine unit steps of different lengths cannot be scalar multiples. By the [mixed Fano/016 bound](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) every one of its products with the two directions has absolute value at most 6 (at most 4 on the same shell). This is impossible. Two adjacent heavy neighbors are already excluded by the heavy-triangle bound. In each rectangle coset a coordinate difference of magnitude >=2 other than a pure double has squared length >=5*14>69; a pure doubled side has integral common midpoint of squared norm i-a or i-b<=12, nonzero at its shared root. Hence the fiber is again a subset of a 2x2 board. All four minimum sumset sizes, the representative-set partition argument, and the whole-slot maximizer injection of 7a5ef58b apply exactly. At each four-point exception 4(A_i+D_i)<=P_i follows from actual source use. No two different choices of tree can be identified ticket by ticket; the old common total R_N=sum P_i-O alone is independent of this choice.

## Sign-resolved payments for the surviving mixed rectangles

An exceptional 14x16 rectangle has two parallel Fano sides, with difference F and the transverse orthogonal genuine 016 difference D. Write Z for the 15 sites invisible to F and write X,Y for its positive and negative shores. The two Hoffman cocliques Z union X, Z union Y have size 22, contain the common root p and miss every neighbor of p. Denote indicators of these cocliques by C. Use the [signed-mass identity](../2026-12-23-fano-support-and-016-signed-mass.md): for any neutral field x, sum_Z x=3s, s=sum_(X union Y) x. For endpoints of a Fano edge, x.F is +/-7 by equal squared norm. The sums on the two cocliques are therefore (7s+7)/2,(7s-7)/2. The integer s is odd, and no sum on a subset can exceed i/2<=13 in absolute value, so s=+1 or -1. The two sums are 0 and 7s. Moving by the Fano exchanges the high coclique (the one of mass 7s), while moving by D changes neither s nor either coclique sum: F.D=0 and the physical Fano/016 signed-mass bound gives sum_(X union Y)D=sum_Z D=0.

For either Fano side, taking an endpoint x and the high coclique C, z=x-sC is **independent of which endpoint is taken**. Indeed across that Fano edge the changes in x and sC are the very same signed Fano. Across the opposite, parallel Fano edge the image changes by D or -D, so the two images at this rectangle are distinct. Their charge is 2s, their cost i+8, z(p)=1-s, and the neighbor pattern of z is still exactly -1 on Q and zero elsewhere.

For rectangles with s=-1 form b=d_p-z, where d_p=3 e_p - 1_N(p). The negative-eigenspace station formula d_p.z=7z(p)+2 charge(z) gives charge 3, cost i+11, b(p)=1, zero on Q and -1 at the ten other neighbors. Since sum b=-33, the value at p already requires norm at least 35. Thus this sign is impossible for i<=22. At i=24 the image is a genuine 335 with unique positive p. At i=26 it is a genuine two-positive 337: another -2 would give b+d_q of charge 4 cost 44 with entry +1 at q, whereas every charge-4 cost-44 field is a 0,-1 indicator by sum=-44. Positive 2 already exceeds the entire four-unit excess. Consequently
```
 2 A_24^- <= # true 335 fields with one positive;
 2 A_26^- <= # eligible (true337, positive root) <= 2 B .
```
Across all exceptional blocks a marked image (b,p) determines Q and its slot has exactly one minimum block of four, hence pays no other rectangle. Each of the two physical Fano sides gave a separate b. At 26 these are not invented 337 payments or bare extra records: they are the two actual qualified 337 root occurrences with the same p,Q and mutual squared distance sixteen.

For s=+1 the two z are actual charge+2, cost i+8 with z(p)=0, every neighbor zero except the independent four negative Q. Let T2_i count such actual pairs (z,p). Again the slot is read directly off z and p. In particular
```
                           2 A_i^+ <= T2_i .
```
This is a physically rooted smaller-field stock, not all ordinary (2,i+8) fields times 99, and it concerns the surviving mixed rectangles, not the already impossible Fano/Fano square. It can be used without assuming those charge-two fields are signed unit.

**Five directly computable original rank-38 prices for the same T2.** The columns below give the canonical atom for 0/-1 on an edge; 0/0 on an edge; 0/0/0 on a triangle; 0/0/-1 on a triangle; and (-1,0,-1) on an induced two-edge path (center 0). All refer to charge +2, cost i+8. In each row the five upper bounds on T2_i are those atoms times, respectively,
```
 2*693*344/4,   2*693*344/10,   231*344,   6*231*344/4,   8316*344/6 .
 i    edge01 edge00  tri000 tri001 wedge
 20     559    466     3645   3730  3409
 22     564    469     3648   3737  3419
 24     569    472     3651   3744  3430
 26     574    475     3655   3751  3440
```
A qualified root has four -1 neighbors, ten zero neighbors, three all-zero triangles, four zero/zero/minus triangles and six unordered pairs of distinct negative tips. A mixed edge has two possible placements of its unequal values; a zero/zero edge can spend twice by rooting at either end. Three equal sites can each root a zero triangle. For zero/zero/minus there are three placements for the minus, then two root choices. An induced wedge with the displayed pattern has unique zero center. These derivations explicitly allow ineligible roots in the ambient upper stock. The ordinary scale is 344 since (9(i+8)-44) mod 7 is nonzero for all the four listed i. Recompute the labels using the original [station-atlas archive](../2026-12-21-rank38-five-support-54/station-atlas.tar.gz) with the checker. They are alternative bounds on the very same stock and cannot be added as independent supplies. They do not yet imply a rank-38 contradiction.

**Stronger size restriction.** For two same-size source fields x,x' at the slot, write H=x+x'+Σ_{q∈Q}d_q. It has charge four, H(p)=−2, H(q)=+1 for all four q in Q, and norm squared 4i−||x−x'||²+4. Its coordinate sum −44 and these four positive units force absolute coordinate sum at least 52; the entry −2 contributes another two to the squared norm. Consequently ||H||²≥54, so ||x−x'||²≤4i−50. Thus neither surviving rectangle type is possible for i≤18; at i=20 only the 14×16 rectangle remains, at its maximal difference 30 (c=45). The 16×16 refund is possible only at i≥22. These are necessary restrictions, not existence claims.
