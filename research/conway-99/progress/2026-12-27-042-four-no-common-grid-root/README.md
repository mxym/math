# A native four-representation 042 line admits no common grid root, at any rank

Zhang, Yongxian · 2026-12-27

**Theorem.** Suppose an actual native 042 line has four anticomplete-triangle representations. No two of these representations give two grids completing to the **same** root triangle. Equivalently, for any two distinct grids sharing a parallel line P, each of the two native 042 lines of their opposite-cell blocks has exactly two or three representations, never four. All conclusions hold without a Seidel rank or Fano restriction. This does **not** exclude every four-representation line, any complete rank, or the Conway graph.

For the [opposite-block stock inequality](../2026-12-27-two-prism-opposite-physical-receipts/) the contribution from H4 is now **zero**. In fact, using the notation there, at roots on at least three grids one has the sharper pair of necessary bounds
```
             B12 + 2 B22 ≤ H3 + 196 F + 20 U ,      B22 ≤ 196 F + 20 U .
```
Here F counts real unoriented Fanos, U counts actual unoriented signed-unit native 028 axes, and H3 counts unoriented 042 axes with exactly three physical anticomplete-triangle representations. No H3 term is needed in the second bound. For unrestricted roots one may instead use 2 H3 + 392 F + 40 U and 392 F + 40 U respectively.

Indeed the single-triangle versus two-triangle budget in the cited proof applies also when another unused same-cell triangle is present: it used only the chosen three footprints. Consequently every row and every column of a 22 block's 2×2 crossing matrix has sum at most five. Each row thus contains at least one e≤2, so the block uses at least two distinct low-crossing pairs; a 12 block uses at least one. These are counts of physical pairs, not weighted deficits. If a pair has e=0, it is a third representation h=E_U−E_T. For any other T′ on the first side, the equality h=−1 on T′ and anticompleteness to T imply that T′ is matched to U (or directly use h=E_U−E_T with T′ disjoint from both). Likewise the other U′ is matched to T. If the other diagonal also had e=0, it would give the fourth representation on this very common grid root, which the theorem excludes. Hence in every 22 block at most one of the two required low pairs has e=0, and at least one is an actual Fano/028 receipt. If there is no e=0, at least **two different unoriented** Fano/028 lines occur there: the identical oriented receipt is impossible for separate positive-e pairs, and two opposite orientations at e would force both cross entries to be 3−e by the same mixed Gram identity as in the cited proof (apply it to e=1 or 2). Those cross entries issue the other norm of receipt. For the summed inequalities use the incidence inverses 196 and 20 from the cited theorem and at most one high-root admissible pair per structural H3 (at most two unrestricted); a fixed admissible pair has just one third representation. Counting only receipt axes that actually occur is sufficient.

## The nine physical triangle fibers

Use the [host-only 042 representation theorem](../2026-12-25-rank38-anticomplete-triangle-axis-graph/) and put E_T=(3I−A)1_T+1/3. Label four ordered representations of a single orientation by h=E_Ai−E_Bi, i=1,...,4. All eight faces are disjoint; each family of four is pairwise anticomplete, A_i,B_i are anticomplete and A_i,B_j form a prism for i≠j. The A_i are isolated triangles in the 21-site positive shore, the B_i isolated triangles in the negative shore. Suppose indices 1,2 are admissible. The grids completed by P then have parallel lines (P,A1,B2) and (P,A2,B1). These and the eight original lines give 27 distinct points: P is zero on h. The remaining A3,B3,A4,B4 are anticomplete to P, because they already use their single projection into each marked grid on its non-P faces. All other adjacencies within the nine triangles have now been specified up to the rung matchings.

