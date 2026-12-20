# A finite intrinsic atlas for a prism-free triangle with coincident transported mate matchings
Zhang, Yongxian. This is an exact parametrization of a conditional class of local inputs. The equal-transport condition is not known to follow from the parameters, the absence of prisms, the absence of automorphisms, or the rank-38 assumption. An atlas entry is not a graph completion.

Each vertex of the root triangle has a fiber of twelve other neighbors. The six physical mate edges within each fiber form its native matching. For each of the two other fibers, use its cross-fiber bijection to transport its native matching into the chosen fiber. Assume the two transported matchings there coincide, at each of the three fibers. Call this common matching its shadow. Assume further the 39-site root configuration contains no triangular prism, which is necessary whenever the whole graph has no prisms.

A native and shadow matching cannot share an edge: the two native mate triangles comprising the corresponding matched pair at each fiber, together with the edge of the root through their root vertices, would make a prism. Thus their union is a disjoint union of alternating even cycles of lengths at least 4. A cross-fiber bijection takes the native matching to the next shadow and the shadow to the next native (apply the defining equality at both ends); hence all three fibers have the same alternating-cycle decomposition. With 12 sites its half-lengths are (6), (4,2), (3,3), or (2,2,2).

Give the cycle of half-length l ordinary labels 0..2l−1, with native mates (0,1),(2,3),… . Let s rotate each cycle one step. Use separate native-and-shadow-color-preserving coordinate changes on the three fibers to normalize each of the first two cross-bijections to s. Explicitly if the old cross-bijection f_0 reverses matching colors, then with first coordinate change g_0 chosen, define g_1=s g_0 f_0^{-1}; both colour interchanges cancel so g_1 preserves both matchings. Repeat for g_2. The monodromy π of the three bijections must interchange the two colors; conversely the last bijection is f_2=π s^{-2}. Fixing the order of the three root vertices, the remaining freedom conjugates π by any common color-preserving automorphism on the first fiber. We do not assume such a map extends to an automorphism of a hypothetical full graph.

A fixed site of π creates a transversal triangle in the three fibers, which makes a prism with the root triangle. Conversely if π has no fixed sites, all 19 triangles of the old 39 sites are the root and the eighteen native mate triangles; no two on different fibers make a prism since the native and shadow matchings are edge-disjoint. Therefore exactly the fixed-point-free color-interchanging π are allowed by the old prism test.

The assertion that the search below exhausts all maps uses just the elementary automorphisms of a cycle: permute equal-length components, and send local index i to ±i+c in each destination. For the color-preserving group, c is even for plus and odd for minus. The opposite parity gives the color-interchanging set. Iterating these explicit maps and then taking orbits under ordinary conjugacy gives the following exact table (actual rooted inputs, not 99-site graphs).

|half-lengths|color-preserving group|color-swapping fixed-point-free maps|ordered-root classes|connected 36-site wings|
|--|--:|--:|--:|--:|
|6|12|6|3|3|
|4+2|32|8|2|0|
|3+3|72|45|6|3|
|2+2+2|384|232|6|2|
|total| |291|17|8|

No quotient by permutations of the three roots was used. All seventeen explicit inputs pass the pairwise old common-neighbor upper bounds; every cubic connected component has no cut of one or two edges (verified by removing every pair in that component). The rank over F7 of 4J−4I−A on the 39 old sites ranges from 31 to 36. The catalogue program uses only Python standard library and prints the precise permutations, orbit sizes, connected-component sizes, ranks, and regular determinant classes; every no-prism assertion is independently tested on all pairs of old triangles. The determinant value pertains to its chosen principal basis, not an exact invariant beyond square class.

In the single-cycle case a color-interchanging reflection has the form i↦−i+c with even c, giving exactly two fixed points and hence forbidden. The deranging maps are the six odd translations; conjugate translations h and −h pair to leave h=1,3,5 and last map i↦i+h−2. The other 14 inputs are not covered by the odd-translation search. As of the first atlas version, h=1 has a complete anchored eight-star exclusion at rank38, while no claim from that search is made here about h=3,5 or any of the other fourteen classes.

Run `python3 2026-12-20-rank38-coherent-shadow-atlas.py` for the exact seventeen-type catalogue. See the [odd-translation check](2026-12-20-rank38-odd-cyclic-translate.md) for the complete h=1 exclusion.
