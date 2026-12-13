# A 19-pencil bound for widths 52–54, and exclusion of width 54

Author: Zhang, Yongxian.

If a 118-cap exists in PG(6,3), its maximum hyperplane width must be **52 or 53**. This does not exclude those cases. We give a local result also for the remaining two widths:

* For any hyperplane H of width 52, 53 or 54, each actual 19-point four-space in H has **all three other incident hyperplanes of width at most 42**.
* For H of width **54**, each actual 18-point four-space in H has all three others of width at most 43. This second calculation needs a full 36-point leading bank and is not applied below 54.

Width is the number of selected points. All dimensions are projective. Commit references refer to mxym/math.

## I. Common conventions and prerequisites

Use 6bdf9d318cfc8b77e4abdde30f68d61b268818d6 for the solid (three-space) bound eight and maximum width at least 52, and 17b035f236983395efd6bd4d7e5c854f4063c21c for maximum width at most 54. The latter also proves that on a given punctured Hill 19-cut **any** member of width ≥43 has its entire exterior bank in a signed translate of the 36-set A of that same chart. In particular a 43-member is allowed to have internal 20-cuts. The Hill containment hill44 and intact 20-cut transfers commoncut at add49445486c2b428dcb3683525174fd72d747e7 are used for width ≥44.

H lies in a 56-point Hill parent B. The parent four-space sections have widths 11 and 20. For any 20-section fix its chart in V=F₃⁵: the twenty projective points k_j, the forty signed representatives Ω, and the affine 36-set A from this one parent. The checked maps at 214d7cec3210e05c0e0932c12b3f656564011760 cover all 308 such sections and preserve A up to sign and shift, giving the Delta or Gamma chart. Both native programs read the same sorted trit-index tables, reconstructed from the six-coordinate model by verify.py.

Write p for the number of missing directions in the given cut, p=1 or 2. At p=1 or at p=2 with the further transfer proved in §III, the two designated banks in homogeneous coordinates (v,s,t) can be written on e=(1,0) and f=(0,1) as A minus R and A minus S. Indeed each transverse generator absorbs a sign and a shift and these choices extend the chart on the common cut, without moving the directions independently. On the two other rays e+f and e−f write C,Z for the actual label sets. Their order is not prescribed. With r=|R|, s=|S| and b=r+s,

    |C|+|Z| = 118−(20−p)−(72−b) = 26+p+b.

Whenever b<36, a shared leading label forbids 0 in Z. Set X=Z outside Ω, Y=C outside −A. Missing reference directions are never used as actual cap points.

## II. A true 19-cut inside H of width 52 through 54

Suppose another member has width ≥43. Both banks are in the same chart, r≤3 (since this H has width at least 52), s≤12. Neither remaining member can have width ≥43: otherwise three signed parents lose in total at most 3+12+12=27. Use only the **three-bank first-cover computation** of signed119 at add49445 (SHA256 15ed61d2074ef89f1daad966a9391e76da7c31a6ab003f7a04066d3b61ec6b8b). This computation considers all sign/shift types with individual upper limits 13 for Delta, 12 for Gamma and total budget 32; it does not refer to the common cut or ambient cardinality. Every cover would contain a first-cover leaf. There are none for Gamma and the smallest for Delta has size 30. This argument uses neither a threshold from its original statement nor an assumption about the fourth bank.

Thus |C| and |Z| are at most 23 and each is at least b+4. For the **sum** side apply the exact local result FRACTION.md at 19890b62fd7ad0171e12eef5e971ffc4e2f6e177: one puncture, b≤19, both remaining sizes ≤24 force |X|≥7. It needs no individual bounds on R or S. We do not apply that archive's difference-side conclusion (which assumed both sizes of deletion sets at least seven).

### New difference-side parameters

x54.cpp uses the difference recursion of HOLES.md there with the following replacements. It permits either leading-bank order: max(r,s)≤12, min(r,s)≤3 and b≤15. **There is no imposed lower bound on b.** Each x∈X forces deletion of one endpoint of every edge a_i−a_j=x in the two leading banks. A checked bipartite matching of m such edges requires b≥m.

