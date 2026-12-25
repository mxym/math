# A neutral 016 is never a difference of two true 121s; rank-free terminal multiplicity 3/2/1 without 018

Zhang, Yongxian

**Unconditional theorem.** In any hypothetical SRG(99,14,1,2), no two true 121 fields in the same orientation (sixteen positive and five negative sites) have ordinary squared distance 16. This complements the [all-rank exclusion at squared distance 14](https://github.com/mxym/math/commit/b5820232372cadf24e81aeecb7bbff67684f1d2b). Squared distance 18 is not excluded here on graphs containing a true 018.

**Physical consequence.** At any rank **without a true 018**, fix an unoriented true 028 f with five edges inside each signed shore. The total number of genuine radius-fourteen co-positive 337 exchanges on f, **over every positive pair**, is at most **3, 2, 1**, respectively, when f has zero, one or two internal degree-two junctions. This applies equally to native and nonnative f. It closes the entire rank-38 seven-family terminal five-record case (and four-record case), not the seven-family face or all 028 axes. An actual E5 axis is not asserted to reach any ceiling. No graph existence/nonexistence conclusion follows.

## The last two real 121 support boards

With different negative edges the [rank-free 29-site compression](https://github.com/mxym/math/commit/99ee9fa7faba7b38523305afa71c2ed19bc16749) gives 23 labeled necessary support boards. It eliminates 19 by exact integer prices, and pairs 0 with 3 and 1 with 2 by explicit sign swap and relabeling. The base generator, prices and independent replay are included here unchanged. No optional spectrum filter is used.

Fix either of boards 0,1 on the core C of 29 vertices. Every original station outside C has a footprint m=N(v) intersect C in the base list. Knowing m, the exact number of common neighbors of v and a core point i still outside C is
```
D_m(i)=2−[i in m]−|N_C(i) intersect m|.
```
These values are nonnegative by the peripheral check in the base paper. Suppose now that a **real thirtieth station** v has a specified currently surviving m. Remove its column once from the base right-hand side. Each other station w outside C with footprint s is either a neighbor or a nonneighbor of v.

* If w misses v, require |s intersect m|≤2.
* If w neighbors v, require |s intersect m|≤1. Also require D_m(i)>0 for every i in s and D_s(i)>0 for every i in m. Indeed w itself uses a common neighbor slot for v,i in the former case and v uses one for w,i in the latter case.

Keep the old population, remaining degree and remaining codegree rows, now on the remaining 69 stations. Add one row requiring 14−|m| neighbors of v outside C and, for every i in C, a row requiring D_m(i) of those neighbors also to touch i. Only the neighbor copy of a column contributes to these extra rows. All the rules are necessary for an actual graph and are purely combinatorial. Even when s=m the other station is still allowed wherever the intersection and capacity checks allow it. No assumption of distinct footprints is used.

Each pinned system listed in a round has an integer row price with strictly negative target and nonnegative value at every regenerated column. Its tested footprint therefore cannot occur anywhere in a completion; all such footprints are deleted at the end of that round. The final unpinned old system also has a strict integer price on the reduced list. The two residual boards are thus impossible. The checker recreates the full column universe at every stage; it does not assume a particular completion or LP solver output.

Finally, if two different 121 fields have the **same** negative edge, center them at their common edge-reflection midpoint. Their centered directions z,z' have squared norm 12, so squared distance 16 requires z·z'=4. The [same-edge angle-four exclusion](../2026-12-21-cost21-angle4-excluded/README.md) already rules this out at every rank and without any absence. The two partners of one reflection pair have distance 48, not 16. Together the two edge cases cover all pairs.

## Universal consequence for a five-edge 028

Use the [rank-free terminal transfer](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5) and [at most one junction on each shore](https://github.com/mxym/math/commit/8d1d62d875340f2e2c2cfde8c10696f8ef29d793). The 71-site exterior representative x of each unordered 337 exchange has 2 positives and 21 negatives. The associated true 121 is c=x+2−t there, where t=d_S=d_T on the exterior of f. On a shore c is 1 minus internal degree. Distinct exchanges on the fixed physical axis yield distinct records; their x and c pair differences agree, including their squared distances. Norms below 14 cannot occur for a nonzero integral neutral; at norm 18 every such neutral is signed-unit. Therefore throughout the no-true-018 case each half squared distance r is at least ten, by the theorems at 14 and 16.

For convenience recall exactly the unconditional *projection* portion of the [common-radius calculation](https://github.com/mxym/math/commit/8cf4c8f8bd10cf2ef86e3c2c3ce04c1b0493ba91); the seven-family Fano counting portion there is not invoked. With w the total neighbor count in the 8+J isolates, project away the common responses to 1,t,w. All squared radii are at most V_J=4402/587, 22209/3320, 97980/16411 for J=0,1,2. Pair distances are unchanged. For n records, sum over their pair radii is at most n²V_J/2; in particular an individual r≤2V_J. For J=0 four records would cost at least 60, but 8V_0<60. Thus at most three.

For J=2 two records would require 10≤r≤2V_2<12. A neutral difference with square 20 or 22 cannot have any double value (subtracting the corresponding signed station vector would yield a charge-one cost below 21), so the two c fields never have opposite signs at a site. But they already coincide nontrivially on ten positive isolates and two negative junctions, giving c·c'≥12, whereas c·c'=21−r≤11. Thus at most one.

### The integer obstruction at one junction

For J=1, with s=1,u=0 after choosing the junction shore, let a=0,…,4 count opposite-side isolates adjacent to that junction. For three records the common-radius sum bound permits only a=4 and all three r=10: the five ceilings V(a) are checked individually, and 30≤9V(4)/2<31 whereas 9V(a)/2<30 at 0≤a≤3.

Set y=x1+x2+x3. Then y is integer-valued with y²=147 since each x_i²=23 and each x_i·x_j=13. The shared observations give (y·1,y·t,y·w)=(−57,−54,−54). The upper Gram for (1,t,w) at a=4 is
```
 71 120  90
120 224 176
 90 176 194
```
where only the last diagonal may be smaller. Thus for L(t,w)=−753/166+(17439/6640)t−(231/415)w,
```
sum_V (y−L(t,w))² ≤681/3320 .
```
This follows directly by expanding with that upper Gram; the given coefficients solve its linear system with right-hand side (−57,−54,−54). At t=0 necessarily w=0, and the squared distance of L(0,0) to the nearest integer already exceeds the entire budget. Thus no exterior height zero is possible. As the 121 transfer gives t≤4 and n0+n3+3n4=3, sum t=120 and |V|=71, the number n2 of height-two sites is 43 or 46. At t=2, w is in 0,…,4. Each value other than 3 has squared distance to the nearest integer strictly greater than 1/40. Hence at most eight height-two sites can have w≠3. The others alone contribute at least 3(43−8)=105 to sum w, larger than the exact total 90. No such triple exists; J=1 has at most two records.

Run `python3 -B verify.py` (Python standard library). The original Fano/different-edge and older same-edge theorems are cited as stated; no graph construction is presumed. The new different-edge and terminal calculations use no floating-point logic on replay.
