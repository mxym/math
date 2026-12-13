# Every nine-point solid forces a marked 44, allowing true 20-cuts

Author: Zhang, Yongxian.

Let X be a 118-cap in PG(6,3). Then **every solid containing nine points lies in at least one hyperplane containing 44 points**. Here a solid has dimension three, a cut has dimension four, and width is intersection size with X. The statement need not furnish different hyperplanes for different solids. It does not use a hyperplane-width ceiling, a Gram hypothesis, or exclusion of 20-cuts. It is not an exclusion of size 118.

## Entrance

References are commits in mxym/math. The following are already established for this size: solid maximum nine (9c7b21213266e25a8e82eb2ea91e4128d77532de), property P that a cut of width at least nineteen contains no nine-solid (6f54604c8482bd552f23b70989891282244d06c3 and 159e902e6994813f1d06b7287a688b1244bc9c62), and no hyperplane of width at least 45 contains a nine-solid (0a927c2e57feb82efcb97355acb1e749f6379f56). The local cut bound of twenty follows by P and commoncut at add49445486c2b428dcb3683525174fd72d747e7. These are the global inputs.

Fix a nine-solid J and suppose no hyperplane of width 44 contains J. In the quotient plane by J each direction y has nonnegative deficit d_y=18 minus the width of its cut. The thirteen deficits total 8 since the thirteen cuts have total width 118+12·9. A line ℓ in the plane represents a hyperplane of width 45−s_ℓ, with s_ℓ the sum of its four deficits. Our assumptions give s_ℓ≥2. As in the arithmetic of b152b2a70f5cc4c29b11ef2f01eca21f2632c840 put t_ℓ=s_ℓ−2. Then Σt=6 and Σ_{ℓ through y}t_ℓ=3d_y. On the four points of a positive line, each incident sum is at least three. Thus 6+3t_ℓ≥12, and equality at t_ℓ=2 would require another line of weight one at each point, impossible. Every positive t is at least three. Hence t/3 describes two lines with repetition, and d their point multiplicities.

Take their common point (any point of the line when repeated). It gives a **single shared cut** with J and seven other points. Take two of the other lines on this point not among the two counted lines. Each gives a 43-point panel with four ray sizes outside J of 7,9,9,9. At their intersection the two panels share the same seven points, hence their union has 43+43−16=70 points. The remaining six rays have sizes (7,7,7 ; 9,9,9), (8,8,8 ; 8,8,8), or (9,9,9 ; 7,7,7) in order. In particular they require 48 points. The local Delta counterexample 2c2155da9cb13a083b32ffe726e07cff480fc306 is not excluded as a local cap: all six of its nine-solids have the different four-ray pattern 8,8,9,9. In particular we may not just assume every local 43-panel has the Hill form.

## Expanded single-panel atlas

The starting enumerator, basis, census and gluing proof are in c9729be8fb1d93dea4840dcdbb4af959d56c1cf8, "Two intersecting 43-sections at a nine-point solid". We use its enumeration and local pairing tests, **not** its theorem assuming an ambient cut bound of nineteen. Only the four-space tests inside a panel have to change. We describe both the common input and the new tests here.

Use V=F₃⁴ as the solid space, lexicographic labels 27w+9x+3y+r, and J={(1,x,y,x²+y²)}. The independent controls.py enumerates all 144 caps after fixing four independent coordinate points and identifies them with this image, and checks the 288 linear stabilizers. A single bank on e with labels A represents a+e for a in A. Write A,B,C,D for the four label sets on e,f,e+f,e−f, of sizes 9,9,9,7. Each must omit differences in ±J and all triples summing to zero, and satisfy m+f_A(i)≤9 (similarly for the other banks), where m=|J∩ker p| and f_A(i) counts the i-evaluations at a projective normal p of V. These are solid widths within each ray cut. Translate a nine-bank to contain zero, enumerate its remaining eight labels, retain least shift and then orbit representatives under the checked stabilizers. The counts are 179,712 before the solid test, 17,250 translation representatives after, and 101 orbits. Order the first three classes (every permutation of the four rays is available projectively), fix A and minimize B under the remaining stabilizer up to translation. The two translations come from independent shears on e and f; no fresh translation is assumed on C or D.

The 532,143 resulting prefixes allow C outside A+B, D outside A−B; for c,d also require −c−d outside A and d−c outside B. Enumerate all translates of the allowed classes of C by intersecting shifted pools. Complete D in increasing order subject to the same difference/triple restrictions, using greedy cliques of conflicting labels to bound available room. These steps are unchanged. For the actual cut indexed by p≠0 and i,j the width is
```
m + f_A(i) + f_B(j) + f_C(i+j) + f_D(i−j).
```
There are 360 such cuts, the four others contain J. Test the 360 widths against **20**, also on partial counts. For every width 19 **or 20**, first require each of its four m+f terms to be ≤8. This tests its intersection with each cut through J. Two different normals with proportional p parts span a linear combination vanishing on V, hence their common solid is also covered. For independent p parts check all other normals: the four widths in their dual line sum to 43+3s where s is the common solid width; require this sum <70. This uses the actual initial width (19 or 20), not a constant 19. It imposes P on all high cuts without imposing a 19 bound on the panel.

