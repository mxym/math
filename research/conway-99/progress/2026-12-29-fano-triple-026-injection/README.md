# Negative one-heavy Fano triples inject into genuine 026 axes

Zhang, Yongxian

In any putative Conway-99 graph, at any rank and with any other fields present, a genuine unoriented 026 axis has **at most one** representation by an unordered negative one-heavy Fano triple (absolute pair products 2,2,4, with negative product of the three signs). This improves the former [bound of two](https://github.com/mxym/math/commit/4b99a6d9b34757bf619df055853a7c13e938e420). Both physical kinds of the product-four pair are included. It is not a claim that every 026 has such a representation.

Write ν for the actual number of these unordered triples in the whole graph. By the [receipt separation](https://github.com/mxym/math/commit/60442a02fc2d29c51b366f45d80e94876002d297), their targets are different from all targets of exceptional pairs. Thus, in every palette and at every rank,
```
          a + 2d + ν ≤ T.
```
Here T counts genuine unoriented 026 axes, a counts Fano pairs of absolute product one, d counts Fano pairs of absolute product four with two common blind vertices. No factor of two or six is lost through orientation or ordering. The new bound prices **all** such actual triples, not just a selection that covers all obstructions.

## The entire mother domain

Orient both representations towards the same signed 026. In each triple order its actual Fano lines by their products 10,8,8 with that 026. By the [full intersection proof](https://github.com/mxym/math/commit/4b99a6d9b34757bf619df055853a7c13e938e420), all cross products are 2+2m, with the binary 3-by-3 matrix m having margins (2,1,1); it has five possibilities. The checker generates them instead of taking a claimed list. If its top left entry is one, its four possibilities are permutations of one another by exchanging the last two parents in either triple, without changing any physical condition. There are 12 negative one-heavy triples on the six lines, paired at six genuine axes, by the [packet classification](https://github.com/mxym/math/commit/60442a02fc2d29c51b366f45d80e94876002d297). The remaining matrix has top left zero and 18 triples paired at nine axes.

There is no freedom in the **support labels up to permutation** for either matrix. Every one of the thirteen positive 026 sites occurs in one parent of each triple; cell (i,j) contains 1+m[i,j] positive sites. The same holds independently on its thirteen negative sites. In each triple two internal light intersections give one cancellation site of each sign and its single heavy intersection gives two of each sign. Its eight cancellation sites are distinct and are absent from the other triple. The two triples and the 026 therefore name precisely 42 distinct vertices. No identifications, edges or nonedges among other vertices are assumed. The generator reconstructs all five such labelled layouts, its full byte digest being checked before the four equivalent six-target labels are replaced by their first representative, with the fifth matrix retained as its own representative.

## Searching all required physical designs

Any two vertices on the same shore of a Fano must be nonadjacent. If two vertices occur with opposite signs in each of at least two common parents, they must be adjacent, since the true intersection of those parents is a full edge or full square. All other adjacencies start undecided. Each of the six supports carries a labelled Fano incidence complement: on the seven nonzero binary row and column vectors the edges are the pairs with binary dot product one. All 30 distinct unordered column sets and 7! column permutations are used, or 151,200 distinct labelled designs. Every outside vertex of an individual support has zero or one neighbour on each shore, with the two counts equal; a vertex inside has exactly four opposite-shore neighbours and no same-shore neighbour.

Forced/forbidden propagation uses those conditions and the SRG bounds of one common neighbour on an edge, two on a nonedge. A pair already having two common neighbours cannot itself be an edge; once the common-neighbour budget is attained, one member cannot be joined to a further neighbour of the other. Known Fano designs forbid their missing cross edges. No equality is imposed for the complete graph's count of common neighbours *inside* the 42 named sites unless already attained. A node also fails if nine times the sum of its forced degrees exceeds 2,898: the positive semidefinite matrix 27I+J−9A tested on this 42-set gives that ceiling even when some edges are unknown. All numerical vetoes use integers.

After propagation each of the six sources in the representative has 288 possible designs individually. Recursing over all six and checking compatibility after each assignment visits 415,009 nodes before finding zero simultaneous designs in the original fully labelled search. For a shorter replay the checker uses a safe symmetry **only on the first** source: two stations with exactly the same six individual signed roles may be interchanged, an automorphism of the entire mother. Swapping these rows or columns in its first design gives equivalent start choices. Closure under these explicitly generated swaps leaves 18 representatives instead of 288 in each orbit. The other five source designs remain unrestricted. On the first matrix orbit this complete search visits 25,939 nodes with zero leaves. Local propagation alone does **not** rule out the remaining nine-target orbit.

## The additional global obstruction on the nine-target orbit

Let F consist of the first five (out of the six) full signed Fano vectors restricted to these 42 vertices. These columns are zero everywhere outside the mother. Let Q=F(FᵀF)⁻¹Fᵀ, extended by zero off the 42 vertices. The checker directly verifies (FᵀF)H=378I for its displayed integral symmetric five-matrix H, so 378Q=FHFᵀ. Every Fano lies in the real −4 eigenspace; K=27I+J−9A is 63 times the orthogonal projector onto that space, using the actual SRG spectrum. Hence K−63Q is positive semidefinite.

For each partial graph let A₀ contain just its **forced** adjacencies. For every nonnegative vector x on the 42 sites, the actual graph obeys
```
0 ≤ 6 xᵀ(K−63Q)x ≤ xᵀ[162I+6J−54A₀−FHFᵀ]x .
```
The second inequality deliberately uses a nonnegative x: a still unknown edge, if present, can only decrease the true form. Thus a strict negative value of the displayed integral form excludes **every possible completion**, without declaring unknown edges absent. This is a necessary real PSD test in every rank, not a finite-rank elimination.

The optional witness finder iterates a nonnegative projected-power step from three deterministic starting vectors. Every veto is checked on the explicit integer rounded vector with entries 0..64; NaN, a nonpositive normalization or no strict negative test never causes a rejection. Here |M_ij|≤2054 is checked from the initial matrix bound 2000 and the possible forced edge correction 54. Thus even 42²·64²·2054 is far below the signed 64-bit limit. Floating point chooses possible witnesses; it does not decide the sign accepted by the search.

The nine-target representative has 288 individual designs per source as well. In the recorded full traversal there were 47,955 visited nodes; all 3,072 nodes reaching the PSD test were rejected, with smallest integer deficit 207,792. The checker tests pendant candidates exhaustively when a price is unavailable and requires **zero leaves**. A different compiler can discover a different valid integer witness or a different depth of the same exclusion, without weakening verification. Neither the 99-vertex completion nor its existence is assumed.

## Reproduce

Run `python3 -IBu verify.py` (standard library and a C++17 compiler, set CXX if needed). The five supports, their two true permutation orbits and 151,200 possible labelled Fano designs per local source are regenerated. No external data, LP solver, modular rank bound, or marking absence is used. The preliminary six-target and nine-target populations are quoted only as the complete two-case split; after the search **neither can occur physically**.