Label the three points of P. Transport labels through its four matchings to A1,B2,A2,B1. The edges A1–B2 and A2–B1 match equal labels by the actual grid. Transport labels to B3,B4 from A1, and to A3,A4 from B2. Exactly six matchings remain free:
```
 B3→A2, B4→A2, A3→B1, A4→B1, B3→A4, B4→A3 .
```
Thus all 6^6=46,656 ordered assignments are present. Identify only global relabelings of the three points of P, swapping 1/2, swapping 3/4, and simultaneously exchanging the A and B families. These 48 transformations are graph-fiber isomorphisms preserving the marked premise. After permuting the fibers, restore the eight transported labelings from the permuted P labels. The verifier applies all transformations to every ordered table and takes the least base-six index, checking idempotence. This gives 1,228 representatives, with no assumption that a graph itself has a nontrivial automorphism.

## The exact outer attachment types

For a zero of h let X_i mean that it visits A_i, equivalently B_i. The cited 042 theorem gives |X_i|=18, |X_i∩X_j|=3, with no triple intersection. Indeed the latter three points are precisely the common rung caps of the two equal-image prisms A_i B_j and A_j B_i. There are therefore nine points visiting only index i, three points in each double index ij, and three zero points in no X_i. The root P consists exactly of the sites with double index 12.

Number the nine triangle fibers as follows:
```
       0=P, 1=A1, 2=B2, 3=A2, 4=B1, 5=B3, 6=B4, 7=A3, 8=A4.
```
Each as-yet unnamed vertex has one contact in each of the following listed fibers **and no other contact in the 27**. Repeat choices are not silently discarded.
    
| Type | Contact fibers | Number of sites |
| :--- | :--- | ---: |
| negative residual | 1,3,7,8 | 9 |
| positive residual | 2,4,5,6 | 9 |
| single 1; double 13; double 14 | 1,4; 1,4,5,7; 1,4,6,8 | 9,3,3 |
| single 2; double 23; double 24 | 2,3; 2,3,5,7; 2,3,6,8 | 9,3,3 |
| zero indices; single 3; single 4; double 34 | 0; 0,5,7; 0,6,8; 0,5,6,7,8 | 3,9,9,3 |

For example, a positive residual site is outside all A_i, so the equality of all four differences forces it to see B_i exactly once and no A_i. It already projects into both grids, so does not see P. A zero site visiting only 3 or 4 (or 34, or neither) does not see A1,B1,A2,B2; its unique projection into each grid must be the same site of P. A zero site in X1 or X2 off P projects into the other faces and cannot visit P. These observations prove that the 12 categories exhaust the 72 sites. Within each we generate all products of the three possible labels, before checking pair constraints.

**The two equal exceptional fields.** For comparison with the [fifteen-point three-partner theorem](../2026-12-20-common-prism-mates.md), the indicators χ_A of A1,A2,P,B3,B4 and χ_B of B1,B2,P,A3,A4 give identical 2+(3I−A)χ. Their difference is the sum of the first two equal h representations minus the last two. In both systems the exceptional three negative coordinates are precisely the three double-34 sites, each with three contacts to its relevant 15-point core. This follows from the outer table and the known 27-site incidences (on the core the values are one on P,A3,A4,B3,B4 and zero otherwise). **No edges or nonedges among those three sites are assumed in the proof.**

## Integer occupancy search, not LP support counting

Let K be the induced 27-square adjacency matrix. For an exterior contact word w of zeros and ones, its coordinate in the fiber is the actual point it meets. The total outer product of all 72 words is
```
               Q = 12 I + 2 J − K − K² .
```
In particular a negative entry of Q rejects a core. A word can be discarded if it uses a zero entry of Q or Kw exceeds 2−w in a coordinate, by the named-site common-neighbor cap. For all other words let m_w be their nonnegative integer multiplicities. Use every upper-triangular entry of Q, including the degree diagonal, and all 12 category totals. A real graph also has w·w′≤2 for different exterior sites; two words with dot >2 therefore cannot both have positive counts and a word of weight >2 cannot repeat. Words of smaller weight **can** repeat up to their actual row capacities. When checking a solution we materialize a different vertex for each copy, not a collapsed weighted adjacency.

