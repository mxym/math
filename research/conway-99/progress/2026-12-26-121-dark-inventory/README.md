# Actual dark-deck compatibility of any two square-marked 121s

Zhang, Yongxian

This is an exclusion of possible *joint local inventories*, not of an entire branch. Fix any physical square in an SRG(99,14,1,2) in the setting of the [physical square template](https://github.com/mxym/math/commit/f380bd84d83d12f2bb85d670dd3355fbcf953564), e.g. the no-018 branch. Take two distinct 121 receipts at this square, on either or both positive diagonals, in either role. Their extra main tips are distinct. For each receipt partition the 51 vertices D that miss all four corners into five classes U,B,L,T,O of sizes **2,1,4,4,40**, respectively. Of the 42,812 possible ordered 5-by-5 integer intersection tables with these margins, at most **1,637** are compatible with the following necessary physical incidence conditions. This does not assert that any of the 1,637 occurs in an actual graph. The class ordering as well as the output table order are fixed in the attached verifier.

Write p for the positive main corner, x for the positive isolated opposite corner, P for the extra main tip, f for the original and f'=d_p+d_P−f for its reflected coedge partner. In D, U consists of the two other isolated positives. B is the single negative adjacent to both of them. L is the four negative leaves adjacent to P; each sees exactly one member of U, two at each endpoint. These are all nonzero f entries in D. The reflection has the same main edge pP and swaps signs of the six nonwing darks (relative to that *edge*), in particular U becomes negative and b∈B positive. To count P's neighbors in D directly, N(P) has p and its mate/cap at p; exactly two in the normal x-wing (the common neighbors of x,P, both negative); exactly one in each negative normal wing (for a negative corner c, p is already a common neighbor of P and c; the other is the unique exterior pair label of P,c relative to p). No square-edge cap adds a further neighbor: the p-caps are already p-neighbors on other mate axes, and an x-cap as another x-neighbor of P would be zero in f rather than negative. Thus eight remaining neighbors of P lie in D. Four are L; let T be the other four. They are zero in f and negative in f'. At a D site (f,f') is accordingly (+,−) on U, (−,+) on B, (−,0) on L, (0,−) on T, (0,0) on O. In particular L∪T is the actual D-neighborhood of P.

**Necessary root tests.** For one source, the following intervals bound the four neighbors-within-class counts at an actual D vertex of type u. The displayed entries concern U,B,L,T in that order:
```
 U : 0, 1, 2, 0
 B : 2, 0, 0, 0..2
 L : 1, 0, 0, 0..1
 T : 0, 0..1, 0..1, 0
 O : 0..2, 0..1, 0..2, 0..2
```
All cross exclusions use either the proved U/B/L incidences or independence of original/reflected negatives. In particular U and T are both negative for f', while L and B are both negative for f. The combined L,T count is at most one for u∈L∪T, two otherwise, because it counts common neighbors of u and P inside D. Every D vertex has 6 to 10 neighbors in D: with each of the four corners it has exactly two common neighbors, and any outside neighbor lies in one or two corner neighborhoods, giving 4 to 8 distinct non-D neighbors.

For a table M, remove one copy of a prospective occupied cell (i,j). Choosing the neighbors in D of that vertex gives an integer subtable bounded above by the remaining cell counts; its two marginals obey the two appropriate rows above, with combined and total bounds. This is just bipartite integral flow with lower/upper bounds (a group bin for L+T on each shore). If any occupied cell admits none, discard M. The independent rows are only necessary; no global graph feasibility is inferred. 8,149 tables survive this first pass.

**Joint symmetric graph test.** Canonically label each member of the union of the two eleven-point marked decks by its pair of class labels and its index within that cell: at most 22 vertices. Include both distinct main tips P,Q, with their exact adjacencies to D, and omit the P-Q link (deleting an actual edge can only relax the upper-codegree tests). For each of the labeled vertices and each source impose exactly the four class bounds and the L+T cap above. These groups exhaust their classes even though O∩O vertices were omitted. Search for undirected edges meeting these bounds and the SRG upper codegrees (≤1 for adjacent, ≤2 otherwise). Upper saturation forbids remaining edges and lower saturation forces them. Any actual pair has a permissible restriction: in this pass the graph is not asked to include the global neighbors in O∩O; no positivity or lower codegree condition uses P-Q. At a branch on an unmet lower quota, split on an undetermined edge in that quota. Once all lower bounds are met omitting the remaining edges witnesses feasibility of this relaxation. Timeouts would be retained as open; none occurred. Of 8,149 tables **6,512** fail the joint test, leaving **1,637**. Partitioning by k=|(L∪T)∩(L'∪T')| gives 150, 518, 969 tables for k=0,1,2. No negative or duplicate data for hidden graph vertices have been assumed.

For an analytic check, let R=U∪B be the actual three-vertex path and E be its eleven-site deck. A foreign primary can neighbor at most two members of R, since otherwise it has two common neighbors with the middle of the path to which it is adjacent. If u=|R∩R'|, the physical bound
```
 |E∩E'| ≤ k + u + 2 min(3−u,2) ≤ k+5
```
holds, with equality at the second inequality only for u=1. Hence seven shared sites need two common dark primary neighbors and one shared path site. For all four-color counts see the complete table export; this statistic strictly distinguishes deck overlap from the four-leaf overlap.

Replay: `node verify.cjs` (standard Node only). `node verify.cjs --emit-tables` outputs the full ordered JSON list of 1,637 surviving tables. Both enumerations are integer only. For using the output on a mixed signed diagonal, `[0,1,2,3,4]` means `[U,B,L,T,O]`, and table entry (i,j) always refers to the same physical vertex, not two independently sampled source templates.

Independent Node cold replay: PASS, 42,812 → 8,149 → 1,637 with zero inconclusive nodes.