As in the earlier recursion, X is drawn from all 202 nonzero labels outside Ω, including the two extra centers in Gamma. For each prefix of d selected labels, forbid affine zero triples. A difference along a reference direction forces that direction to be the unique puncture; distinct forced punctures are impossible. For each possible puncture, count an upper bound on compatible old labels Z∩Ω:

* Forbid a label that differs along a true direction from a selected x, or completes a zero triple with two selected x. Each true direction contributes at most one of its remaining endpoints; both signs of the puncture are allowed.
* For x=u+v with u and v signed endpoints of distinct true directions, those two axes cannot both contribute: +u,+v are individually impossible by differences, and −u,−v together complete a triple with x. Apply this discount only on disjoint active axes. When needed test the signed endpoint graph for an independent set of the required size, forbidding opposite endpoints on true axes and pairs completing a triple. The stable routine partitions by conflict cliques and branches on each choice from one clique or skipping it. Failure at size n gives an upper bound n−1, not an assumption of equality.

Take an upper bound η over the punctures, or reject if no puncture works. For a completion, |Z|≥m+4. Thus at least max(7−d,m+4−d−η) further X labels are needed. The earlier hard minimum 14 is gone. A failure to achieve an endpoint threshold in a prefix remains an upper bound on endpoints of any completion, not necessarily on future greedy estimates. At d≥7 with d+η≥m+4, consider **exactly** this X. Then b≤min(15,d+η−4). Branch on an uncovered row: delete it or delete all its remaining neighbors. Prune only by the symmetric size bounds, the total budget and uncovered disjoint edges. This covers every feasible superset.

If a partial cover R₀,S₀ reaches a leaf, the number of required C labels is at least 27+|R₀|+|S₀|−min(23,d+η). For each possible y, force any row −x−y and column x−y that belong to A, and pay also for the disjoint uncovered pairs a_i+a_j=y. This only checks labels individually. In fact no cover leaf reached this stage. A rejection for exact X never rules out larger X without continuing the prefix search. At d=23 there is no larger X.

The checked chart actions, rank pruning of first pairs and triples and sign reversal under leading-ray exchange are unchanged from 19890b62. To recall the coverage: each verified permutation a↦La+t on A with L preserving the twenty directions sends x↦Lx and carries the missing point with it. Exchange gives x↦−x and preserves all the stated bounds. Choose the lexicographically first image of the sorted X under these operations (the order is the fixed edge-count order). No pair in the chosen X may map to a smaller first pair, nor any triple to a smaller first triple. This is all that is used to prune. The code verifies the physical affine actions on the whole space.

### Results and an independent exact-prefix control

The four runs use the same source. Pilot intervals [0,3) were complete searches on those intervals and the remainder starts at 3; all four runs ended with exit 0 and no cutoff.

| Chart | [0,3) expanded | Remaining interval | Expanded | Total |
|---|---:|:---|---:|---:|
| Delta | 3,385 | [3,145) | 109,584 | 112,969 |
| Gamma | 2,061 | [3,32) | 23,003 | 25,064 |

The sole exact-X cover call has d=7, X=(37,38,93,96,45,165,168), budget 14. Independently audit.py checks all punctures by literal differences/triples; the maximum number of endpoints is 11. It exhibits a 37-point partial cap (19 cut + 7 + 11) in seven coordinates, not an ambient example. Either orientation of the 39-edge board requires at least 23,20,17,15 columns respectively when zero through three rows are permitted, by direct enumeration. This verifies the one cover rejection independently.

## III. A true 18-cut inside an H of width exactly 54

The two deleted points of B are both in the parent cut, so the H-bank is all A. A second member of width ≥44 would lie in a Hill parent whose cut also has width 20. To identify its two missing directions, audit.py takes every pair deleted from the literal chart, enumerates all possible additions in PG(4,3), omitting the 18 points and both further points of every secant, and rejects any point in an already full eight-point solid. In Delta the numbers of candidates before this last test are 2 in 150 cases and 3 in 40; in Gamma they are 4 in 180 and 3 in 10. After the test **exactly the original two directions remain in each of the 380 cases**. They work together because the original 20-set is a cap with solid bound eight. Thus both parent cuts are identical. Apply the intact transfer to the second parent on this common chart. Its actual bank of ≥26 labels is in A after the allowed shift/sign; s≤10.

