# Missing 020 and 127 costs at least 1,001 genuine 230 fields

Zhang, Yongxian

**Theorem.** Every rank-38 Conway graph with no genuine 020 and no genuine 127 has **G230≥1001**. Genuine 125 and genuine 226 are allowed freely, as are 018,026,121,024,228,337. In particular this is not a no-337 or mixed-entrance statement. The prior [three-family disjunction](https://github.com/mxym/math/commit/378098afa8192ddb5dc5cb235f62551cae93d0b4) gave only positivity under these two absences.

Write W for G230, N for the unoriented genuine 018 count, G for the positive-charge 226 count and J for the number of original-native Hoffman 22-sets. Suppose W≤1000. Use the unrestricted rank-38 original coordinates and exactly the two stated absences plus ordinary 016, whose absence follows from no 127. There is no marker-positivity row and no B0 equality. As before, the no-127 switch forces each genuine 226 to be clean, independently of the presence of 026. The base-221 prices give J≥20, N≥2576, G≤1776. The previous three-Fano bound J≤18 in the presence of three Fanos gives F≤2. Every collection of eighteen native labels spans at least fifteen real centered dimensions by the [hereditary rank theorem](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0); select s=15 independent labels. **There is no case split on the number of native 123s.**

**The terminal source.** Take T=Σ bbᵀ/18 over all N genuine 018 axes and R the sum of the s outer products of the unit-normalized centered selected Hoffman indicators. Put d=44−s, α=7/44 and β=7/18. For the selected subspace, the [common-label projection theorem](https://github.com/mxym/math/commit/a41f4e2f37b4b740f65543a91fc1787f697e27b5) gives τ=tr(P T)≤βG+(1−β)s while m, the selected incidence count, satisfies m≤2G. The [earlier coupled frame](https://github.com/mxym/math/commit/98d50abc0e52a6017853a88d711fa0ca8599e48a) gives M=(d tr(T²)−N²)/(d−1), with
```
(d−1)M+2Nτ−(44/s)τ²+2dx(αm−τ)+dx²σ ≥0
```
for any x≥0. Here σ=[25s(s−1)−18 ceil((5s²−27s)/18)]/484 bounds tr(R²)−s for the same selected labels. For L=2576, K=1776, t either 320 or 340, let z=44t/s, x=(1−α)t/(4σ), A=L−z−dx≥0, and b₀=(1−β)s. The following is a necessary *linear* inequality:
```
(d−1)M +2(βA+2dxα)G +2(βK+b₀)N
        +zt+dx²σ−2βKL−2b₀(z+dx) ≥0.
```
Indeed completing the square gives −44τ²/s ≤ −2zτ+zt. Since N−z−dx≥0, use the two bounds on τ and m separately, then βNG≤β[LG+K(N−L)]. The verifier rebuilds these rows from exact 018 pair counts. The other special terminal row is the [reserved 028 split refund](https://github.com/mxym/math/commit/41fed9119d68a6cb2a8567e3aff821b2f4c925db) with the [real two-owner bound](https://github.com/mxym/math/commit/09bdea30b8c4e3e4037150b545a5b80fa0b65510), valid here because ordinary 016 and genuine 020 are absent. Its lower tangent to the number of native 8-intersection pairs is taken at 28 as in the preceding disjunction.

The last exact price is strictly contradictory. Run `python3 -IBu verify.py` in the full checkout or pass the six inputs listed in the three-family proof. All 221 coordinates, allowed signs and absence tags are checked; the three base prices and terminal price use 176+97+140+146=559 nonzero multipliers. No numerical solver is required for replay.
