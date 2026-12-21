# At most 33 antipodal height-four axis signatures at one root

Zhang, Yongxian

Use the height-four 020 axis packing [already proved](../2026-12-21-short-height-four-axis-packing.md): at one root a field corresponds to four of seven link axes, with one sign per axis; identify antipodal sign patterns. No two different signed four-axis patterns share a signed triple, with the sign of a triple also taken modulo simultaneous reversal. Thus the abstract problem has 35 triples of axes, four sign classes per triple, and each selected four-axis pattern uses four of these 140 slots. The elementary bound 35 can be sharpened to **33**. This is an upper bound, not a claim of attainability in a Conway graph.

## Multiplicity on the unsigned four-axis sets

Let x_B be the number of selected sign patterns on the four-set B, and d_T the number of missing sign classes on the triple T. Then
\[
   \sum_{B\supset T}x_B=4-d_T,\qquad \sum_Td_T=4(35-m),
\]
where m is the number of patterns. Identify B with the complementary triple U. The incidence matrix W has entry 1 for disjoint triples T,U. Its inverse depends on intersection size and has values (3,−1,1,−3)/12 for intersections 0,1,2,3, respectively. Indeed if T is the row triple and T' the index of an output column, its complement has r=3−|T∩T'| sites of T'. Summing over the four three-subsets U of that complement gives r times the value at r−1 plus 4−r times the value at r. For r=0,1,2,3 the sums are respectively (4·3, 3+3·(−1), 2·(−1)+2·1, 3·1−3)/12, i.e. 1,0,0,0. The constant occupancy c=1 on all four-sets is the solution when no slots are missing.

For m=35, therefore, exactly one sign pattern occurs on each four-set. For m=34, the deficit sum is four, and the inverse gives x_B∈{0,1,2}: the numerator of x_B−1 has magnitude at most twelve and is a multiple of twelve. Having x_B=2 would require all deficit concentrated at T=B^c, since only there does the inverse entry have numerator −3. But for a complement triple U' meeting this T at one or two sites, the same deficit would give numerator ±4 in x_{(U')^c}−1, impossible. Consequently for m=34 exactly one four-set B0 is empty, every other four-set has one pattern, and the only missing sign classes are one on each of the four triples of B0.

These four missing sign classes can all be filled by one pattern on B0. Fix a pair i,j in B0 and look at the graph on the other five axes, putting a negative edge xy exactly when the selected sign pattern on {i,j,x,y} gives opposite signs at i,j. The only missing four-set omits the edge between the two other elements of B0. At each of the three other vertices the negative degree is two, because the four sign classes on the triple {i,j,x} are complete and exactly two give opposite i,j signs. At the two exceptional vertices it is two minus the negative indicator in that missing triple sign class. The parity of the degree sum shows that the two missing triple sign classes give the same relative sign at i,j. This holds for all six pairs in B0. Consequently the four missing triple classes are consistent on their shared pairs, and define a sign pattern on B0 (fix one sign, use its three pair ratios, and the triples containing it verify the other ratios). Inserting that pattern would make m=35.

## Exact exclusion of m=35

Fix the triple {0,1,2}. All its four sign classes are used, in its four different four-set extensions. Permute the four extension axes 3,4,5,6 so that the patterns on {0,1,2} follow the order (0,0),(1,0),(0,1),(1,1) of the two signs relative to axis 0. Independently flip each extension axis to make its sign agree with axis 0 in that extension. Permuting axes and flipping one chosen sign coordinate in every pattern both preserve the problem. Thus the following four rows are legitimate simultaneous normalizations, not restrictions on other blocks.

The checker is an exact-cover enumeration with one column for each of the 140 signed triples and one for each of the 35 four-sets. Each row is a true signed four-set, encoded by its four signed triple slots and its unsigned support slot. At each step it branches on every remaining row through an uncovered column of minimum candidate count. A missing column has no branch. The selection removes exactly the rows sharing a covered slot, so the enumeration cannot miss a packing.

Run `python3 verify.py` (standard library; `int.bit_count` required). The independent replay agreed that no normalized cover exists and that exactly 472 search states are visited.

Thus neither 35 nor 34 can occur abstractly. Each root has at most 33 unoriented, or 66 oriented, height-four independent 020s. Their graph-wide oriented count is at most **6,534**. On the last six-type rank-38 face with no 228, the exact 11,930 total 020 lower bound forces at least **5,396** oriented 020s without height four.