Use the projection loss argument of 7237e9652988783c4aedfa0d4dd2bd7654dd584b from the external point (0,e−f). There are 56 reference fibers each of capacity two, so t=|X|+|Y|=6+L≥6 with L the total loss relative to 112. An exterior label therefore exists and the ten disjoint Hill secants through its image each cost a unit of L: the lifted plane holds at most four cap points. Thus t≥16. At most s old C labels −a are possible because each requires its column a absent. As |C|+|Z|=28+s, it follows that t+|Z∩Ω|≥28.

u18.cpp tests these two inequalities for **all puncture pairs at once**. The low 36 bits of a mask mark required column deletions, the next 20 bits mark directions that must be punctures, and bit 60 is a conflict. The union of requirements must have at most ten columns and two directions. A selected x∈X forces every column a with x+a∈A; y∈Y forces every column a with y−a∈A. A pair on one ray differing along a reference direction forces that direction missing. A cross-pair forbids −x−y∈A and otherwise forces the column x−y if in A. Every step follows by adding or subtracting the representatives in §I.

For remaining old Z labels first ban the signs z with −z−y∈A for a chosen y. The number of directions with some remaining sign, **plus two**, is an upper bound R on their total: only on missing directions can both signs be present. This bound is independent of which two directions are actually missing. The recursion retains all lower tags compatible with the current prefix and the two mask budgets, using the same ordered traversal as 7237e965. It prunes when the number already selected plus remaining tags cannot reach max(16,28−R). This target is monotone along a path. Reaching it would print OPEN and stop; both full domains ended normally without reaching it (maximum visited depths 14 and 3).

## IV. Energy contradiction for H of width 54

As in dbf4d5e5e8bd754592e55d71c354d247de6a65ba and 17b035f2, set H at infinity, n=64, and E(p)=|∑ω^(p·v)|² over the n outside affine vectors v. Sum once per projective normal. In this paragraph p is a normal, not the puncture count. The signed representatives of B transform to 4 or −23 on the 20- or 11-section normals. The count of exterior differences in those directions is nonnegative (a deleted direction is not a point of H). Thus, by inversion and Parseval, the energy over parent 20-section normals satisfies

    E20 ≥ [23·64(729−64)/2−56·64²]/27 = 9,632.

The four kinds of normals in order are intact Delta, intact Gamma, one point missing, two missing. The three other widths are capped respectively by 42,43,42,43. For the first two these bounds are from 439091f0e39dec87f5ff8bc831d27db9673be92f and c94f2d71dd0e4b50194f9213b4312c035bc2cb29 with the solid bound eight; the last two are §§II and III. Subtracting the actual cut width gives bucket caps c=22,23,23,25. Hence E(p)≤(3c−64)², respectively 4,25,25,121. For **all** 1,540 missing pairs, direct incidence gives:

| Number of pairs | Normal counts | Energy at most |
|---:|:---|---:|
| 1,260 | 102,24,144,38 | 9,206 |
| 280 | 108,18,144,38 | 9,080 |

Both contradict 9,632. No maximum-width hypothesis is required to exclude the particular width-54 H.

## Replay

In a clean directory using Linux x86-64, GNU C++17 with POPCNT and Python 3.10+:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py
    python3 -B -S verify.py --full

The quick check includes both independent finite audits, checks the X intervals and the control, and injects a dump immediately before the u18 traversal for a seven-coordinate check of its initial masks, 79,003 and 83,436 pair interactions and all old-sign drops. It checks two physical partial 81-caps per chart. Full mode also builds the two unmodified sources and compares every byte of all six original stdout captures (exit 0). rest.receipt is the launcher record for the two X remainders only. For X the arguments are chart index, total budget 15, split 7, first root inclusive, last root exclusive and cutoff 2,500,000. For u18 the argument is 10. All used inputs and local sources are included; the previous sum-ray and chart theorems are cited dependencies, not regenerated here.

## Archived verifier

```
printf '%s  %s\n' 3eb6d8578ee162cc029c5fd424494feaae4d43005e8ae70147d7f0b3bac57a1d h54final.tar.gz | sha256sum -c
mkdir width54-replay
tar -xzf h54final.tar.gz -C width54-replay
cd width54-replay
sha256sum -c SHA256SUMS
python3 -B -S verify.py --full
```
