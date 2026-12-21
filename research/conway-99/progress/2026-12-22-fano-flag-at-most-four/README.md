# At most four Hoffman cocliques on a single Fano flag

Zhang, Yongxian

Fix a maximal extension H of an SRG(99,14,1,2) with exactly one eligible Fano line. For each pair of nonadjacent graph vertices on opposite Fano shores (p,q), at most **four** eligible nonendpoint Hoffman cocliques select p and q. No rank or short-shell absence is required beyond the lone-line hypothesis. All cocliques selecting that pair are mutually eight-overlap, since they already share two sites, and only the endpoints have overlap fifteen.

Let W be the 15 independent Fano blanks, F the fourteen signed Fano sites, and R the remaining seventy stations. Each R station has one graph neighbor in each Fano shore, its two parents, and three graph neighbors in W. No F site sees W. Nonendpoint eligible cocliques omit W and pick one point from each Fano shore, forming a Fano flag when their chosen sites are nonadjacent in the graph. The two sites x,y whose parents are p,q are distinct R stations. They exist because p,q are nonadjacent, have two common graph neighbors, and none of those is in F or W. Consequently x,y are nonadjacent, share just p,q as neighbors, and their W-parent triples W_x,W_y are disjoint.

Center the negative indicator of each Hoffman coclique and project into the real minus-four eigenspace E, with Π=(3I−A+J/9)/7. Remove the stationary spans on W and F. Let v_C be the residual of the centered coclique and p_u the residual of Πe_u. As detailed in [the prior nineteen-coclique bound](../2026-12-22-lone-fano-at-most-19-mutual-eight/README.md), the W Gram is (3I+J/9)/7, whose inverse is (7/3)(I−J/42). After W and r are removed, there are two Fano shore constant relations; on the sum-zero subspaces the Fano station Gram and its inverse have blocks

    (1/49) [[21I,−7B], [−7Bᵀ,21I]],    [[3I,B],[Bᵀ,3I]],

where B is the 7-by-7 complementary-incidence adjacency. The original Fano direction is already in the F station span. A fixed-flag coclique's projected part on these F stations has squared norm4. Therefore each v_C has squared norm12 and the mutual product between distinct cocliques selecting the same flag is −2.

For any R site u with Fano parents i,j its stationary pairings with the residual F stations are (1/7)(1/7−e_i) and (1/7)(1/7−e_j) on the two shores. To see the constants, the off-diagonals of Π record the one neighbor in each shore, with amplitude −1/7; each constant direction has pairing zero. For two F-parent flags (i,j),(i′,j′), applying the above inverse gives F-projection product

    (3a+e−2)/49,

where a=[i=i′]+[j=j′] and e=B(i,j′)+B(i′,j). For the two anchor sites x,y this is 4/49. Their W projections have self-product 52/441 and cross-product −11/441, from W pairings (1−9A_{uw})/63 and the disjoint W-parent triples. It follows from the diagonal 4/9 and the nonedge cross-product 1/63 of Π that the Gram of p_x,p_y is

    (1/49) [[12,−2],[−2,12]].

Now consider m cocliques on the fixed flag. Neither anchor is in any of them. The residual coclique pairing at an anchor is −2/7: removing W changes the coordinate to 2/7 at these R sites; the F station projection at a site with both chosen parents is 4/7. For the sum V of the m coclique residuals, its squared norm is m(14−2m) and its two anchor pairings are both −2m/7. Its projection onto the two anchors has squared norm 4m²/5, forcing m≤5. If m=5 equality holds and V=−7(p_x+p_y).

For any R site u distinct from x,y define a as the number of its F parents equal to the chosen p or q (0 or 1 here), e=B(i,q)+B(p,j) as the number of its parents joined to the opposite chosen parent, v=A_{ux}+A_{uy} as its number of graph neighbors among x,y, and k=|N(u)∩(W_x∪W_y)|. Let h_u be its occupancy in the m cocliques. Applying the W and F projections gives

    V(u) = m(4−3a−e)/7 − h_u,
    (p_x+p_y)(u) = (8−6a−2e)/49 − v/7 − k/21.

For the first formula, the W-residual coordinate of v_C at u is 2/7−[u∈C]. The F projection contributes (−2+3a+e)/7 there, using the explicit inverse above and the binary selected pair. For the second formula, the raw stationary sum is (2−9v)/63. The W projection contributes −22/441+k/21, and the F projection contributes twice (3a+e−2)/49. These yield the displayed expressions.

If m=5, the equality V=−7(p_x+p_y) gives h_u=4−3a−e−v−k/3. Thus k is divisible by 3. This also holds at x,y directly, where k=3. Every station in R must therefore have either zero or three neighbors among the six W_x∪W_y sites. But any pair consisting of one of those six W sites and one of the remaining nine W sites is nonadjacent, so it has exactly two common neighbors, both in R. Neither can have an unmixed W-parent triple. This contradiction rules out m=5 and proves m≤4.

The bound alone does not exclude a rank. For example, in the rank-42 palette {026,125,230} with one Fano line, 48 or 49 nonendpoint cocliques occupy only 21 labels, so some labels still must repeat three or four times. Those smaller repeated-label configurations are not excluded by this argument.


Run `python3 verify.py` for the exact rational projection identities.
