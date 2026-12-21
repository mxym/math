# A one-wing projection forces a norm-22 exchange

Zhang, Yongxian

This is a shape theorem for prescribed local occurrences, **not all** ten-field fibers. It does not require any choices among the 71 far-site masks. In a putative SRG(99,14,1,2), consider signed-unit 337 fields on a common positive pair p,q, with the two common neighbors C negative in every field (in particular this holds when unit026 is absent). Let r_ij=35−|N_i∩N_j| and let the centered vectors be u_i=b_i+1/3. Then H_ij=26−r_ij is their Gram, H_ii=26. If the family consists of pairwise non-coeligible rank38 fields, in their *physical* orientations the prescribed modular minus pairs have r=20 and plus pairs r∈{11,18,25}. More generally the local comparison applies to any list with the stated distance bounds, without rank.

### Universal single-wing inequality

Keep the positive p opposite a chosen q-wing, both C sites c,d, and all 12 q-private vertices (omit q). The 15 marked stations induce **one five-vertex path and five separate edges**. Indeed q's neighborhood is a perfect matching on fourteen, c and d are nonadjacent, their respective mates are two different q-private satellites, p sees c,d but no q-private stations, and the remaining ten private vertices are paired. Label q-private 0,…,11 with mate pairs 01,23,45,67,89 and satellites 10,11. In this frame the edges are p–c, p–d, c–10, d–11 and the five mate pairs. Exchanging c,d has no effect if the satellite labels are correspondingly exchanged; inspecting the other wing does not require knowing which of its satellites meets the same C station. There are no assumed cross-wing edges.

Write A_T for this 15-site adjacency and K=(3I−A_T+J/9)/7. It is the principal submatrix on T of the graph's orthogonal projector to the −4 eigenspace. It is positive definite since 3I−A_T is so. Write B for the 15×m matrix of centered station values. For every coefficient vector c, the squared norm of its projected mandatory station component is cᵀBᵀK^{-1}Bc; hence **H−BᵀK^{-1}B is positive semidefinite**. To see this directly for z=Σ c_i u_i, choose x=K^{-1}z|_T, subtract Σ_{t∈T}x_t Πe_t from z, and take its nonnegative squared norm. This is a reusable exact distance inequality, not a conjectured template.

### Seven fields on just one wing

Use physical labels 1,2,3,4,5,6,8, with respective positive weights 4,3,3,3,3,1,2. The minus pairs of these seven are specified by the full 10×10 bit masks in the regression (positive signs on the remaining pairs). If there is no distance-11 exchange among them, all pair distances are at least 18, and the minus pairs equal 20. The available squared norm is at most **3606** by the centered Gram. Increasing a positive pair from 18 to 25 can only reduce it since every weight is nonnegative.

Suppose the weighted counts of negatives on the 12 private sites in the ordered wing are (11,11,17,3,19,0,13,15,18,13,19,13), according to the same weights. The only actual data used are this weighted pattern, its five mate edges, the two satellite entries, the fixed root/common values, and the displayed physical signs. The total weight is 19, so z|_T has value 4·19/3 at p, −2·19/3 at both common stations, and 19/3 minus each listed weighted count on the private stations. Exact projection gives **3606+37/40**, already impossible. The result is unchanged by relabeling the five mate edges, reversing any, swapping the two satellites, or substituting *any* incidence arrays giving these weighted local counts. Thus at least one plus pair has exchange 11, giving a **true neutral norm-22 field** (the difference has eleven entries of each sign). No short field from an arbitrary raw chart is being claimed.

### Both wings for the concrete ten-family

The included numerical masks are ten private four-zero sets per wing, independent in the five internal mate edges. C is negative throughout. All other private sites of a field are negative. Neither a particular alignment of the two satellites across wings nor any far geometry is used by the two separate tests. A pair can exchange 25 only when its four-zero private sets are disjoint on each wing: the pair then has only the mandatory two C and eight private negative overlaps, leaving no far overlap. Among the physical plus pairs in these arrays only (0,2) passes. Test the no-11 case and each of the 30 potential single distance-11 pairs, with the optional distance-25 exception at (0,2) unless already 11 there. Exact symmetric elimination of both ten-field Schur complements leaves just two of the 61 assignments:
* distance 11 at (2,8), distance 25 at (0,2);
* distance 11 at (3,4), distance 25 at (0,2).

Therefore either these wing arrays generate **at least two distinct norm-22 difference lines**, or they generate a norm-22 difference and a **true 444** from the exchange-25 pair by the binary companion theorem. The surviving Gram assignments are necessary, not realized graphs. Distinct plus edges give distinct projective norm-22 difference lines: their norm is nonzero (22≡1), fixing the multiplier up to sign; dotting one endpoint gives ±4 rather than 0 or ±2 for disjoint endpoints, and fixes the same sign for shared ones. This argument is local to the specified signs/profiles, independent of which other fields appear globally. Run the complete standard-library checker as `python3 verify.py`.



Related: [the ten-line shape](../2026-12-21-rank38-ten-337-differences/README.md), [the original negative control](../2026-12-21-rank38-joint-price4/membership-negative-control.md), and [binary and ternary companions](../2026-12-21-equilateral-337-companions.md).
