# What a ninth native Hoffman coclique can see on a binary eight-word

Zhang, Yongxian

Let G be a hypothetical Conway 99 graph of station 7-rank 38. Choose a binary eight-word of distinct original-native Hoffman 22-cocliques. For a **different** native Hoffman coclique X, record an eight-bit mask: bit i is one if X meets label i in one vertex, zero if it meets it in eight. For the four nonempty-singleton physical populations the following list is exhaustive as a **necessary** condition. No further marker or rank-of-selected-labels assumption is used.

| Actual eight-word | Necessary exterior singleton mask |
|---|---|
| Complete bipartite B | Exactly one of the two full four-label parts (2 masks). |
| Two squares C | Either all eight labels or none (2 masks). |
| Concurrent matched cliques K₀ | Impossible: these eight are the entire original-native family. |
| Nonconcurrent matched cliques K₁ | One unmatched pair from opposite sides (12 masks), or two indices in the first clique and the complementary two in the parallel second clique (6 masks). |

The empty-singleton-graph shape is outside this theorem. The displayed masks are not asserted to extend to even a ninth set. For intersecting octads the table has a useful consequence: if two such words share exactly two labels then their types can only be B/B or K₁/K₁. In particular if three such octads meet in pairs of size two with no common label, they are all B or all K₁. On the tight kw octad triangle at (18,15) and doubled K5 at (20,16) or (22,17), **all the stars must be K₁**. This does not close the all-K₁ case, the distinct two-six-word alternative at (18,15), or any entire point.

**Input and normalization.** The known [B profile](https://github.com/mxym/math/commit/fe65e8a63abf11157345f9ca0fe4b5a711d2c2de) and [C/K₀/K₁ profiles](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d) specify the multiplicity q(m) of every actual eight-bit station mask m, up to label renaming. For each external singleton signature there are nine labels numbered 0..8, with X last. Let uᵢⱼ be their real intersection sizes, including uᵢᵢ=22. Their centered Gram is Hᵢⱼ=(9uᵢⱼ−44)/7: the vectors are (3/√7)(χᵢ−2·1/9). The projected station vector 3√7 P₋₄eₓ has norm squared 28, pairing with label i equal to 9[ x∈i ]−2. For an independent anchor of 22 stations their Gram is 27I+J (their pairwise offdiagonals are one). Thus both the 9-label Gram and its extension by an actual station are positive semidefinite. For each core mask let y(m) count how many of its q(m) stations belong to X. Test the two possible station columns (membership in X zero or one) by exact fraction-free elimination. An impossible inclusion forces y=0; an impossible exclusion forces y=q. Both tests can fail.

**Nine whole-anchor conditions.** Take in turn as anchor each label k, including X. With hᵢ=Hₖᵢ, vᵢ=uₖᵢ, and nᵢⱼ the true three-way intersections within k (nᵢᵢ=vᵢ), the remaining eight labels satisfy the PSD condition
```
Sᵢⱼ=27Hᵢⱼ+hᵢhⱼ−81nᵢⱼ+18(vᵢ+vⱼ)−88.
```
Indeed (27I+J)⁻¹=(I−J/49)/27, and the sum of the 22 station–label products is 9vᵢ−44=7hᵢ. All nᵢⱼ are affine in the same integer array y. On anchor X, the subtracted quadratic form on any direction d is 81 Σₘ y(m)(Σᵢ dᵢmᵢ)². On a core anchor k, write a(m)=Σᵢ dᵢmᵢ over the seven other core labels and b=dₓ. The subtracted contribution of 81n is then
```
81 Σₘ q(m)mₖ a(m)² + 162 b Σₘ y(m)mₖ a(m) + 81 b² uₖₓ.
```
The other rows give Σy=22, exact intersections with each of the eight labels, and mixed triple sizes: at most one on any singleton pair, otherwise three or four by the [three-eights lemma](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md).

**Finite proof.** Start from all 256 signatures for each of the four explicitly generated profiles. Only permutations preserving the entire physical q table are used to change representatives. For the 32 classes requiring integer certificates, append the listed directions dᵀSd≥0 and split integral populations into yⱼ≤a or yⱼ≥a+1 when necessary. The minimum of a combined row over the current integer interval box strictly exceeds its upper bound at every leaf. All calculations in the replay are exact integers. Across 83 symmetry classes, there are 190 strict leaves with 1,410 nonzero price terms and minimum excess 35,193.

**Two and three octads.** Put the two shared labels in order at positions 0,1 in each of two words. All ordered choices are enumerated modulo actual profile relabelings (2/3/3 choices for B/C/K₁). In the six-by-six cross-adjacency array every row and column must complete its prescribed first two bits to an allowed singleton mask for the opposite word. For BB/BC/BK₁/CC/CK₁/K₁K₁ this leaves respectively 2/0/0/0/0/127 arrays with these rooted choices; they are necessary diagrams, not construction or isomorphism counts.

In an all-B family of pairwise intersecting words, fix the two colors on the parts of one word. Every exterior label has a unique color by its singleton signature to that word; two labels in the fixed word are singleton neighbors exactly when they have opposite colors. The coloring restricts to the natural part coloring on every other word, since it shares a label with the fixed word and all in-word adjacencies across the common label are already determined. For any two labels in the union, choose a word containing the first. The second is in this word or sees an entire part, with its color determined by the adjacency to a label shared with the fixed word. If that shared label equals the second, it is already in-word. Thus the full singleton graph on the union is complete bipartite. For n labels of colors sᵢ=±1 its centered Gram is
```
18I + 4J − 9A = 18I − J/2 + 9ssᵀ/2 .
```
For n<36 it is positive definite. For the [three tight binary configurations](https://github.com/mxym/math/commit/891d09e650f89a8ab8f8292154f71414b60a6f28) this requires real rank 18 on the 18-label star triangle, or 20 on the twenty labels of a doubled K5. These exceed respectively 15,16,17 at the three kw points. The empty octad shape is unavailable on kw by [its native-123 cost](https://github.com/mxym/math/commit/7b37b027c94b308e53a6388173d49a2573383890).

**Reproduce:** `python3 -IBu verify.py` and `python3 -IBu pairs.py` in this directory. Both are standard library; no optimizer, external arrays or floating tolerances are used.