This is a bounded exact integer search. Each 0/1 equation Σm=b maintains lower and upper bounds l,u per variable. Writing L,U for the current sums in that row, an incident variable has new lower bound at least b−U+u and new upper bound at most b−L+l. A forced positive word forbids any incompatible coexisting word. Propagate until stable, reject violated rows, then split over **every** remaining integer value of a chosen variable. There is no time cutoff, node cap or early stop on a feasible word system. Word order controls the search order only; exact duplicate equation rows with unequal targets reject immediately. Counts are not divided by unstated symmetries of the 72 outside sites.

Exactly 560 of the 1,228 representatives overrun Q at the start. Of the other 668, just 18 admit any integer occupancy with the true pair restriction; in total they have 375 multisets. These are attachment tables, **not graphs**.

## Full exterior vertices, actual symmetric adjacency

For each table form a 99-square lower and upper matrix L,H: the 27 core and all incidences into it are fixed, all *distinct* exterior vertices initially have interval [0,1], even two of the three 34 sites. The relation A+A²=12I+2J gives the exact target 2 on different vertices, 14 on the diagonal. Reject if L+L² exceeds or H+H² undershoots a target. At equality of the lower bound no further direct edge or common neighbor is allowed. In particular, if i,j already saturate the bound and i certainly meets k but j does not certainly meet k, forbid j~k. At equality of the upper bound, every still possible direct edge and every possible common neighbor must occur. At a tight lower/upper degree row respectively forbid/require all remaining edges; copy definite/rejected entries symmetrically and iterate to a fixed point. These are monotone necessary rules. They suffice for many tables without needing an edge search.

For the remaining tables let V have the 72 contact words as rows, including repeated words, and B be the unknown symmetric loop-free 72-square adjacency. The core/exterior rows of the same SRG identity and the degree equations are
```
              B [ V | 1 ] = [ 2J − V − VK | 14·1 − V1 ] = R .
```
Use possible undirected edges e={i,j}, i<j, with V_i·V_j≤1. Also omit an edge if one of its contacts would contribute to a zero target in R. No other edge choice, in particular no independence of the 34 triple, is imposed. For any integer table Y with rows indexed by vertices and columns by the 28 equations, the edge has coefficient c_e=Y_i·[V_j,1]+Y_j·[V_i,1]. Because its indicator lies in [0,1], a physical graph would require
```
              Y·R ≤ Σ_e max(0,c_e).
```
**293** of the 375 multisets are excluded by the exact interval propagation, and **82** need a strict edge certificate (minimum integer gap **25**). In particular the largest single orbit, base-six identifier 29307, has 236 integer multisets, split into 168 interval contradictions and 68 strict separators. For every residual multiset the accompanying archive instead has a **strict positive integer gap** on the left. No numerical feasibility status is used by the checker. The discovery option is not required for reproduction; scoring a rounded proposal with these exact integers is essential before accepting it.

The table identity and strict edge checks are all necessary conditions. Their complete failure rules out precisely a four-representation line with a common grid root as asserted. It does not require a third grid on P.

## Replay

Python 3 and NumPy; no optimization library is used in verification. Run beside the frozen price files:
```
OPENBLAS_NUM_THREADS=1 python3 -IB verify.py
```
Alternatively disjoint representative windows are `--range 0 307`, `--range 307 614`, `--range 614 921`, and `--range 921 1228`. The original 27-site inventories and all complete 72-point words are regenerated. Prices identify the exact integer multiplicity vector by its byte digest. Each compressed price decodes to an integer 72×28 table; all graph matrix algebra and final inequalities are recomputed. A missing, unused, duplicate, malformed, or non-strict receipt is rejected in a full run.
Independent cold replay across the four disjoint windows: 46,656 labeled charts, 1,228 representatives, 560 core overruns; 18 cores with 375 integer attachment tables; 293 exact interval contradictions, 82 strictly separated, minimum gap 25. All four processes exited 0. The strengthened low-crossing 2×2 table was independently checked after the update without changing the core verification domain.
