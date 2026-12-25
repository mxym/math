# No actual nine-site path is shared by two 333s on the N412 unique-extra endpoint

Zhang, Yongxian

Use the same selected rank-42 determinant-49, no-Fano, G335=G444=0, N=412, (M,S)=(0,1) endpoint as the [previous complete graph-shape price](https://github.com/mxym/math/commit/a2d7be150ca79314b5b9e662d559f68e66e37dd5). Support is contained in {026,228,230}, with the pinned native raw absences. No statement here is made on the other endpoint or all ranks. We add **actual external graph-site constraints**, not further tests on a single combination of two 333 fields.

**A physical simple path on nine or more vertices belongs to at most one true 333.** Even if the path would close up on itself, no shared cycle of length ≥6 is possible by the [previous common-cycle theorem](https://github.com/mxym/math/commit/84ae95df1f2434d7fe2a0ece84136174943a9ad2). At overlap 17, a shared square must have the other thirteen common points all isolated; in the whole graph there are at most **6+2σ** such unordered pairs, where σ records whether the unique edge on the negative shore of s has a positive triangle tip. This improves the earlier bound nine.

The verifier excludes 166 distinct abstract common-support shapes. Each exclusion is an explicit integral linear price checked against the entire permissible outside-site domain at that shape; one negative total cannot be paid by nonnegative multiplicities. The exact remaining *necessary* numbers and separate maxima of edges, centered wedges, largest path-component order are:

|overlap|shape count|edges ≤|centered wedges ≤|path order ≤|
|--:|--:|--:|--:|--:|
|3|3|3|3|2|
|4|1|0|0|1|
|5|1|0|0|1|
|6|3|2|0|2|
|9|6|3|1|3|
|10|7|3|2|4|
|11|9|4|2|3|
|12|10|5|2|3|
|13|15|5|3|5|
|16|32|7|3|5|
|17|42|8|4|6|
|18|52|8|5|7|
|19|66|9|5|7|
|20|93|10|6|8|

A surviving formal shape need not occur. On overlaps 17/18 a longest P6/P7, respectively, is accompanied only by isolates. At overlaps 19 and 20, a longest P7/P8 can have at most one additional disjoint edge; all other components are isolates. None of this excludes the entire N412 endpoint.

## The finite physical mother domain

Fix actual T,U with intersection K, |K|=k, and its induced simple graph H. Its admissible abstract forms H come from the full earlier checker, included unchanged in previous.py under the previous SHA-256. An external point y is either in exactly one mark (single, cell B; orient by swapping the two original marks so y∈T) or in neither (cell O). Write X=N(y)∩K and c=1 or 0 to mark B or O. Then |X|≤2 in B and ≤6 in O. For every i∈K the common-neighbor rule implies |N_H(i)∩X|≤2−[i∈X], since y≠i; when i∈X this also forces X to induce a matching and isolates.

We add actual-field tests for **each** such candidate. For any S⊆K with t=|S|, e=e_H(S), j=|X∩S|, consider V=D_S+l d_y+a t_T+b t_U with a,b∈{−3,…,3}, l∈{−2,…,2}. Write d=6−7c and d'=6. Charge and square before folding are
```
 C=t+3(a+b)+l,
 n=2t²+21t−14e+33(a²+b²)+2kab−2t(a+b)
     +23l² +2l(2t−7j+ad+bd').
```
Indeed d_y·D_S=2t−7j, d_y·t_T=d, d_y·t_U=d'. After adding f·1, f=floor((C+4)/9), the charge and square become C−9f, n−22Cf+99f². Its coordinate at this *actual* site is −j−ac+3l+f. Its products with t_T,t_U become 33a+kb−t+ld−33f, ka+33b−t+ld'−33f. The checker applies the previously pinned integer floor and short-shell absences to the folded field. Coordinates at a 123 are −1,0,1,3 in the positive-charge orientation (a station or the extra s). The true 022,026,030,032 are unit; for a double subtract the matching signed station and obtain the forbidden 17,21,25,27. Absolute coordinates on a 028 are ≤2 (a triple gives a shorter impossible field). At 333 use the negative-indicator, the complete true pair-intersection spectrum and identity at 33, including the physical value at y in the identity case. At 022 both true 333 products have magnitude ≤8 as in the previous proof. Finitely many tests may fail to detect other impossible sites; they cannot remove a genuine one.

Every tuple (t,e,j) from a fixed X is computed by all subsets in each path/cycle component of H and exact Minkowski addition of their tuple sets. At fixed k the expensive site tests depend only on (t,e,c,j). No sampled subset is substituted for an actual root. It is enough to run this test when the price on X would otherwise be negative.

## True row totals, and why orbit compression is valid

There are 66−2k singles and 33+k off-union points. For i∈K of internal degree d_i these two classes contain 4−2d_i and 10+d_i neighbors, respectively. For every distinct i,j∈K the number of exterior points in both neighborhoods is
```
  2−[ij∈E(H)]−|N_H(i)∩N_H(j)|.
```
All are true graph identities. To make a shorter price, **sum** all individual vertex rows within each isomorphism orbit of a single marked position, and sum all individual pair rows within each orbit of an **unordered** two-position subset. Accordingly an exterior X pays one unit in its population row, one for *every* position i∈X in its own cell's row, and one for *every* unordered {i,j}⊆X in the corresponding position-pair row. There is no root-dependent term attached to only one endpoint of an unordered pair; the coefficient and RHS are provably invariant under every relabeling of H.

Orbits of marked subsets in a path are obtained by reversal; in a cycle, by rotations and reversal; identical components are sorted. The checker generates every exterior X up to exactly these permutations. Any actual labelled X maps to a tested representative without changing any coefficient or any triple (t,e,j) being tested. In particular this is not an assumption that the full unknown graph, or the unknown population of its exterior sites, is invariant under automorphisms of H. It is merely equality of the proven test for isomorphic labelled subsets. A price valid on all possible points cannot have negative total. For the 166 negative prices in prices.json the numbers of exterior-orbit columns and potentially negative ones before the graph/field rejection are 117,877 and 6,329.

## Strengthening the physical square price

At k=17 the sole formal shape containing C4 that survives these 166 prices is C4 disjoint from thirteen isolates. The earlier [square inverse](https://github.com/mxym/math/commit/a2d7be150ca79314b5b9e662d559f68e66e37dd5) shows that the four omitted negatives are the four tips of the square edges, that the square itself consists of zero sites of s with no positive neighbor, and that distinct such squares are vertex-disjoint and determine distinct pairs. Since the thirteen included negatives are independent, at least one of the two endpoints y,z of the unique negative-shore edge must be among the four tips. At y its 14 neighbors are its negative partner, three positives, and ten zeros. The neighbors pair into seven adjacent pairs. If σ=0, the partner is paired with a zero and the three positives with three other zeros (positive shore independent). Only three entirely-zero pairs remain. If σ=1, the partner is paired with a positive, leaving two other positive–zero pairs and at most four entirely-zero pairs. Thus y can cap at most 3+σ square edges, likewise z; no single cap slot pays for distinct squares. Summing gives the claimed 6+2σ.

Run `python3 -I -B verify.py`. Standard library only, no LP solver, floating point, archive or internet; prices were discovered with a numerical solver but are strict integers exhaustively replayed here. Counts after the sieve are not claims of realizability.
