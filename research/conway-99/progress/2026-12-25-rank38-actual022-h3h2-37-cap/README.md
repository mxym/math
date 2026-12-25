# A physical 022 supports at most 37 real H3–H2 exchanges on the seven-mark rank-38 face

Zhang, Yongxian

Fix the seven-mark rank-38 face with marks {016,020,121,125,127,226,337}. Count actual unordered distinct 337 pairs with the same nonadjacent nonblind positive roots, independent-shore physical difference f of radius eleven, a height-three high x, and an adjacent height-two satellite t. The two centers are unique for this case. Then, **jointly over every positive pair, mother board and genuine or nonunit receiver, each physical unoriented 022 supports at most 37 such source pairs**. The face has [at most 384 physical unoriented 022s](https://github.com/mxym/math/commit/40bc60b5e833cac51d49154baa84c1cc9ac98b4f). Thus the whole class accounts for at most **14,208** pairs. The [whole-face demand](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109) is at least 17,441 actual unordered same-positive-root short 337 pairs (all physical radii ≤18 combined, not just radius eleven): **at least 3,233 are outside the entire H3–H2 class**. This is a real inventory comparison, not an exclusion of the seven-mark face, rank, or even of all r=11 exchanges.

## What an actual repetition forces

Use the [four-real-point rectangle](https://github.com/mxym/math/commit/ceab2d64948517e1501c777c97d2df499eee306d). At each candidate board x has the old positive neighbors p,q, with t,p mates in N(x); a repeated original exchange yields an actual signed 016 difference g between the two identically oriented starts, blind at x,t. For the 022/016 heights at p,q write (a_p,a_q,c_p,c_q), respectively. Only the 19 setups in the previous certificate need testing. Each 016 shore is independent: if each shore of eight spans e edges (the two e's agree by the -4 equation), common-neighbor occurrences for one shore through the other total at least 8·6+8e, whereas all pairs of the first shore have at most 2·28−e common neighbors. Thus e=0.

Let z be the unique common neighbor of q,x. Let k be the common neighbor of q,t other than x. They are distinct, and neither is a moving g-site nor an old common negative (x,t see no such ordinary site). Give z,k their signed f-values in {0,+1,−1}. Negating f does not change the source pair, so their five possible sign orbits have representatives (0,0),(0,1),(1,0),(1,1),(1,−1). Two different physical neighbor partitions cut the 19×5 charts down to the following (write z=+ after orientation):
```
(a_p,a_q,c_p,c_q)      k allowed
(1,2,1,1)               0
(1,2,1,2)              -,+ 
(1,2,2,1)              -,0,+
(1,2,2,2)              -,+
(1,2,3,1)              -,0,+
(2,2,1,1)              -
(2,2,1,2)              -
(2,2,2,1)              -
(2,2,2,2)              -
```
Necessity only. In particular the **other old root q always has f-height two and is mated to an f-signed point inside N(x)**. If a_p=2 then k too is signed, opposite z. Consequently a board whose six near signed points have all three mate edges within themselves cannot repeat.

## Exact domain of the two partitions

As in the preceding proof, M=supp f, U=supp g, C=common negatives of all four real 337s, O=common zeros. The four marked p,q,x,t columns are fixed. X=N(x) excluding t,p,q, T=N(t) excluding x,p, are disjoint of sizes 11,12. Count in each the M-positive, M-negative and O classes: sizes (3,3,5) and (2,2,8). There are no U or ordinary C there. The five far classes have types and sizes (M+,M−,U,ordinary C,O)=(6,6,16,14,30). For a candidate ordinary site v, the numbers of X,T neighbors are
```
2−[v~x]−[v~p]−[v~q]−[v~t],  2−[v~t]−[v~x]−[v~p],
```
by the codegrees with x and t. Enumerate all allocations of each of these (at most two) among its signed/zero groups. At an M-signed site the total signed degrees are zero of its own sign and four opposite, elsewhere the total M+ and M− degrees are both its f-height a. Similarly the total U-degree is four at a U-site and 2b elsewhere, b its g-height. The C and O totals are forced by the preceding rectangle's degree formula; far group slots are obtained by subtraction. The q-row reads off the actual z,k signs across X,T. For every ordinary vertex f-height four is forbidden globally. Neither U nor ordinary C can have f-height three: the vertex is negative in some corner, producing a second high. An ordinary O of height three seeing x also cannot occur (it would be a second satellite). These only use the isolated H3–H2 theorem. This gives the 15-class exact signed-shore partition.

For a second, independent partition, mark also y, the common neighbor of p,q other than x. It is an old common negative; it sees neither x (they already share p,q) nor t (the isolated old-negative edge). The p-private deck excludes x,y,t; the q-private deck excludes x,y. Their type counts M,U,C,O are
```
(2a_p,2c_p,7−a_p−c_p,4−a_p−c_p),
(2a_q,2c_q,8−a_q−c_q,4−a_q−c_q).
```
The remaining deck follows by subtraction of these and the five fixed sites. For any ordinary vertex other than y its two private-deck degrees are determined by the common-neighbor equations as
```
2−[v~p]−[v~x]−[v~y]−[v~t],  2−[v~q]−[v~x]−[v~y].
```
At y there is precisely one ordinary neighbor in each private deck. No other ordinary vertex neighboring x can see y. Enumerate all class allocations of those deck degrees (without splitting signed shores here). The qx common neighbor is already known signed from the first partition. Thus the number of M sites on the q-private deck seen by x,t is respectively 1 and [k≠0]. This second partition has 17 classes; allowing the singleton y all feasible columns with total mass one is a relaxation.

Both use the class sizes, edge reciprocity and all ordered two-step moments (the same formula as in the cited rectangle). All 13 multipliers are integral, nonnegative on every admissible site column; strict negativity of their weighted required totals eliminates a chart. The checker bounds integer arithmetic before multiplying. Eleven fixed center cuts leave 18 sign charts, two root cuts then leave 15 across nine physical height tuples. The previous 205 excluded root setups are not re-enumerated. Run `python3 -I -B verify.py` (Python and NumPy, no optimizer); it regenerates the column sets, all five sign orbits, both stages and the exact named residual set.

## Global source budget: use the root/satellite reversal, not two independent caps

There are H height-three points and n=11−H blind points on f if it has such a board. Each x has six signed neighbors and eight exterior neighbors of total height seven. In N(x) record the matching edges among the nonblind exterior sites. A candidate mated pair consists of p,t with heights one or two at p, two at t. Every q must be a distinct nonblind exterior site; these give the physical boards. By the preceding theorem a board can contribute more than one source only if q has height two and is mated to a signed point. In particular q must be unmatched in the partial matching on nonblind exterior sites; we allow all such unmatched choices as if they had a signed mate, a safe relaxation.

For a fixed exterior edge and a choice of q, there are up to two possible orientations of that edge as p,t. If both ends have height two and e.g. the orientation p positive, t satellite repeats, k (other common q,t neighbor) is signed by the row a_p=2. In the reverse orientation t,q would be original common-positive roots, whose other common neighbor k must be negative in **both** endpoint 337s and therefore cannot be f-signed. Thus the reverse orientation has not even one realization. Across both orientations charge at most **five**, not ten and not six: without a repetition their combined count is at most two, and a single repeated orientation has at most five by the six-vector Gram test in the prior theorem. For a height-one and height-two edge only the latter end may be satellite, again at most five if q is eligible for a repetition. Otherwise charge one per possible orientation.

Over unordered height multisets of the eight exterior neighbors (entries 0,1,2,3, sum seven) and all partial matchings on the nonzero labels, the per-high actual source costs for z=0…8 blind neighbors are 0,0,4,7,10,2,0,0,0. No ownership overlap is presumed between different mother boards. At a fixed f each actual pair determines its unique high, satellite and roots. Finally the actual H highs enjoy both cross-graph codegree budgets:
```
sum_x binomial(z_x,2) ≤ 2 binomial(n,2);
beta(sum_x z_x,n) + 2 beta(3H,11) ≤ 2 binomial(H,2).
```
Here beta(m,n) is the least sum of binomial(degree,2) when m incidences are put in n bins. The first line counts shared blind pairs; the second counts common neighbors of high pairs across **three pairwise disjoint** bins, the n blind sites and the two signed shores of eleven, each receiving exactly 3H contacts. There is no subtraction of a hypothetical support or fee twice. The possible total costs for H=0 through 11 are bounded by 0,10,20,30,37,35,33,31,24,8,0,0 (empty cases recorded as zero). Maximizing gives 37 per physical unoriented 022 and hence the stated whole-graph comparison.
