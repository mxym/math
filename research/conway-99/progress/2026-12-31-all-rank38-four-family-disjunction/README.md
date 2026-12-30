# A four-family disjunction on every rank-38 palette

Zhang, Yongxian

**Theorem.** Every hypothetical Conway (99,14,1,2) graph of station rank 38 has at least one genuine field of type **020, 125, 127 or 230**. The statement holds whether 018, 026, 226 or 337 is present or absent. It excludes the whole four-absence face, not all of rank 38. It strengthens the earlier five-family disjunction by removing the 226 alternative. In the mixed 018/026, no-337 five-family census it eliminates the previously unexcluded formal support `cgk` (226/121/024 in addition to 018/026).

**Inputs to the last contradiction.** Suppose all four displayed families are absent. The [native-123 ceiling](https://github.com/mxym/math/commit/48f0f8b17429a1d528803024698d516e833863f8) gives 2725≤N≤3347 for the unoriented 018 count and G≤1244 for the positive-charge 226 count. There is no empty binary octad of native 22-sets. The [weighted native-basis result](https://github.com/mxym/math/commit/b5204781f4d9a79cf2b276342bcb947015d1a3be) gives at least 25 distinct native 22-sets and F≤1 here. From any 25 choose a centered independent basis of size s=18 by the same increasing-contact greedy algorithm. Denote by m the sum of the actual contact counts of these **selected** sets. The rank inequalities on all their sorted prefixes give m≤cG with c=36/25. This bounds the number of incidences, not merely the number of 018 axes that occur in them. The full native dimension need not be eighteen. All original-coordinate rows are the unrestricted (337-allowed) source plus the previously proven no-127 and true-028 refund rows; ordinary 016 is absent by its 127 injection.

**Couple the two actual frames.** In the centered real eigenspace of dimension 44 let T be the sum of orthogonal projectors onto the genuine 018 axes (one unit vector b/√18 per unoriented axis). Let R=Σ y_i y_iᵀ, where y_i are the unit-normalized centered indicators of the eighteen selected native sets. Thus tr T=N and tr R=s. Let τ be the trace of T on their s-dimensional span V. An axis having no contacts has zero projection there, so 0≤τ≤m≤cG. A contact contributes exactly
```
α = 7²/[18·(22−22²/99)] = 7/44
```
to tr(TR), hence **tr(TR)=α m**. An orthogonal pair contributes exactly zero.

For any two distinct selected sets, their intersection is either one or eight. Their normalized inner products are respectively −5/22 and 2/11. If e pairs intersect in eight, then squaring the 99 site multiplicities gives Σh_i²=22s+s(s−1)+14e while Σh_i=22s=396. Cauchy gives e≥63. Therefore
```
tr(R²)−s = [25s(s−1)−18e]/484 ≤ σ = 1629/121 .
```
This bound uses the *same selected sets* as the contact count.

Let d=26 be the complementary dimension. For any x≥0, the two diagonal blocks of T+xR on V and its orthogonal complement have traces τ+xs and N−τ. Their square-norm sum bounds the full squared Frobenius norm below:
```
tr(T²)+2xαm+x²tr(R²) ≥ (τ+xs)²/s + (N−τ)²/d .
```
In particular, with M=(d tr(T²)−N²)/(d−1),
```
(d−1)M + 2Nτ−(44/s)τ²+2dx(αm−τ)+dx²σ ≥ 0.              (1)
```
The positive contribution dx²σ is an **upper** replacement; no lower bound on the Gram eigenvalues of the selected basis is required.

**Two linear, rational corrections.** Put L=2725, H=3347, K=1244, t=660, z=44t/s, x=(1−α)t/σ=22385/543. Note L−dx−z=21625/543>0. Take either U=HG or U=LG+K(N−L); both are upper bounds for NG. Then (1) implies
```
(d−1)M + 2c[U−((1−α)dx+z)G] + zt+dx²σ ≥ 0.              (2)
```
Indeed the increase of the left side from (1) to (2) is exactly
```
(44/s)(τ−t)² + 2(N−dx−z)(cG−τ) + 2dxα(cG−m) + 2c(U−NG).
```
All four terms are nonnegative. The two envelopes avoid products of unknowns in (2). Finally tr(T²)=(324N+2Σ_i i²a_i)/324 in the original coordinates.

**Exact end.** The ordinary original-221 equalities, inequalities, true-028 refund and the two rows (2) have a rational strictly negative-constant certificate. The verifier rebuilds every term rather than reading a floating system, confirms the complete square identity independently on a degree-two interpolation grid, and checks all 221 coefficients with 97 rational multipliers and a separate nonnegative pivot. This contradicts the four absences. Run `python3 -IBu verify.py` from a full checkout or pass the six original data inputs as in the [preceding unrestricted replay](https://github.com/mxym/math/commit/b5204781f4d9a79cf2b276342bcb947015d1a3be).
