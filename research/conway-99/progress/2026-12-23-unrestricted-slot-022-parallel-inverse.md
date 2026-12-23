# Parallel 337 marks of cost 22: a one-unit slack and a physical inverse

Author: Zhang, Yongxian.

Assume only an SRG(99,14,1,2), with the graph-lattice field equations and the ordinary nonzero neutral cost floor 14. Consider two distinct 337 fields sharing the same two eligible slots. Their positive roots p,q are nonadjacent, with two common neighbors (hats). Each has four independent zero neighbors and ten negative neighbors in either field. Orient their neutral difference h so the first field b is zero on one 11-site shore of h and negative on the other. The support of h misses both closed root neighborhoods. For an external station let j denote its equal number of neighbors in each h shore. D is the wholly blind set, j=0. Denote the external common negatives by K (size 35−11=24); the exterior positive sites are exactly p,q. Let z be the number of exterior blind common zeros. Put E=sum_K (j−1)_+, t(j)=binom(j−1,2) for j≥3 and 0 otherwise, and T=sum_ext t(j).

From b5926ab's exact parallel deficit:
  7=7e+L_h+T+z+E,
where e is the internal edge count on either shore and L_h is nonnegative internal wedge count. For a root x, summing j over its 14 neighbors gives 22 by codegrees from x to the 11 sites of a shore. The ten negatives can pay 10+E, the four zeros at most 8+T. Hence E+T≥4 and e=0. Both shores are independent, 4-regular across, L_h=0, |D|=11−T and T+z+E=7. These are identities of actual stations, not average or rank bounds.

**Coupled one-unit slack.** Let k be the number of common hats which are negative (0,1,2). Let B_s count blind negative neighbors of the two roots with multiplicity, and B_* the number counted without repetition. Let L_s be the sum over the two lists of four zero neighbors, with multiplicity, of (2−j)_+. Let E_off be the part of E outside the union of both open root neighborhoods. Let S be the sum of (j−2)_+ on the union of the two zero-neighbor lists (duplicates counted once). Let M be the total over the two hats of (j−1)_+ for a negative hat or (j−2)_+ for a zero hat. Decompose the sum of heights at each root into the ten negative and four zero contributions:
  22=18−blind_negatives_at_x−sum_{zero neighbors}(2−j)_+ +sum_{negative neighbors}(j−1)_+ +sum_{zero neighbors}(j−2)_+.
Adding and substituting T+z+E=7 yields the exact equality
  1+B_s+L_s+z+E_off = M+S−T.
A nonhat contributes at most zero to the right, because (j−2)_+≤t(j). A negative hat contributes (j−1)_+−t(j)≤1; a zero hat contributes 2(j−2)_+−t(j)≤1. Consequently
  B_s+L_s+z+E_off≤1.
In particular no zero neighbor of either root can be blind. The two roots together have at most one blind neighbor, the whole blind set has at most one common zero, and the two stars have at most one zero neighbor of height one (counted with multiplicity). These constraints share one allowance; they cannot be independently saturated.

**Blind population.** The number of K outside both stars that are not blind is
  A_off=24−(20−k)−(|D|−2−z)+B_* = T+z+k+B_*−5.
As z+B_*≤1, nonnegativity gives T+k≥4. In particular T≥2; if T=2 then k=2, A_off=0 and z+B_*=1. In this endpoint all star zeros have j≥2, all common negative sites outside both stars are blind and E_off=0. Both hats are negative of height 2 or 3 (otherwise right side of the slack equality cannot be 2), and each height-three nonhat must occur as a zero neighbor of one of the roots. No height ≥4 occurs for T=2.

**Inverse.** Fix the unoriented true 022 h and an unordered pair of physical roots p,q, not their slots. Define F=(D minus those roots) union the height-one sites adjacent to either root, solely from h and the roots. Then |F minus K|≤z+L_s≤1. Any element of K minus F is either A_off or a near negative of height at least two. Their number is at most A_off+E =2+k+B_*≤5. If K' is a second realization, |K minus K'|≤|K minus F|+|F minus K'|≤6. Choose the b field with the same oriented h shore negative in both realizations. Their difference has no roots or h-support coordinates, its norm is 2|K minus K'|≤12, and the nonzero neutral minimum is 14. Thus K=K' and the unordered pair is unique (the opposite orientation just swaps the two fields).

Since 2≤T≤7 and both roots belong to D, any actual unoriented true 022 direction contributes at most binom(11−T,2)≤36 unordered pairs of parallel 337 marks, even before requiring the roots to be nonadjacent with total blind degree at most one. A 022 not satisfying the shore and height conditions contributes none. This is not a multiplicity bound on arbitrary 337 collisions, nor the exclusion of the cost-22 case.

**All parallel costs.** For any r, the same decomposition replaces the two deficits 4+4 by 4r−36, because each root sees total height 2r. Substitution of the exact parallel deficit (r−8)^2−2 yields
  B_s+L_s+z+E_off+7e+L_h=(r−10)^2−2+M+S−T ≤(r−10)^2.
Also A_off=17−r+k−|D|+z+B_*≥0. Substitute |D|=99−19r+r²−5e−L_h−T and z+B_*≤(r−10)^2−7e−L_h to get T+k≥2r−18+2e. Thus in the next case r=12 (true 024), both shores must be independent, T≥4, and its blind set has |D|=15−T≤11 possible roots. At r=13 (true 026), e≤1. These are necessary filters, not complete exclusions.