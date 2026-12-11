# Projection rigidity for the public [82,68,6] code

Author: Zhang, Yongxian. Research note for problem #086, 2026-12-11. This concerns one fixed 82-point set, not an upper bound for unrestricted Sidon sets in F₂¹². It rules out the direct “project the published 82, then delete conflicts” construction and, more strongly, identifies all its maximum images.

Take the explicit stored generator in the [CodeTables entry for [82,68,6]](https://www.codetables.de/BKLC/BKLC.php?k=68&n=82&q=2). The literal source matrix is pinned by SHA-256 `bdb5117f254183a79ea66afb3265f2670d5e40394710fcf5d08e0f7aa84a1728`: encode its 68 display-order rows as 82 ASCII `0` or `1` characters per row, appending one LF to every row, including the last. The generator is embedded in equivalent packed-bit hex in the verifier (column j is bit j). The importance of the dimensions 12 and 13 and the construction sizes 66 and 82 were already public, e.g. [Czerwinski–Pott, Table 2](https://www.aimsciences.org/article/doi/10.3934/amc.2023054). The assertion below is specifically a property of all rank-12 linear projections of this literal generator's Sidon set, not a new assertion of these old construction sizes nor an assertion about all optimal codes.

**Theorem.** Let S be the 82 parity-check columns of that literal code, translated by its first column and identified with F₂¹³ via the RREF coordinates below. Let S₀ be the 66 points with first bit 0. For any one-dimensional kernel direction g:
- If the first bit of g is 0, every Sidon subset of the projected image has size at most 65.
- If the first bit of g is 1, the maximum size is 66, and its unique image as a subset is the projection of S₀. On the latter, projection is an isomorphism from the first-bit-zero hyperplane, so these are all one affine-equivalence class. Allowing affine projections only translates the image and does not change the result.

## Exact reduction

RREF leaves free positions 65,67,69,70,71,72,73,75,76,77,78,79,80,81, numbered from zero. The standard 14 generator-dual columns have odd total bit parity (verified on all columns), so after translation each has even parity. Dropping bit13 is a linear isomorphism on that translated ambient 13-space, since the bit is determined by the remaining 13. “First bit” means the coefficient of the original RREF free column at zero-based position 65, retained as bit0 after removing bit13, not ordinary Hamming parity of the 13-bit coordinates. A direction is even or odd exactly according to that bit, so even means it lies in the actual 66-point section's direction hyperplane. The reconstructed 82 distinct points, and absence of any zero-sum distinct 4-set, are checked independently of the stated code distance. The literal first-bit 0/1 row sizes are 66/16.

For every nonzero g define the hypergraph E_g whose physical vertex set is the 82 labelled points and whose hyperedges are all distinct two- and four-subsets of XOR g. Picking a Sidon set in the projection is exactly picking at least one injective representative set from S that avoids every hyperedge. Indeed, a 2-edge is a collision of points, and on injective choices a 4-edge is exactly an equality between distinct unordered pair differences. If two pairs share a point, the equality simply duplicates their other points and is already excluded by injectivity. Every projected subset has arbitrary injective lifts, so both cardinality and image uniqueness can be proved this way.

Assign nonnegative integer weights to actual hyperedges. Any deletion set meeting all edges has summed vertex loads at least the total edge weight (edges met more than once only increase the load sum). For even g, assign e the integer part of 10^6/max degree of e's vertices, all degrees counted in the exact E_g. There are 4,095 even directions. The minimum across these directions of total weight divided by maximum vertex load is exactly 16,704,103/1,000,000, checked by integer cross-multiplication. Thus each deletion set has at least17, giving the claim. This uses a single degree formula, not a set-packing solver or an optimization report.

For odd g take only edges with exactly one vertex in S₁=S\\S₀. There is at most one collision pair {o,x}; two would contradict that S itself is Sidon. If it exists, give it weight M=2^24, omit all quadruples involving its S₀ endpoint x, and omit the S₁ vertex o's entire quadruple group. For each other o∈S₁ use only its group of four-edges. Start with equal weights; allocate a total of exactly M to each group by floors for all edges except the last, which receives the exact remainder. If a S₀ vertex reaches M, assign preliminary edge weight
`max(1, M − sum_{v in e∩S₀} max(0,load(v)−15M/16))`
using the loads of the first attempt, excluding the forced pair endpoint. Renormalize each group to exactly M by the same integer floors and final remainder. The allocation arithmetic uses integer division. Every ordinary group has 9–13 edges. In 1,276 directions initial equal allocation suffices, and in 2,820 the one adjustment suffices. Excluding the one possible forced pair endpoint, maximum even vertex load across all 4,096 directions is 16,764,202 below M=16,777,216. Exactly 1,056 directions have a collision pair, also equal to 66×16 by Sidon.

All sixteen odd vertices have load M, all even vertices except the possible forced pair endpoint have strictly smaller load, and the total edge weight is 16M. Therefore any cover with at most16 vertices has exactly16 and must consist entirely of vertices at load M. With no collision pair this forces the 16 odd vertices to be deleted. With a collision pair one can only substitute its even endpoint for its odd endpoint: any other use of the even endpoint while leaving the odd endpoint deleted would miss every remaining group of an undeleted odd vertex. The substitute creates the same projected image, since those two endpoints share their image. Thus the only maximum image is the projected S₀.

## Bonus exact identification of S₀

Compress the first-bit-zero hyperplane by shifting right one bit. Its 66 points are exactly a linear image of zero plus the norm-one subgroup of F₄₀₉₆/F₆₄. In the polynomial basis with modulus hex 1053 (x¹²+x⁶+x⁴+x+1), take a=14 in packed-bit representation. The mapping sends 1,a,…,a¹¹ to 3813,1810,1187,3217,2912,742,2119,2851,2697,4046,3752,427 respectively. The verifier checks the polynomial quotient is a field by testing each nonzero element satisfies z⁴⁰⁹⁵=1 (thus has inverse), checks that both 12-tuples span all 4096 points, and compares the indicator of the original S₀ against zero or z⁶⁵=1 at every matched point. Thus no isomorphism-search assumptions are needed; the witness is direct. All odd-kernel maximal images are copies of this standard norm-one construction, not new 66-point configurations.

## Reproduction

`node 2026-12-11-sidon12-codetables-82-projection-rigidity-verify.js` (no packages). File SHA-256 `1378ef8951d4ad6a93178ccb0edbd813e3cec6da6a008bac20978109f9efc179`. Verified terminal output:
```
PASS even: 4095 directions; minimum weight ratio 16704103 1000000
PASS odd: 4096 directions; adjusted/unadjusted 2820 1276 ; max even load 16764202 of 16777216 ; pair directions 1056 ; group size range 9 13
PASS S0 is exactly linearly equivalent to zero plus the norm-one subgroup
```

No general Sidon bound follows from this fixed-source theorem. In particular it does not exclude a larger set from a different source, a nonlinear construction, or a projection followed by addition of new ambient points.
Reproduce with `node verify.js` (no dependencies).