The enumerator wide.cpp records 171,187,587 C placements, 27,390 before partial-width tests and 931,660 complete D entries. Among 931,557 passing the solid counts m+f≤9 and cut bound 20, there are 294,678 containing a 20-cut. Of these 155,921 pass the same-p restriction, and 124,997 pass both P tests. These give NEW rows. The other final 267,872 rows, marked OK, agree in order and bytes with the OK subsequence of the previous atlas. Counts refer to presentations, not inequivalent caps.

## Incremental gluing

In join.cpp put d=e−f. On representatives e+k d the ordered triple is (A,−C,B). Choose one canonical D under all affine maps Mx+t preserving J projectively in their linear part. For each panel retain **all** such maps taking its own D to canonical D: the image of one label fixes t and all seven labels are checked. Its kth bank moves by M and then k t. The remaining pointwise freedoms on the shared cut are independent for the two transverse generators: common translation per triple, cyclic index shift, reversal accompanied by negation. Minimize over these and retain each distinct transported triple. Equal least triples must have identical transported sets and membership class (old or new); disjointness is checked by comparing the union size with the sum of sizes. This use of M,t does not allow two panels to use different coordinates on the common cut.

There are 14,475 original D masks and 196 common groups. The old rows give 232,183 minima and 301,059 right choices, the new rows 104,425 minima and 134,913 choices. In each group take the left panel at its minimum using a common coordinate change; the right retains all its relative options. For mixed pairs always put the new panel first. For two new panels put the smaller minimum first, allowing equality and self-pairs. Swapping the panels interchanges the roles of e,g in e+k d,g+j d: the sum direction stays, the difference direction reverses with label negation and index reversal. The residual size list is invariant, including both orders 7/9 and 9/7. Thus no ordered case was dropped.

The former 548,311,510 old-old alignments are not repeated. Every old minimum and every right option comes from the identical old row list by the original rule. The 186 old-group labels, left and right counts and old-old totals are also checked against the archived old-joint.log by D, not by a shifted group number. The old pairing contradiction uses only the two panels, their common axis and the 48-point requirement, not a cut bound elsewhere.

The new check covers 432,325,773 mixed and 100,358,730 new-new alignments. Let A_i,B_j now refer to the aligned triples. On e+g+k d remove A_i+B_j whenever i+j=k. On e−g+k d remove A_i−B_j for i−j=k. Each remaining pool must have capacity at least seven, and the two minima over the respective triples must sum to at least sixteen, also when capacities are capped at nine. Test first cardinalities, then conflicting-difference cliques in each pool. For the last bound use conflict cliques in the union of six pools, keeping the ray tags. Conflicts are:

* differences in ±J in a single pool;
* y−x in (j−i)D for two pools i<j in a triple;
* for a sum candidate x in pool i and a difference candidate y in pool j, either −x−y in A_{−i−j} or y−x in B_{j−i}.

The last tests use both the sum and difference of the physical representatives; subscripts are modulo three. A clique is constructed only by intersecting the conflicts of every member taken so far, so it supplies at most one real label. No sufficiency of these tests is assumed. The counts (pairs, cardinality, all six capacities ≥7, sum of capped minima ≥16, cover ≥48, unresolved) are
```
532684503 293527251 14070204 10069078 0 0
```
The exact fallback thus has no input. This contradicts the two required panels, proving the claim.

## Reproduction

Use Python 3 with assertions enabled, Linux x86-64 with POPCNT and GNU C++17. In the unpacked directory:
```
sha256sum -c SHA256SUMS
python3 -B -S verify.py
python3 -B -S verify.py --sample
python3 -B -S verify.py --full
```
The basic check audits receipts, group counts and an independent seven-coordinate replay: one pair per nonempty increment type per group (338 pairs). It tests the cap formed by the 70 fixed points, both panels' maximum cut sizes and P by actual intersections, all six candidate pools and the greedy cliques from physical lines. The maxima are 20/18 for 10 samples, 20/19 for 154, 20/20 for 174. One 71-point positive extension is a control, not a size-118 witness. The sample mode also builds the entire 41,785,900-byte atlas and runs one in 96 left minima, including the first, with every appropriate right (5,777,326 pairs); full mode then reproduces all 532,684,503 incremental pairs. All native outputs are deterministic and compared by bytes or SHA-256; the large atlas is generated, not shipped. In counts.log the R fields after the row index and stabilizer are new prefix pairs for that row, then cumulative final rows, C attempts, C before partial test, complete D, passing base bounds, no high cut, with K20, with K20 after same-p, final old, final new, cumulative final rows again. In the pair logs after DONE, group number and D come old left/right sizes, new left/right sizes, expected old-old/new-new/mixed pair totals, actual mixed and new-new checked, then the six search counts.

The public preceding raw atlas at c9729be8 is regenerated by its own panels.cpp at arguments 0 101 0; full SHA-256 36da4fcd3addc207804f3cbc6315746cfc5f2f4be1b805eae9006b54e61c07dd. Retaining its lines beginning with `OK ` and their original newlines gives 28,389,436 bytes SHA-256 7078301290c4f646cd07bcc3516e9f96b118939d82180418417cd7c52c492c13. This is the subsequence checked here; the original comparison was also line by line. Nothing is inferred about unmarked hyperplanes of width 43 or about the maximum size beyond the earlier bound.

## Archived verifier

```
printf '%s  %s\n' 75abbdf7c686c6704fd3198b8005a3858ef11683b954118569f001ef8fc7afe5 wide43public.tar.gz | sha256sum -c
mkdir wide43-replay
tar -xzf wide43public.tar.gz -C wide43-replay
cd wide43-replay
python3 -B -S verify.py --full
```
