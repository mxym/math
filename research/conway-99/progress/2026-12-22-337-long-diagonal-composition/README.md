# Two small-summand laws for the long diagonals of native 337 rectangles

**Zhang, Yongxian.** On the rank-38 terminal-six face, take actual rectangles of same-positive-pair 337s: disjoint signed differences consisting of one original/native radius-14 side and one nonnative short side of radius s=10 or 11. The two opposite long diagonals have radius 14+s. The bounds in this note are on rectangles carried by an actual diagonal, not arbitrary pairs, raw fields, or hypothetical placements of a short-sum identity. We use the [prior geometric price](../2026-12-22-337-nonnative-low-deficit/README.md) (alternatively [commit 7ff70d7](https://github.com/mxym/math/commit/7ff70d78ff8607b0484d7291e03e13546fc9564c)).

### A fixed long diagonal

Orient a fixed actual long pair and let z be its full difference. For each supporting rectangle, f_i is its aligned signed short side toward the second long endpoint; both f_i and d_i=z-f_i use only coordinates of z in their original signs, with disjoint supports of sizes 2s and 28. They determine the rectangle uniquely for this fixed oriented diagonal. Distinct f_i,f_j give a nonzero native difference d_i-d_j=f_j-f_i of genuine intermediate 337s with the same positives. All such nonzero native radii are 14 or 21: their squared norm is divisible by 14; the physical radius lies in [10,25] on this face. Its radius is also at most 2s, since the two f supports are of size 2s and are aligned with z. These facts do not require T_native=0.

* **s=10.** Only native radius 14 is possible; hence f_i·f_j=6, z·f_i=20. If three rectangles used the diagonal, z-f_1-f_2-f_3 would be a neutral integral field of squared norm 48+3·20+6·6-6·20=24. This cannot have a double of any sign: subtracting its signed station would give absolute charge one and squared norm ≤19, below 21 by the [charge-one floor](../2026-12-22-337-radius19-edge-inverse/README.md) (see also [its public commit](https://github.com/mxym/math/commit/7cbd84c54ad1d169b2c83919ea841ae80da90b55)). Thus it would be a forbidden signed-unit 024. **At most two rectangles** can use a radius-24 diagonal (formerly five).
* **s=11.** The possible f_i·f_j are 1 or 8. But g_ij=z-f_i-f_j is neutral with norm 6+2(f_i·f_j), so 1 gives a nonzero field of norm 8, below the neutral floor 14. Thus the dot is always 8 and each g_ij is a true signed-unit 022 (a double would give absolute charge one norm ≤17). No g line is an f line: z·g=6 while z·f=22. The g-outputs have fixed orientation via z·g=6 and are distinct: equality would identify f_i+f_j, whose decomposition is unique inside the linearly independent set with Gram 14I+8J. In particular, for m rectangles, **m(m+1)/2 ≤ G022/2**, where G022/2 counts all physical unoriented 022 lines. Combine with the earlier unconditional m≤7. A low control with G022/2=1 allows at most one rectangle per radius-25 diagonal.

### Recomputed physical demands

Use D_t=Σ(t-r) over unordered co-positive pairs, Z the number of eligible (P,native 028 direction) keys, Δ the original native-028 deficit, and Y_r the nonnative pair census. The earlier proof gives Z≤1612Δ, D20≥ceil((95B-1462·4158)/3), D21≥ceil((167B-2359·4158)/3). Repeated keys create rectangles R_s with 2R10≤5Y10 and 2R11≤4Y11 by their aligned short sides. The new negative-diagonal credits are 2R10≤**2**Y24 and 2R11≤m25·Y25, m25≤7 from the old unconditional bound, or use the triangular source cap. The short-side multiplier in D_t after subtracting the long diagonal and paying each short side is
```
 c_s=(t-s) + max(0, t-14-2(14+s-t)/m_long)·m_short/2
          (m_short = 5,4; m_long = 2,m25).
```
Taking maximum including direct nonnative short terms gives C20=127/7 and C21=152/7 unconditionally, or C20=15,C21=21 if G022/2=1. Consequently D_t≤(t-14)Z+C_t Σ_(r<t)Y_r. Applying the [exact low branch deficit ceilings](https://github.com/mxym/math/commit/2aa7bbb5f9a08279f4af8e454c498c018be62d7b) gives:

| B | native Δ ceiling | nonnative radius ≤20 lower (previous) | new lower |
|--:|--:|--:|--:|
|99,381|149|22,797|26,772|
|99,382|150|22,357|26,255|
|99,383|152|21,474|25,218|
|99,384|153|21,034|24,701|

Under separate Δ≤100 at B≥99381, the two all-census demands are ≥8,463 at radius ≤19 and ≥52,235 at radius ≤20. If moreover G022/2=1, these become **10,236 and 54,012**. At G335=3 and this latter control, after removing the [priced radius-19 subtypes](https://github.com/mxym/math/commit/30366a8f302649b93061bd697f9cd95010a2b48f) with weight one, ≥9,775 nonnative pairs have radius ≤18 or radius 19 with independent shared far negatives, each of which must meet every edge on the shared private-zero set. This is not universal at the four listed B. No endpoint has moved.

`python3 verify.py` checks the new integer/arithmetic part. The previous proofs provide the explicitly used packet caps, original deficit ceilings and affine D-bounds.
