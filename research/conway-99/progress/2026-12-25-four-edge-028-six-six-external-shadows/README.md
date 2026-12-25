# A common six-by-six independent grid for two physical four-edge 028 corners

Zhang, Yongxian

For a true 028 used in a co-positive 337 exchange with four inner edges in each fourteen-point shore, the balanced (6,6)-isolate E=0 corner and the (7,6)-isolate E=3 **station** corner reduce to the same independent grid. Up to independent relabeling on the two six-sets there are just **71 possible external shadow templates**. This is an exhaustive list of the incidences of exterior vertices with the twelve selected vertices. It is not an enumeration or construction of whole 99-vertex graphs. The (7,6) nonstation corner is a separate case. No use is made of the assumption that all shadows extend.

## The six sets, the eight-site cores, and the 71 exterior points

Orient f=1_S−1_T. In the first corner the six isolates X and six isolates Y are independent even across S,T. By the [zero-cost transfer](https://github.com/mxym/math/commit/b3eba2ff2c5900cf509a6a367ddc71546a8833ce), D(1_X−1_Y)=3f, where D=3I−A. In the other corner the three edges between the isolates form a star at the larger-shore station p, and its cost-23 transfer is the station d_p. Remove p from the seven S-isolates to obtain X; Y is again the set of six T-isolates. The same independence and identity hold by subtraction of d_p. Put S*=S minus X and T*=T minus Y, each of size eight.

Each X station has four neighbors in T*, none among X or Y or S*, and each T* station has exactly three neighbors in X. The assertions with signs reversed hold as well. For example, on T* the D-identity gives d_X−d_Y=3 and d_Y=0. All 71 exterior sites have d_X=d_Y. On the cores, each station has one more opposite-core neighbor than its own-core degree, since its other three opposite neighbors lie in the selected six. In the (6,6) E0 corner the internal graphs on S* and T* are both four disjoint edges. In the (7,6) station corner T* still has four disjoint edges; S* is one P3, two K2s and the removed station (isolated in S).

## Three designs and the absence of a triple outside

The eight triples of X occupied by T* are **distinct**: an equal triple would give the corresponding two core sites at least three common neighbors. Each X point occurs four times, each X pair at most twice. Enumerate all eight-subsets of the twenty triples and test those two conditions. There are 225 on labeled X. Quotient by every permutation of its six points: only three designs remain. No conditions at yet unassigned exterior vertices were used for that enumeration.

On a fixed X pair record its deficit: two minus the number of times it already co-occurs in a core triple. This is the exact remaining capacity, since the pair is nonadjacent and has no other common neighbor in either shore. The three deficit multigraphs are respectively three doubled independent edges; one doubled edge and one four-cycle; or a six-cycle. Each is 2-regular, has six edges counted with multiplicity and does not contain a triangle. Thus no exterior vertex can meet three points of X, or likewise Y. Because each exterior site has identical X and Y heights, both are either zero, one or two. The six deficits require **six** height-two sites, and there are 60 exterior X incidences (ten per X). Therefore exactly **48** have height one and **17** have height zero.

## The external templates

The six double sites specify a pairing of the six X-edge copies with the six Y-edge copies; repeated equal copies are indistinguishable. For a particular pair (x,y) in X×Y there are exactly two common neighbors and none in the 28 shore sites. Its number of single sites is therefore 2 minus the number of paired rectangles using (x,y). All the missing single and zero multiplicities are forced by the double assignments. Enumerate every matching of the two lists of six edge copies, sorting repeated edge pairs, then take orbits under the full automorphism groups of the underlying triple designs independently (not the automorphism group of the deficit graph unless it preserves the design). The template counts, with the design types ordered as above, are

    3    4    5
    4    8    9
    5    9   24

for 71 ordered templates altogether. Corresponding choices of individual twins among exterior vertices are just permutations within their retained signature. Future adjacency, roots, and graph realization remain to be checked.

## Attaching a matching core

When T* is four disjoint internal edges, any matched pair of its triples may meet in at most one X point because an adjacent pair has one common neighbor in the entire graph. Enumerate all perfect matchings and keep those satisfying this. The three automorphism group sizes on the eight triples are 48,8,6; there are 16,22,26 admissible labeled matchings and 4,7,6 matching orbits respectively, hence **17**.

For the (6,6) E0 case, each S* site has two T* neighbors and conversely. As an additional one-sided refinement, these eight unordered pairs on T* form a loop-free 2-factor with multiplicity allowed. The multiplicity of pair i,j is at most 2 minus its indicator of being a matched edge minus the intersection of their two triples; a matching has no internal common neighbors. Enumerate these capacity-constrained factors by eliminating the least vertex of remaining positive degree and trying every possible tuple of its remaining neighbors, including a double if both capacities permit. Quotient by the automorphisms of the fixed design and its matching. Across the 17 mother types this gives **302 one-sided core-factor templates**. The opposite core has not yet been identified with the occurrences of these pairs. The 302 count is not asserted in the (7,6) corner, whose extra isolated vertex and path change the degree margins.

Run `python3 -B verify.py` (Python standard library). The joint E0/E3 exclusion is not claimed.
