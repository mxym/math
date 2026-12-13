# A nine-point solid forces width 44 or 45, without a Gram restriction

Author: Zhang, Yongxian.

**Claim.** Let X be a 118-cap in PG(6,3) with at most 19 points in every projective four-space. If a projective solid J contains nine points of X, then some hyperplane through this very J contains 44 or 45 points of X. No maximum hyperplane-width or Gram hypothesis is needed.

**Proof.** By mxym/math 159e902e6994813f1d06b7287a688b1244bc9c62, every four-space through any nine-solid has at most eighteen cap points. Equivalently one may stipulate this as a hypothesis for every nine-solid, using also the bound of nine on solids (9c7b21213266e25a8e82eb2ea91e4128d77532de).

In the quotient plane PG(2,3) by J, put d_y=18−k_y for a point y whose associated four-space has width k_y. Then d_y≥0, and Σ d_y=8 by Σ k_y=118+12·9. For a line ℓ put s_ℓ=Σ_{y∈ℓ}d_y. Its hyperplane has width 45−s_ℓ.

Suppose all s_ℓ≥2. Write t_ℓ=s_ℓ−2. Then

    Σ_ℓ t_ℓ = 4·8−2·13 = 6,       Σ_{ℓ∋y} t_ℓ = 3d_y.

The second equality holds because the four lines through y cover the quotient plane once with three extra copies of y. Take a line with t_ℓ>0. At each of its four points the incident t-sum is a positive multiple of three. Adding over those four points gives 6+3t_ℓ≥12, so every positive t is at least two. Equality t_ℓ=2 would make all four incident sums exactly three, requiring another line of weight one through each of those points, impossible. Thus each positive t is at least three. Their sum six implies a single weight six or two weights three.

Consequently all s_ℓ are 2 modulo three, so all widths through J are 1 modulo three. This contradicts the two-panel result c9729be8fb1d93dea4840dcdbb4af959d56c1cf8; it requires only the stated four-space bound and the absence of nine-solids within 19-cuts. Hence s_ℓ≤1 on some line as claimed. In particular the two possible weight patterns in the contradiction account for exactly 13+78=91 unordered placements; no distribution search is needed.

**Corollary.** If the maximum hyperplane width of a 118-cap is at most 46, then some nine-solid exists by 214d7cec3210e05c0e0932c12b3f656564011760. If additionally every four-space has width at most 19, each nine-solid is in at least one 44- or 45-section. The extra four-space hypothesis is not silently imposed on all width-at-most-46 instances.
