# A closed star and an independent signed 123 force seven minus-four directions to use at least 39 sites

Zhang, Yongxian.

In any SRG(99,14,1,2), a set Y containing N[p], supporting a signed-unit integer charge-one field s of norm-square 23 with its six positive sites independent, and supporting at least seven real neutral −4 modes has **at least 39 sites**. This is unconditional, independent of any modular rank or palette. Padding permits us to prove this for exactly n=38. The [previous analogous six-mode theorem](https://github.com/mxym/math/commit/2c5ac1b856da18aaff2273a5cc8eb2b5f8d2d327) only excluded 36 sites with six modes.

## The 38-site affine calculation

Write m=n−36, e=e(Y), T=T(Y), H=Y∖{p}, U=N(p) and R=H∖U. Here |U|=14, |R|=23, T≥7, T_H=T−7. The native d_p=(3I−A)e_p is supported on Y. It annihilates all +3 modes and has sum −11, independent of the seven supported neutral directions. On restriction to Y the +3 eigenspace therefore has dimension at most n−8=30, so at least 54−30=24 true +3 modes are supported outside Y. Both the two-sided spectral and the complementary walk test must use this extra direction.

Set q=(A−3I)1_Y−4·1, a=s_p. This time q is **not neutral**: its charge is −m=−2 and its sum is 11m=22. Using A²=12I−A+2J,
```
 q_p=7,       q_i=d_Y(i)−7 on Y,     q_i=d_Y(i)−4 elsewhere,
 ||q||²=2n²−67n+1584−14e,            q·s=q·d_p=49−2m.
```
The last identity uses Σ_Y s=−11 and the supported station. Also ||s||²=||d_p||²=23 and s·d_p=7a+2. For integer B,C in −4,…,4 and j in −2,…,2 form z=q+B s+C d_p+j·1. Its charge c=−m+B+C−9j and p-coordinate z_p=7+Ba+3C+j are known. Therefore ||z||²≥z_p²+|−11c−z_p|, using only integrality. These necessary tests give e≤115,121,125 for a=−1,0,1.

Recompute the preliminary centered fourth-moment bound for n=38,k=7 and test all e up to the appropriate cap, T≥7 up to its outward-rational cap. The [two-sided spectral and walk method](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) with 24 complementary +3 modes leaves only a=1 and four (e,T) pairs. The exact regenerated interval for M=Σ_(i∈Y)d_Y(i)² is respectively:
```
 (123,7):1742…1744;   (124,7):1750…1760;
 (125,7):1758…1776;   (125,8):1772…1776.
```
All intermediate M are allowed; these intervals do not assert existence.

## Four exact rooted integer separations

Use the same local rows as the 36-site six-mode closed-star theorem, now with sizes (1,14,23,61) for p,U,R,exterior. The verifier records a site's own sign s_i, degree k into H, degree h into Y, q-coordinate, and B_i=(A1_P)_i, N_i=(A1_Q)_i=B_i+4s_i+2 for the positive and negative sets. Both sign sets are supported in Y, so B_i+N_i≤h. At R and the exterior, k≥2 because both common neighbors with p belong to H. Every H site needs at least l=max(0,k−7) H-triangles. Their total l≤3T_H, on positive sites ≤T_H, on negatives ≤T_H+1 because the unique Q–Q edge has at most one common neighbor. The uniqueness follows by double-counting the 36 P–Q incidences. The field norms, dot products and counts are imposed exactly. The two mixed two-walk equations update with n:
```
 ΣhB+Σ_P h=72+12n,       ΣhN+Σ_Q h=204+34n.
```
The independent checker checks all row signs and nonpositive dual values at each allowed column, plus a strictly positive required right side. All 392 columns of the four systems pass; the minimum strict right side is 42. No optimizer or floating arithmetic is used for verification.

## Consequence at the true rank-six E212 single anchor

On the selected rank-42, no-Fano N333=412, (M,S)=(0,1), E=C=212 single-anchor endpoint (35 nonzero-residue sites and one extra norm-23 station s=Δ_p), let X denote the original 36 exceptional sites and W the true six supported modes. If p has exactly one ordinary neighbor c, the one ordinary negative of s is f(c) for the true ordinary involution f. If f(c)≠c, enlarge X by c and f(c) to get a 38-set Y. It contains N[p] and supports s. The neutral field s−d_p is supported on Y and has nonzero opposite coordinates at c and f(c), so it is independent of W (all of W vanishes there). Thus Y would support seven neutral modes, contradicting the theorem. **At t=1 the ordinary neighbor must be a fixed point**, not a transposition endpoint. In the fixed case s−d_p is supported on X; it must then belong to W, since seven supported modes on X would contradict the [palette-free t≤2 theorem](https://github.com/mxym/math/commit/43ef8160c4cace2c16e24c77fea556cb7775b58d). The fixed case is not resolved by this argument.

Reproduce: `python3 -I -B verify.py /path/to/2026-12-26-all-minus4-six-at-least33`.
