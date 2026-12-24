# Rank 38: at most nine true Fano lines through any vertex, at most 63 in the graph

Author: Zhang, Yongxian.

All counts below use actual unoriented Fano lines. This is a rank-38 inventory bound for a hypothetical Conway graph, not an exclusion of rank 38 or of the Conway graph. It uses the prior point bound ten and the [ten-point terminal cap three](https://github.com/mxym/math/commit/6786eef540ad554175ca063d707bd6d9d9ea8020). We prove the latter endpoint cannot occur.

## From ten lines to columns

At a common positive root p, write the ten true Fano lines as rows. A column is the subset of row indices using one of the 14 actual negative terminals in N(p). Each row has four ones. Each column has at most three ones by the preceding four-plus-six exclusion. Thus either 13 columns have size three and one has size one, or 12 columns have size three and two have size two. In particular there are exactly two slots of slack from filling all fourteen columns to three.

A triple column must have a row pair also occurring at another terminal: otherwise those three distinct Fanos form the forbidden angle-two triangle on a genuine edge. Two rows can occur in at most two common columns, and never in two columns in the same mate pair. In rank 38 the Gram of the ten actual residue vectors over F7 has rank at most six; its diagonal is zero and its off-diagonal (i,j) is 2 raised to the number of common columns. This uses the fixed orientations with positive value at p.

## Case 1: two triple columns meet in exactly two rows

Fix their row labels to 012 and 013. Their four rows have remaining degrees 2,2,3,3 in the other twelve columns. Enumerate their column multisets (empty columns allowed), checking the overlap, real-square and edge-triangle restrictions. There are 58 multisets and 25 after the swaps 0↔1 and 2↔3. For each representative, generate the actual perfect matchings of fourteen terminals by recursively allocating numbers of pairs between each two incidence-column types, never mating two columns sharing a row. Equal types can be permuted. Also enforce for every row pair with overlap one that a mate links the two private triples, as in the preceding proof. This gives 1,353 representatives: 733 with old Gram rank three, and 620 with rank four.

Each further row is a four-set from the other twelve terminals, since both marked triples are full. Use the full six-dimensional F7 form and conditional physical constraints as in the four-plus-six proof. The only changed slot constraints: maximum degree three, and if current remaining compatible four-sets cannot use some terminals, their unfilled capacity already consumes slack and may total at most two. This is a necessary pruning, not a saturation assumption; it uses the actual ten-row degree sum 40. Equal four-mate-group multiplicity three is disallowed at a ten-Fano point by the previously proved endpoint theorem. Check all remaining lifts and the possibility of choosing joint private negative incidences on the true physical remote labels. The complete seven-level census (root, one extra, ..., six extras) is

    2,059 / 358,929 / 5,516,503 / 1,302,388 / 498 / 0 / 0.

The 2,059 counts branches after any zero-residual split and initial physical matching checks, not additional mate orbits. No signed-field completion or linear solver is needed in this case.

## Case 2: no two triple columns meet in exactly two indices

Equal triples occur at most twice, since two rows cannot have three common columns. A singleton triple (one occurring just once) must be covered by a double column. Distinct such triples need different double columns: otherwise their intersection contains that double. Thus the 13-triple case, having no double columns and odd cardinality, is impossible. In the 12-triple case there are either zero or two singleton triples.

* Zero: all six triples come in twin pairs. Each row already has even degree on those columns, hence the two remaining double columns are identical. There are now seven blocks of two columns. Regard a row as an edge joining its two blocks; the resulting graph is simple, has ten edges, and its vertex degree sequence is six threes and one two. It is connected: every component has minimum degree two, and a component on at most three points would need three degree-two vertices. It is not bipartite, since a part of degree sum ten cannot be a sum of threes with at most one two. Its 7 by 10 unoriented incidence matrix D therefore has full row rank over F7 (a left-kernel value flips sign across each edge and an odd cycle forces zero). The true Gram is D^T(3I+J/4)D: disjoint edges give 1, incident edges give 4, and the diagonal is 7=0. In dimension seven J squared is zero over F7, so the middle matrix is invertible. The Gram has rank seven, impossible.

* Two: denote the two double columns A,B. Each is contained in a distinct singleton triple. Because the other five triples occur twice, the symmetric difference of all four remaining columns must be empty. It follows that the two triples are A∪{z},B∪{z}, and A,B are disjoint, with z outside both (the triples meet only in z). Relabel A={0,1}, B={2,3}, z=4. Each of those five rows belongs to exactly one twin block; the other five rows belong to two twin blocks each. Number the five twin blocks 0,...,4 with z in block 0. Neither A nor B may assign its two rows to the same twin block (there would be three overlaps); none of them may lie in block 0, since z and that row would then have at least three overlaps. Thus each of A,B selects any two distinct blocks among 1,...,4. The other five rows give five distinct edges on the five twin blocks. Enumerate all pairs of such two-subsets and all five-edge subsets of the ten possible edges; keep degree-three blocks and admissible overlaps. The 228 resulting Grams have ranks 7 (24) and 8 (204). This last rank computation uses the original ten actual four-sets and no isomorphism shortcut.

Both cases are impossible. The earlier universal point bound ten now improves to nine at rank 38. Every unoriented Fano has fourteen support points, so 14F≤9·99 and F≤63.

## Reproduction

```
set -o pipefail
python -I twins.py
python -I generate.py 0 25 | COMPLETE=1 node extend.js
```
No downloaded certificate, cached data, numerical library or external solver is used. Ranges 0–5, 5–11, 11–18 and 18–25 may also be run independently (omit COMPLETE); their depth-six counts are all zero.

Independent cold replay reproduced the 228 rank obstructions and all seven level counts, with final zero and exit code 0.
