# Three exceptional centers give a physical 125–131–127 triangle

Zhang, Yongxian

Work in either rank-38 fourth support with no true 230 (the conclusion only needs the hypotheses of the six [hub templates](https://github.com/mxym/math/commit/b0662402d5a49548c1a240011be03342e5f09a62)). Take one exceptional true 125 field Y with three genuine, distinct triple-positive zero centers X. Only six input templates remain, with a common positive root p. Write P for the seven positives, and N for the eighteen negatives. The known [hub theorem](https://github.com/mxym/math/commit/57e61d3a62b3417e9cde402571909b0fbdccf493) gives a genuine Z=2Y−D_(P∪X)−1 of charge one and square 31. The fields below are signed physical vectors, not merely residues.

**Root notation.** The fourteen tips adjacent to p are seven mate pairs. Each of the other 84 stations has a unique label ij, a pair of nonmate tips. Its adjacent tips are precisely i,j. The three X are tips; their mates I are old clean negatives. The other three old negative tips are A, with distinct old zero mates B. Write H for the remaining mate pair and O=B ∪ H. The six remote old positives are labels between X and I ∪ A, one at each member of I ∪ A, two per X. The twelve remote old negatives are three XX, six X–O (two per X), and three O–O. By the six boards the XX are clean; the X–O comprise one clean negative and one dirty negative per X. Here a clean negative has two old positive neighbors and a dirty one has three. The known true Z has positive stations p, the three XX, the three dirty X–O, and the three AA. Its negative stations are the six tips X ∪ A, the six old remote positives, and nine more sites J away from X ∪ A.

**The nine remaining negatives have determined positions.** On an I tip the Z eigenrow has zero value, positive-neighbor count one (only p), and hence negative-neighbor count three. Its mate X and its one old remote positive account for two. Thus the three I tips have exactly one J-label incidence each. On an o in O, let epsilon=1 for H, zero otherwise, and let s_o count its dirty X–O incidences. Its Z-positive neighbors are p and precisely those s_o spokes; its mate is Z-negative on B and zero on H; it sees none of the six old remote positives. Hence the required J degree is 2+epsilon+s_o. If there are n J-labels I–I, the number of J-labels O–O is 6+n. There are just nine possible O–O labels (omit the mate pair H); three are old negatives and none of these is in J: on an old O–O negative the Z value is 0, as follows directly from the six board masks or the transfer formula. Therefore n=0. All six complementary O–O labels belong to J.

Let a_o be the number of its old negative X–O labels. The old Y eigenrow at o has only p as positive neighbor, requires three negative neighbors, and has an old negative mate exactly on B. Its old O–O degree is 2+epsilon−a_o. Its complementary O–O degree is thus (4−epsilon)−(2+epsilon−a_o)=2−2epsilon+a_o. Subtracting this from its total J degree shows that its I–O degree equals 3epsilon+s_o−a_o. Consequently no I–B occurs, every clean X–O incidence is X–H, and the last three J labels are I–H (one for each I). The number at a hole is three minus its number of clean X labels.

**Physical reflected 127.** Put V=Y+Z−d_p. The identifications above give its entire vector:
* +1 on O and the three AA labels;
* −1 on p, the three A tips, the three BB labels, all six B–H labels, and six labels between X ∪ I and H;
* zero elsewhere.

Each of the six active tips X ∪ I occurs in one of the last six labels; each hole occurs three times. These six incidences are respectively the old clean X negative and new J incidence for each I. In particular V has eight positives and nineteen negatives, genuine charge one and square 27. The H edge is an isolated component of its positive graph: none of the AA labels sees O, and the remaining three O tips have their mates in A. A pair of AA sites sharing the A tip a has cap a if it is an edge; indeed the common cap on any edge is unique. There is at most one AA edge: three AA labels are themselves Z positive, where the positive shore is a matching in the two supports. The cap p of the H edge sees exactly five V positives; every cap a of a second edge sees exactly three (its positive mate in B and the two AA labels at a). The H edge, p and the oriented set A can therefore be recovered from V alone.

Let V'=D_H−V. Its positives are H, the three A tips and the three BB labels. Since D_H equals +2 at H, −2 at p, −1 on every remote label hitting a hole, and zero elsewhere, the displayed V signs give a genuine 127 again. On H times the six active tips it selects the complementary six labels. In particular
```
                Y + Z + V' = D_{ {p} ∪ H } .
```
This is a physical graph triangle. Each of Y,Z,V' pairs to 13 with its station sum: for a charge-one field F it is 7 sum_triangle F(i)+6, and the signed sum there is one in all three cases. This is not three freely additive banks. The angle-zero 016 construction's marked positive edge with a cap seeing at most four positives is not the marked H edge; another positive edge of the same 127 can still overlap it.

**Unique signs within each frame.** For fixed p, H and three oriented tips A, there are only twelve possibly varying entries of V, the six active tips times H (the orientations X versus I are not fixed here). All are −1 or 0. The difference of two choices is a neutral lattice field of squared norm at most twelve. The shortest nonzero neutral field has squared norm fourteen; hence at most one choice occurs in one actual graph. This does not assert all formal words occur.

**Full positive-degree profile.** Once Y and the weight-three word are given on the rooted 99 labels, every physical positive-neighbor count r=A_graph 1_P is known, including the unnamed zeros. Rearranging 3Y=V+D_(P∪X)+d_p+1 gives
```
 r = V + 3 1_N + 3 1_X − A_graph 1_X + d_p + 1.
```
Here A_graph 1_X is read from the tip labels without knowing any remote-to-remote adjacency. This exact identity may be combined with A_graph r=12 1_P−r+14. It is not a construction or a whole-support contradiction.

**At most two distinct physical triple-center 125s have the same V.** The certificate starts with the six fixed 28-site input templates and reconstructs all five other tips of p (the mates B and two holes H). For a B tip its fixed neighbors in the 28 are p, its mate in A, and two of the twelve old remote negatives. For a hole they are p and three old remote negatives. This follows from AY and because the six remote old positives have both parents already in X ∪ I ∪ A. The three XX negatives already have both tips, each of the six X–O needs one more tip, and each old O–O needs two. A B cannot accept a clean X–O by the J argument. Require these slots and the physical upper bound on all existing common-neighbor numbers; mark the hole-mate edge after inserting both holes. In either orientation of the simple graph no other tip adjacency is possible. The six counts are 26,18,18,68,40,64. Every old station now has its exact pair of tips; keep all induced adjacencies between the 18 old remote support sites.

Orient each unused active tip pair temporarily by X versus I. For fixed p,H,oriented A, each frame chooses three of the six active tips for the first hole. The old X–H clean negatives fix half of these bits; fill entries on I to total weight three. This gives 702 normalized first diagrams and 404352 possible second poses under all permutations of the three active and three dormant pairs, swapping each active mate pair, and exchanging the holes. All compared pairs have exactly the same V word. There is no assumption that these individual labeled diagrams are realizable.

For distinct sources write U=P ∪ X and U'=P' ∪ X'. From 3(Y−Y')=D_U−D_U', pairing with Y and Y' gives the symmetric identity
```
  3 ||Y−Y'||² = 14(7−Y(U')) = 14(7−Y'(U)).
```
Require agreement of the two complete induced graphs on all common remote support sites. Next compute their exact 99-slot profiles r=AP and r'=AP'. Require P·r'=P'·r and r·r'=12|P ∩ P'|−P·r'+98. Finally, at every named remote site of one board, the required number of neighbors in the other's P lies between its known count and the known count plus all as yet undecided such positive sites. These tests are necessary for the same underlying graph. By the number g of active mate pairs on which the two X orientations differ, the counts are:
```
g                          0          1          2          3
before tests         1969248    5256576    5256576    1971216
source Gram           163929     428260     282310     185436
induced overlay         2976          0     120144     185436
r / incidence              0          0      11714     185436
```
All retained pairs have squared distance 42. For three different binary orientations with every pair at distance two or three, all three pair distances must be two: an antipodal pair cannot both be at distance at least two from a third vertex of the 3-cube. For each first diagram take pairs of its compatible distance-two diagrams whose mutual orientation distance is two. Of 71,396 labeled choices, 1,716 have the required mutual field distance 42. **None** satisfies the same induced-overlay and exact degree tests for that last pair. This proves the claimed whole-field inverse bound two. Consequently the physical output inventory is at least ceil(T_interesting/2), where T_interesting is the actual population of all exceptional three-center 125s. Neither existence of a colliding pair nor a global upper limit on that inventory is claimed.

Run `python3 -B verify.py`. The checker uses standard-library integers and reconstructs all diagrams; the original six template masks are from the cited independently replayed three-center classification. The sign table for the full 99 stations, including the r profile, is not inferred from a floating-point test.
