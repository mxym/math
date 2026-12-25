# Six equitable 333 sets: 37 of 39 double-cover tables excluded, and a two-sided triple-sum obstruction

**Audit correction (2026-12-25): the stated 37/39 exclusion and five-shell conclusion are withdrawn pending corrected certificates.** The previous symmetry reduction used an unsymmetrized two-step adjacency row and checked only representative root cells. A direct symmetric recomputation admits an earlier rejected table at the relaxation level. The exact mother-domain enumeration and the separate 4/5-core independence lemma do not rely on that reduction. No graph realization is claimed.

Zhang, Yongxian

Scope: the [selected rank-42 determinant-49 three-type face and its signed 333 distance spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd). The argument need not assume N=412 or exclude a Fano beyond the restrictions in that source.

For any nonzero neutral field q, suppose q and −q are **both** sums of three centred actual 333 marks r_T=1/3−1_T. Then:

* q must be signed-unit and its squared length belongs to **{22,36,40,50,54}**. In particular both signs cannot occur for any 026, 028, 030, 032 or 034 axis; the 030 exclusion does not require the three individual overlaps to equal five.
* Up to relabelling, the six intersection table has only the two possibilities below. Each necessarily realizes opposite triple sums of square 22 with intersection patterns (3,3,5) and (3,4,4) on the two sides. The second table additionally does so with (3,4,4) on both sides for another axis.
* On the N=412 endpoint with 4,720 signed 026, 2,080 signed 028 and 35,868 signed 030 fields, at most 2,360, 1,040 and 17,934, respectively, are **distinct oriented fields realized as three-mark sums**. This does not bound the total number of triples by those numbers: several triples can realize the same oriented field.

Repeated marks within or across the two triples cannot evade the result. Indeed cancellation gives an exact two-cover of the 99 vertices by six sets. A repeated 33-set would consume all incidences on it, yet any one of the four remaining nonempty marks meets it (distinct marks intersect in ≥3). Thus all six are distinct. A triple sum cannot itself be zero: the three positive 33-sets would have to partition the vertices, contrary to the same pair spectrum.

## Complete signed mother domain

Write n_ij=|T_i∩T_j|. Under a two-cover every vertex is in exactly one of 15 cells labelled by its two marks, those cells have sizes n_ij, and every row of the six-by-six intersection matrix has off-diagonal sum 33. Labels c_i on the eight norm-five residues of the anisotropic plane over F7 obey n_ij ≡4+3 c_i·c_j. The label sum vanishes: the centred sum is zero; dotting it with the marks gives the same congruence on diagonals (33−11≡3 c_i²), so Σ c_i is in their span and orthogonal to their span. The plane and all its lines are nondegenerate. The 16 explicitly enumerated circle isometries and index permutations leave six labelled-multiset orbits. For each, enumerate all choices in J={3,4,5,6,9,10,11,12,13,16,17,18,19,20} with the required residue and row sums. Quotient only by permutations preserving these pairwise residue requirements. This gives **39** tables, from five of the six possible label patterns (one has no table).

## The real fifteen-cell graph certificate

For a vertex in cell w, let h_j be its number of neighbours in cell j. Necessarily h has nonnegative integer entries bounded by the available cell sizes (subtract the root vertex from its own cell). The incidence marginals at the six mark labels are exactly 2 for labels of w and 6 elsewhere, since every mark has internal degree 2 and external degree 6. They force Σh_j=14. The checker regenerates all 15-variable histograms by successively distributing each of the first five marginals. The final label may not need more incidences than all the other remaining labels combined, as the cell types do not include loops. There is no graph-isomorphism assumption.

Let X(w,h) count actual vertices. In addition to the cell populations, for every distinct i,j enforce reciprocity Σ([w=i]h_j−[w=j]h_i)X=0. For i≤j the physical identity A²=12I−A+2J gives
```
Σ (h_i h_j + [w=i]h_j) X = 12[i=j] n_i + 2 n_i n_j.
```
Within a fixed table, average each constraint over the distinct images of its labels under the permutations preserving **this entire intersection table** (use sums, not divisions). This permits evaluating columns at one representative root-cell from each orbit while still checking all possible histograms there; any actual vertex elsewhere has a relabelled column with equal value. Reciprocity rows paired by reversal need only one orientation. The 37 stored integer row combinations are nonnegative on all **323,237** regenerated columns, but have strictly negative prescribed sums (between −29,502 and −128). Hence none of their 37 tables is physical.

## What remains

The open upper-triangular entries are given in pair order 01,02,03,04,05,12,13,14,15,23,24,25,34,35,45:
```
A: 5,4,11,3,10,11,11,3,3,3,11,4,4,4,12
B: 5,4,11,3,10,18, 4,3,3,3, 4,4,11,4,12
```
These are candidates in the named-site relaxation, **not** realized graphs. For every one of the ten unordered 3+3 partitions of each table, the two triple sums are negatives. If the three pairwise intersections on one side sum to s, its squared length is 66+2(s−33)=2s. Enumeration gives exactly the five shells stated above as possibilities. The coordinate of a triple sum is one minus the local occupancy of its three parents; in a two-cover this lies in {−1,0,1}. The 022 partitions up to exchange of signs are checked explicitly by the verifier. Neither the whole six-mark double-cover arrangement nor the whole endpoint has been excluded: in particular this package does **not** promote the six-mark intersection-sum lower bound 110 to unconditional when one of these two tables could give 99.

## A separate graph constraint: overlap four or five has no internal edge

For a pair U,V meeting in k points, g=1_U+1_V−1 is a native charge-three field of square 33+2k, equal to +1 at each point of K=U∩V. For x,y in K with x∼y, both station products g·d_x=g·d_y=13 and d_x·d_y=−5, each d having square 23. Thus g−d_x−d_y has charge one and square **17+2k**. At k=4 or 5 this is the forbidden native 125 or 127 on this face, so K is independent. In particular the [343 inverse bound](https://github.com/mxym/math/commit/0f574a02fe93851949e4350a82c57e94211f2528) only needs its e=0 branch here: its least station-rank lower bound is then 6856396/217361>31, so the limit of twelve splittings remains valid. The simple independence observation also excludes the e>0 variants from earlier conditional 4/5-core inverse price tables on this same face. It is not an assertion for an unrestricted strongly regular graph without those two missing native shells.

Replay from this directory: `python3 -I -B verify.py`. Only the standard library is needed; no external solver, floating point or randomness participates in verification.
