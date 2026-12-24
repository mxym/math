# Unconditional positive odd-payer support throughout rank 38

Zhang, Yongxian.

Use [the rank-38 odd-cover identity](https://github.com/mxym/math/commit/88cef19f4504cda23cd3b361b0ed3f5ee9f790f1). The physical payer population is

    S = (G020+G024+G026)/2 + G335 + G337.

The three neutral raw shells are antipodal and the positive-charge shells count each field once. Map their physical markings into the nonsingular projective directions of the original six-dimensional discriminant space over F7, combine all five inventories there, and cancel every pair on the same direction. Let X be the surviving set and s=|X|; in particular s≤S and S−s is even. Write Y for the odd support of **nonzero** singular Fano directions; f=|Y|. A zero original Fano is not put in Y. All these definitions concern actual graph markings.

At every singular projective point K the pointwise equation is

    n_X(K) + #{e∈Y:e≠K, e⊥K} ≡ 1 (mod 2),

where n_X(K) counts x∈X perpendicular to K. Every pair of different actual Fano lines has real absolute product 1,2 or 4: use [the all-rank prohibition of an orthogonal Fano pair](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394) and the established contact table. Their finite product is this signed product modulo seven, so distinct nonzero actual Fano directions are never perpendicular; in particular different Fano lines cannot share a nonzero isotropic projective direction.

If Y is nonempty take K=e∈Y. The second count then vanishes. Hence n_X(e) is odd; the local even-line circle identity in the odd-cover theorem gives n_X(e)≥5 at **every** e∈Y. If Y is empty, the second count vanishes at every K, so X is again nonempty. This excludes s=0 without any Fano or shell absence. The [previous full nonsingular support theorem](https://github.com/mxym/math/commit/256c13283cadc2c908dfffebc2a6740cbe243737) gives s=0 or s≥32. Thus in every rank-38 candidate
    
    S ≥ s ≥ 32,  and  s ≥ 33 if f is odd.

Here s+f is even by the same point/line identities. In particular no distribution in which *all* five inventories cancel modulo two by original direction is possible, even with arbitrarily many physical markings left before cancellation. This is a full-rank necessary condition; it does not exclude rank 38. Two further readings are immediate. When Y is empty the earlier tighter s≥44 applies; when Y has at least two points, they are in the noncollinear, never the collinear, subcase of the existing two-/three-/four-Fano bounds.