# A common projection loss identity for two signed Hill banks

This observation is independent of the numerical difference-ray test. It explains how constraints from a difference label and a sum label can be combined in a single graph. It is not needed for an exclusion.

Take a 118-cap on any subset of the twenty directions of a common Hill chart, with the two leading banks lying in the corresponding signed parents. This means the full 4-space section consists exactly of the retained directions, not that the missing directions are points of the cap. After the two lift choices of the main note, let A be the common 36-list, with deletions R and S. Write C,D for the remaining labels on e+f and e−f. Suppose fewer than 36 labels total are deleted from the two leading banks. Then the projection center Q=(0,e−f) is outside the cap, since the 36 disjoint diagonal edges prevent 0 from belonging to D.

Project from Q by sending (v,s e+t f) to (v,s+t). In the quotient PG(5,3) the original 56-point Hill cap consists of (Aᵢ,1) and the directions (kⱼ,0) of the cut. Define the losses

    λᵢ = [i∈R]+[i∈S]−[−Aᵢ∈C],
    δⱼ = 2−[the cut retains kⱼ]−|D∩{kⱼ,−kⱼ}|.

The fiber sizes at the 56 Hill points are exactly 2−λᵢ and 2−δⱼ. Indeed e and f project to the same label chart; the ray e+f requires negation to normalize the last coordinate, and the actual cut contributes one point at each retained cut direction and none at a puncture. Thus a punctured direction can receive both signs from D but a retained one cannot. Each fiber has size at most two since its lift is a projective line through Q, hence all losses are nonnegative.

Write Y=C∖(−A) and X=D∖{±kⱼ}. This definition counts any Gamma center in X. An exterior affine point (−y,1) for y∈Y has size one, and an exterior direction [x] has size the number of signs of x in X. Therefore

    |Y|+|X| = 118−112+Σλ+Σδ = 6+Σλ+Σδ.

Each projective line in the quotient lifts to a projective plane containing Q. A cap there has size at most four: a putative five would use all four lines through each of its points as secants, so every line would meet the five in either zero or two. Through an outside point this would partition five into pairs, impossible. Thus the sum of all four fiber sizes above a quotient line is at most four.

In particular, on a secant through two Hill points the sum of their losses is at least the combined multiplicity on the two other points. For x=Aᵢ−Aⱼ in X this implies λᵢ+λⱼ≥1, strengthened to ≥2 if both signs occur. Likewise the projective representation x=kᵢ+kⱼ implies δᵢ+δⱼ≥1 or ≥2 in the two-sign case. A representation y=Aᵢ+Aⱼ (y∈Y, i distinct from j) gives λᵢ+λⱼ≥1 and a nonzero direction y+Aᵢ parallel to kⱼ gives λᵢ+δⱼ≥1. If two different exterior projections lie on the same Hill secant, they contribute together, not by taking the larger demand. Demands may safely be added across a matching of disjoint Hill pairs. One need not assume that different demands use different exterior points.

In these charts every projected exterior point is on exactly ten secants to the 56-point set, with all twenty endpoints distinct. The short verifier checks this directly on all 308 exterior points by taking both non-endpoint projective points on each of the 1,540 Hill pairs. Thus a single occupied external projection already forces at least ten losses; a double one forces at least twenty. These are local necessary conditions, not independent counts to be added across overlapping secants.
