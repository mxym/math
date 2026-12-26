# Every seven-dimensional real minus-four subspace needs at least 35 graph sites

Zhang, Yongxian

In any strongly regular graph with parameters (99,14,1,2), the following are upper bounds for the number of triangles supported on n vertices whose induced adjacency has eigenvalue −4 with multiplicity at least k. A dash means that **no such induced subgraph exists**. There is no rank, automorphism, lattice, or station-frame assumption in this table.

|k|n: upper bound on the number of triangles|
|--:|:--|
|4|25: —; 26: 1|
|5|28: —; 29: 0|
|6|31: —; 32: 2; 33: 9|
|7|34: —; 35: 6|
|8|36: —; 37: 4; 38: 12|

In particular, a real −4 eigenspace supported on a common set of sites needs at least 26, 29, 32, 35, 37 sites in dimensions 4,5,6,7,8 respectively. A smaller container could be enlarged to the stated impossible size while preserving its supported vectors. In fact an eigenvector of an induced compression at the global bottom eigenvalue also extends by zero to an actual global eigenvector, by equality in the Rayleigh bound. The estimates at a surviving size do not claim existence.

## Integer outer data

Use the induced adjacency B, with e edges, t triangles, vertex degrees d and M=sum d². Each edge belongs to at most one triangle, so 3t≤e. The lower spectral bound is −4; from the graph projector 0≤3I−B+J/9≤7I we obtain λ_max≤l=3+n/9 and all but the largest eigenvalue ≤3 by the variational principle. Also λ_max≥max(2e/n,sqrt(M/n)). As in the [earlier fourth-moment argument](https://github.com/mxym/math/commit/1cd23a808cd7bdc2e28196001a74a7c43f9d652b),
```
M ≤ (2l−7)2e+n l(7−l),       M ≤ (l−4)2e+4ln.
```
These follow from the compressed projector's square bound tested on 1 and from (B+4I)(lI−B)≥0 tested on 1. There is a further integral exterior bound: the degrees from the 99−n outside sites into the set have sum h=14n−2e and squared sum 12n−2e+2n²−M, by A²=12I−A+2J. For k integers summing to h the least squared sum is (2j+1)h−kj(j+1) with j=floor(h/k). Apply this bound to the inside and outside degree sums. M is even because its parity equals the inside degree sum.

The first five traces of B are n,0,2e,6t and at most 3M−4e−6t for degree four. For the last bound, each distinct pair has at most two common neighbors internally, and an adjacent pair at most one. The squared codegree of an adjacent pair is thus its codegree, not twice its codegree. Summing the diagonal squares and these off-diagonal budgets yields exactly this upper bound. In particular retaining instead of discarding the triangle term in the old polynomial trace prices **306 units per triangle** for the old square (3x²−7x−6)². Here we impose multiple moment constraints simultaneously, stronger than that single polynomial.

## Residual moments and exact proof without estimating roots

Remove k eigenvalues −4 and one largest eigenvalue λ. All r=n−k−1 remaining eigenvalues are in [−4,3]. Scale them by the integer S=256 and let m_j be their j-th power sum. The first three moments m₁,m₂,m₃ are obtained from the displayed graph traces by subtracting the contributions of the removed eigenvalues and then multiplying by Sʲ. For m₄ use the trace upper bound in place of its unavailable true value.

For every real measure on those r remaining scaled eigenvalues the centered 2×2 Gram of x and x² is positive semidefinite:
```
V=r m₂−m₁² ≥0,  D=r m₄−m₂² ≥0,   VD≥(r m₃−m₁m₂)².
```
Also g(x)=(x+4S)(3S−x) is nonnegative on their entire support. The first three moments weighted by g are
```
g₀=12S²r−Sm₁−m₂,  g₁=12S²m₁−Sm₂−m₃,
g₂=12S²m₂−Sm₃−m₄;    g₀,g₂≥0,   g₀g₂≥g₁².
```
This gives another upper limit for m₄. Finally apply the same 2×2 Gram bound with the individual nonnegative weights 3S−x and x+4S.

The checker covers Sλ by **closed** unit integer intervals [u,u+1] from the lower degree bounds through S l. It propagates lower and upper endpoints in exact arbitrary-precision integer arithmetic (all four products are considered when a sign is not fixed). The quantity m₄ is real, so in its upper bound we use **ceiling** of the negative ratio, never a downward rounding. In particular if a lower bound for |g₁| is z and an upper bound for g₀ is a positive c, one uses m₄ ≤ 12S²·upper(m₂)−S·lower(m₃)−z²/c; rounding that right side **up** is safe. The tests retain any interval whose feasibility is undecided, including endpoint equalities. The output bounds are maxima of these rigorous outer domains, not integer-root or floating-point guesses.

## Application to the 231 physical triangle prices

On the [selected N412 frame](https://github.com/mxym/math/commit/918f5d04a0987d36818a3d8c7e99f89bb41cd59c), apply the table to the n exceptional sites, taking any known lower bound k for their genuine real −4 multiplicity. Every negative transformed triangle is wholly exceptional, so all upper bounds on t apply. For example 29/5 allows none, making the full sum of least even nonnegative residues over the 231 actual triangles a lower bound on 3E even at residue one. At 32/6 at most two triangles can receive the −14 correction; at 35/7 at most six.

More generally write t_x for the number of wholly exceptional triangles containing x. Each exceptional edge which lies on no wholly exceptional triangle xy contributes, via its true triangle with a paired tip, at least p(||φ_x+φ_y||²), where p=(0,8,2,10,4,12,6). A wholly exceptional triangle T contributes at least p(||Σ_T φ_x||²) minus 14 if negative. The equivalent simultaneous budget is
```
Σ_(exceptional edges xy not in exceptional triangles) p(||φ_x+φ_y||²)
 + Σ_(exceptional triangles T) p(||Σ_T φ_x||²) −14 N₋
 ≤ Σ_(exceptional x) (deg_C(x)−4−t_x)e_x .
```
To see it, split Σ c_T=3E into the triangles having zero, one, two and three exceptional corners. A site x is the only exceptional corner in exactly 7−deg_C(x)+t_x triangles, each costing e_x. The negative population is also subject to the cubic domination and remote-slot tariffs in the cited theorem. Neither E=212 nor the N412 face is excluded merely by the displayed bounds.

Replay `python3 -I -B verify.py` with Python's standard library.

Independent cold replay returned all twelve exact table entries, PASS, exit status 0.
