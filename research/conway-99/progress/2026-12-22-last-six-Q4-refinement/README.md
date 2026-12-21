# Terminal H=0, Q=4: only T=E=0 remains

Zhang, Yongxian

The [preceding Q5 proof](../2026-12-22-last-six-Q5-exclusion/README.md) leaves Q≤4, and this package handles Q=4 only. The [E=0 affine row](../2026-12-22-last-six-Q6-exclusion/affine/README.md) gives T≤1 at Q=4. In the [E>0 ledger](../2026-12-21-last-six-positive-edge-branches/README.md), E is even, E≤4, E=4 entails Q≤2, and T≥E, T≤5. Thus the cases to check are E=0,T=0 or 1, and E=2,T=2,3,4,5.

Exact rational duals exclude E=0,T=1 and all four E=2 cases. At E=T=0 the two exact bounds give 99,557≤G337≤99,966. This slice is not excluded and the displayed interval is not a graph existence statement. No branch certificate uses a preexisting lower bound on G337, and none assumes integrality of the 11 mask stock variables.

The E=2 four true-ledger coordinates (S_1, F_Q, c, l, rather than the single F_Q in E=0) use the previously published actual all-E 236 ledger. The masks, parity reservation, and partially paired rho bound use the Q5 physical proof. The exact same marked edges giving n−S−3Z≥p_1+u−L_b also give
\[
 R_{\rm good}\ge 3s+p_1+u-L_b,
\]
where s counts the genuine saturated positive matching 3K2+one isolate fields. All their three positive edges have negative caps; nonsaturated flags are disjoint from those 3s flags. The injection is by (true236, marked edge) as in Q5, not by a population of approximate orbits. Since \(6s\ge9S-3n+3Z\) (evaluate a matching with k=0,1,2,3 edges and the one-P3 profile with four isolated positives), the verifier uses exactly the linear row
\[
 2R_{\rm good}-9S+3n-3Z-2(p_1+u-L_b)\ge0.
\]
The same row applies at E=0,T=1. In the all-E rho bound the known shared Q0 count is s_Q=G−S_1, not the full G; the term in V_s is 2s_Q. No same-stock joint fifth-overrun or Q=0-only saturation estimate is used here.

## Replay

The same six pinned arguments as the Q5 proof are required (reduced atlas, stable38 archive, unrestricted, convex, stock, joint). Name the proof data H0-Q4-refine.json.gz, 46,045 bytes, SHA-256 d65c4f83147c32d7c8881deb23f9c415afeeca1c83793586b0055a5a0d663c56. Use the attached standard-library verifier on those six source archives, in the same order. It checks all 7 records on 156, 162, or 165 coordinates without floating point, including the five direct −1 certificates.
