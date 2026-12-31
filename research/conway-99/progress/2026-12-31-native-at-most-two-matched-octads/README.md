# At most two matched octads in the entire native Hoffman family

Zhang, Yongxian

**Theorem.** For any hypothetical Conway 99 graph of station rank 38, at most two binary weight-eight dependencies among its original-native Hoffman 22-sets have singleton graph two matched cliques. No additional marker conditions are needed.

A concurrent matched octad would exhaust the family. If two nonconcurrent ones intersect, they are the [only octads](../2026-12-31-native-disjoint-matched-cross/). Thus three matched words would have to be pairwise disjoint. Select three of them; we impose no conditions on unselected labels.

## The complete cross diagrams

Number each word by the first hand of four labels and then the parallel second hand. Within a word the singleton edges are the edges of each clique and the matching. Across two words the preceding theorem says the singleton matrix must be in the orbit of the matrix with row masks
~~~
 195, 165, 90, 60, 60, 90, 165, 195
~~~
with low bit first. This orbit has 72 arrays. We may fix the matrix between words 1 and 2 to the displayed representative (it is symmetric). Take all 72² ordered pairs of matrices for 1–3 and 2–3. The stabilizer of the fixed array consists of 32 pairs of index permutations and hand switches. Combine each with all 48 such renamings on the third word. Literal set differences in the verifier partition the 5,184 inputs into 20 orbits; no symmetry of the unknown graph is assumed.

Form the 24 by 24 scaled centered label Gram H=18I+4J−9M, where M is the assembled singleton adjacency. Positive-pivot integer Schur elimination rejects fifteen orbits as indefinite. The other five have rank nineteen. This rank is not by itself a contradiction.

## The five exact contradictions

Use the [nonconcurrent one-word population](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d). Its 23 masks are the empty mark of multiplicity 17, four matched pairs of multiplicity one, twelve unmatched cross pairs of multiplicity six, and the six two-two choices with complementary index sets, each of multiplicity one. Start afresh with all 23³=12,167 possible station masks b on the three words. Each vector u in the exact rational kernel of H gives a relation among the centered label indicators. At **each** station this forces
~~~
 9 bᵀu = 2 Σ_i u_i .
~~~
The checker uses five independent integer directions from elimination and no further restrictions on individual stations.

Require the 69 marginal totals and 192 cross-pair totals, putting each equality into both signs. For every mixed triple meeting pairwise in eight impose the [lower and upper bounds three and four](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md). Each price in prices.json is a positive integer combination of the resulting ≤ rows, with nonnegative coefficients at every remaining station and negative combined right side. These contradictions hold even for arbitrary nonnegative real station multiplicities.

| Array indices in sorted 72-list | Orbit size | Station masks retained | Nonzero terms | Strict gap |
|---|---:|---:|---:|---:|
| 0,30 | 192 | 1,131 | 84 | 2 |
| 0,58 | 48 | 1,015 | 259 | 220 |
| 1,30 | 768 | 1,253 | 103 | 6 |
| 1,53 | 192 | 1,131 | 113 | 5 |
| 1,55 | 192 | 1,131 | 82 | 2 |

Therefore no three matched words can coexist. Together with [no mixture](../2026-12-31-native-octads-no-mixture/) this leaves only the bipartite diagram as a possibility for a family with three or more octads. It does not prove existence of any of the smaller cases.

Run `python3 -IB triples.py` in a complete checkout, or pass the directory of the disjoint matched cross proof as the sole argument. The checker pins its permutation and Gram routines by SHA-256 and uses only standard-library rational and integer arithmetic.
