# A whole positive-pair fiber above a tight 21-set: only one or two cheapest extensions

Zhang, Yongxian

Assume rank 38, no genuine 024 or 026, and an actual co-positive 21-subset of signed-unit 337s with weighted short score four. Write m=21+s for any larger co-positive family containing that subset, including the full fiber. For **every s≥1**,
  
    Q ≥ 3s+3 = 3m−60,
  
and, if genuine 127 is absent, Q≥3s+4. The stronger latter conclusion also holds if this particular subset has no cheapest extension. The conclusive restrictions on cheapest extensions (those contributing exactly two short units against the original 21) are:
  
* on the (000;022) layout, **at most one**;
* on the (000;112) layout, **at most two**. Two must select the same original three-group, choose **different** distinguished old sources inside it, and be mutually at distance 14, a genuinely native 028 difference.

In particular these assertions do not assume that the ambient graph has at most one Fano; a Fano of nonzero original residue is irrelevant. No 22-set containing one cheapest extension, nor a 112 set with exactly two differently labelled cheapest extensions, is excluded by these bounds.

## Inputs and projected pair distances

Use the [tight-family theorem](https://github.com/mxym/math/commit/48f6494d2fca4a2bcd46e8db0ca96440145503f4), its [two remaining placements](https://github.com/mxym/math/commit/ac6cd687495b0b63d7d3b79a20cc7a2b88f43b3b), and the [minimum-price extension theorem](https://github.com/mxym/math/commit/829865d7ddb88a303223c6d7d64157a7b8282584). A cheapest source has one of nine labels: choose an original three-group and the distinguished source in it at distance 21. Its distances to the other two of that group are 14 and to all other 18 originals they are 19. Its oriented finite residue is the same as that of its chosen group. Different original groups have orthogonal residues. Every cheapest source also forces a [genuine 127](https://github.com/mxym/math/commit/4bd399aec1bb9c266da198243b93942cb85954b5).

Take the real basis of 24 fields 1,D_P,D_H,b_1,...,b_21 and its Gram matrix G. The upper corner block is [[99,−22,−22],[−22,50,−20],[−22,−20,50]], with column (−33,26,−2) against every source. The original source dot products are 37 minus their distances (19 across groups, 21 inside, 14 on the prescribed four matching edges). For each possible new label i, Y_i is its 24-vector of products in this basis. Exact elimination gives the following projected dot products H_ij=Y_i^T G^{-1}Y_j and leftover squared norm R=37−H_ii:
  
| original layout | identical labels | same group, different distinguished sources | different three-groups | R |
|---|---:|---:|---:|---:|
| 022 | 87853/2700 | 81553/2700 | 79813/2700 | 12047/2700 |
| 112 | 17074/585 | 15709/585 | 15332/585 | 4571/585 |

For distinct additional sources at physical distance r, necessarily |37−r−H_ij|≤R. Across native groups r≡19 modulo seven; r=12 would produce a genuine 024 and r≥19 is too large in both rows of the table. In one group r≡0 modulo seven (the difference has zero residue). A radius-seven difference would give a nonzero *native* square-14 field, impossible at rank 38 by the [original-class inventory theorem](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962). Thus no radius whatsoever remains in 022, and only 14 in 112. All radii were tested over 7..25; smaller ones violate the neutral minimum (apart from equality of sources), larger ones violate the physical support intersection bound.

## A physical 51-versus-55 contradiction for the third source

A possible 112 triple must therefore be in a single original three-group with all three pair distances 14. Its sum w has squared norm 3·37+6·23=249. Its projected square is the sum of its nine entries H_ij, with label multiplicities included. A repeated distinguished label makes the residual negative. If the three labels are distinct the residual is positive, exactly 21/65, so positivity **does not** exclude the triple. Here use actual integral fields instead.

Order the chosen original three-group first, the two other triples next, then the single-edge four-groups (each with matched pair first), then the double-edge four-group. In the above 24-field basis let the following list be coefficients z:
  
    (12,−24,−2;
      2,2,2; 3,3,3; 3,3,3;
      2,2,3,3; 2,2,3,3; 2,2,2,2).
  
Then w plus this physical integral combination has **charge 5 and squared norm 51**. Indeed its square is 249+2 z·(ΣY_i)+z^TGz=51 (summing the three distinct labels), and its charge is 9+z·(−9,2,2,3,...,3)=5. Every integer field of that charge has coordinate sum −55, so its squared norm is at least its absolute coordinate sum, 55. This final contradiction is independent of any shorter-vector existence claims.

The same short certificate gives more for a pair. Suppose two 112 extensions choose the *same* distinguished old source in their common triple. Put that old source first, with coefficient 3 rather than 2 in z, and keep every other coefficient unchanged; equivalently sum the two extensions, the old distinguished source and the original z combination. Since the two extensions are at distance 14 from one another and each at distance 21 from the distinguished old source, this new integer field again has charge 5 and square 51. Thus the two labels in a surviving pair must be different. This argument does not rule out the two different-label case.

## The bound for arbitrary family size

If t of the s further sources cost two against the original family, the others each cost at least three. In 112 any pair among the t costs another unit; in 022 there is at most one such source. Discarding all other nonnegative pair costs gives Q≥4+2t+3(s−t)+C(t,2)≥3s+3; if t=0 it gives 3s+4. No extra source is counted in two different original fibers and no assertion about families without a tight 21-subset is made.

Reproduce: `python -I verify.py` (standard library).
