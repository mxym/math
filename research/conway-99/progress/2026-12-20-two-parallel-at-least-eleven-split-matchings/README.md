# Two six-grid triangles require at least eleven split prism matchings

Research progress, 2026-12-20. Zhang, Yongxian.

In the common-grid case of two distinct six-grid triangles, at least eleven of the twenty-five matchings between their exterior sets of five prisms split a vertical pair. This is necessary, not a construction or a solution of Conway's problem.

The [preceding result](../2026-12-20-two-parallel-at-least-ten-split-matchings/README.md) excludes at most nine splits; use its proven rank floor, support enumeration, real norm and spectral inequalities. For ten splits, the same integer census (rows are possible binary ranks; the first column counts symmetry-reduced nonzero parity assignments, not graphs) gives:

|rank|parity templates|unsigned quota fills|real norm test|gap tests|all stripe pairs supported|consistent modulo two|
|---:|---:|---:|---:|---:|---:|---:|
|4|2966|1173|59|8|4|0|
|5|552|120|6|0|0|0|
|6|200|554|156|12|8|0|
|8|3|121|82|3|1|0|

There are no other ranks at least four. The support generator enumerates unordered active block vertices on each shore with degree at least two; it retains both orientations where needed and takes the transpose when moving the smaller number of active vertices to the first shore. It allows disconnected supports. The archive's 13 unsigned matrices are keyed by the actual entries rather than an external solver. Excluding them uses the previously necessary cap word tests, now applied simultaneously to all 30 physical points of the remaining wing Z.

Write i,j=0,...,4 for X,Y prisms and a,b,h=0,1,2 for the three physical colours. N[3i+a,3j+b] counts edges between the two vertical pairs. Each z in Z has true colour h; its five contacts on each shore form colour words u,v with h occurring once and both other colours twice. The crosses between its chosen X/Y neighbours form a perfect matching, i.e. a permutation p; each of the five crosses has z as unique triangle cap. Indeed every chosen X or Y point has one neighbour in each of the five opposite prisms and each cross edge must close in Z: its endpoints do not share a home-grid vertex, and neither wing can close the edge because each block is a matching. For each X point the number of these five edge caps is exactly its five Z neighbours: different Y neighbours lie in different prisms, which are distinct components of Y, so two cannot be adjacent; at the X point each cap and its matched Y point are distinct mates. If a selected N entry equals two, its chosen X,Y points must be matched: the alternative would have their two different mates on the corresponding vertical pairs as two common neighbours plus z, exceeding two. An entry zero cannot support the match.

Introduce one nonnegative integer multiplicity for each admissible (h,u,v,p). Stack four sets of equalities. The following are the 543 row numbers in the script (all are zero-based).

1. Rows 0..2: number of points of true colour h is 10.
2. Rows 3..227, index 3+15(3i+a)+3j+b: number satisfying u_i=a and v_j=b equals 4-N[3i+a,3j+b]. The four pairs of physical sites have in total 8-N common neighbours. Matching neighbours inside each prism contribute exactly two per shore after summing the four pairs: from a single Y site and any X vertical pair the site's matched X site has exactly one neighbour in that pair (whether its own colour or either other colour). Home-grid intersections are empty.
3. Rows 228..317: enumerate the ten prisms, X first; the row is 228+9k+3a+h. The number of colour-h sites assigning a to prism k is two for a=h and four otherwise: each physical prism site receives one contact of its own colour and two of each other. These are the same fixed cross-colour margins as for the wing decomposition.
4. Rows 318..542, index 318+15(3i+a)+3j+b: number as in (2) with p(i)=j is N[3i+a,3j+b], since these actual matching edges each have exactly one triangle cap.

Each column selects one true hue, 25 joint stripes, ten coloured stripes and five matched joint stripes. A parity certificate is a list of row indices whose right sides sum to an odd number but whose column incidence counts are all even. Twelve certificates use only one or two rows. The thirteenth uses 28; both the explicit certificates and all thirteen matrices are directly embedded in the adjacent standalone Python program. The thirteen column counts are 66,48,48,66,78,78,78,78,78,78,78,78,60. No linear programming or floating-point eigenvalue tests are required.

Reproduce with Python 3 and NumPy: run `python3 replay.py` without flags for the full support enumeration and archive equality; pass `--quick` to check just the thirteen final contradictions. NumPy is only used for small bounded integer arrays; congruence elimination and the final parity logic are exact.
