# No native unit 123 can pay ten ordinary Fano lines

Zhang, Yongxian

**Theorem.** In rank 38 without a true 026, any native unit 123 Y is nonorthogonal to at most nine unoriented true Fano lines. In particular P≤9N for N native unit 123 fields. This is a per-field restriction: it does **not** say the entire graph has at most nine Fanos. It does not require absence of 018, positive-shore independence for Y, or any D/marker assumption. The earlier ten-bound shows it suffices to exclude ten payers simultaneously; alternatively [the entire shell has at most ten](https://github.com/mxym/math/commit/57a25eb1bc6fcade1612cb746c6cc31fc92be9af).

## Mark and orientation

Write F_i for the Fanos, oriented at their unique positive payment Y·F_i=7 (native/Fano divisibility and restriction table). The fields Y−F_i are genuine signed-unit 123s. For clarity: the station case is excluded by the ordinary nonnative Fano coset. A nonunit alternative is d_p+F' with F'(p)=−1 by the ordinary 123 classification. Pairing Y=d_p+F_i+F' with F_i gives F_i·F'=−7(1+F_i(p)). Neither an antipodal nor an identical F' works (antipodal would give a station Y). Distinct ordinary Fanos would thus be orthogonal, excluded by [the ordinary no-orthogonal-Fano theorem](../2026-12-24-no-orthogonal-fano/README.md). This is the all-rank orthogonality obstruction, not an assumption that Y has no positive internal edge. Consequently Y and F_i agree in sign on every shared support point; there are seven such points. The fields F_i,F_j have positive mutual product 2 or 4, by [the per-Y signed pair bound](https://github.com/mxym/math/commit/6b13cb1eddb4c822ad4ceae7d080ad32dc878d95). Their four possible coherent, square-residual Gram classes were exhausted in [the ten equality catalogue](https://github.com/mxym/math/commit/be393202602ec2ec8268704fafc82b8ae22376c3). The verifier uses exactly its first four words.

Use S_i for the support of F_i (size 14) and W_i for the invisible vertices (size 15). Split the seven contacts into a_i positive and 7−a_i negative. Thus the signed sum of Y on S_i is 2a_i−7. Put w_i=sum_{W_i}Y. Summing AY=−4Y−2 over W_i, using A1_W=3 on the singly-adjacent layer and zero elsewhere and sum Y=−11, gives w_i=3+3(2a_i−7)=6a_i−18. The remaining vertices have at most 6−a_i positives and 10+a_i negatives, so a_i is 2 or 3. When a_i=2 the set W_i contains **no positive Y vertex**: if it contained j≥1 it would contain j+6 negatives, each with at least two positive neighbors. All those neighbors lie outside S_i∪W_i (W_i independent/anticomplete to S_i), where at most 4−j≤3 positives are left. Distinct pairs of these positives have at most two common neighbors, giving at most 6 negative vertices, a contradiction.

## Exact station projectors

Let Pi=(27I−9A+J)/63 and v=Y+1/9, where the added quantity is the constant vector. Pi is the projection onto the −4 eigenspace, Pi_xx=4/9, PiY=v, and ||v||²=196/9. Let H be the Gram of the ten signed F_i (diagonal 14), and let B be the Gram of b_i=sqrt(63/2)Pi1_{S_i}, namely diagonal 35 / light −1 / heavy −10. Both sets are mutually orthogonal as subspaces. Write
```
T_i=18a_i−49,   v·F_i=7,   v·b_i=sqrt(7/18) T_i.
```
For a vertex x, define s_i=1_{x∈Si}, z_i=1_{x∈Wi}, t_i=−4+9s_i+18z_i. Then b_i(x)=t_i/sqrt(126). Since F_i·F_j equals the total support overlap for each pair, all nonzero F_i(x) have the same sign σ. For empty s take σ=+1. Orthogonally removing the two ten-dimensional source spans from v and from Pi e_x gives the following **necessary exact inequalities**:
```
R_Y = 196/9 − 49·1ᵀH⁻¹1 − (7/18) TᵀB⁻¹T  >= 0,
R_x =   4/9 − sᵀH⁻¹s − (1/126) tᵀB⁻¹t    >= 0,
(Y(x)+1/9 − 7σ·1ᵀH⁻¹s − TᵀB⁻¹t/18)² <= R_x R_Y.
```
All inverses are nonsingular for the four input classes and computed by exact rational Gauss–Jordan elimination. Source overlaps require that z_i=1 and either z_j=1 or s_j=1 cannot occur when ij is heavy. When Y(x) is nonzero and s is nonempty, σ=Y(x). Cases with Y(x)=+1 and z_i=1 are removed for a_i=2 as proved above.

## Two exhaustive physical inventories

Try all 2^10 possibilities for the a_i on each of the four mothers. The first inequality retains 82,74,31,85 respectively. For each of these 272 possible spectra an attached integer certificate rules out one of the following necessary counts.

1. **Six positive stations.** There are exactly six positive Y vertices. At those stations each i must appear a_i times in s, and for i,j the number of simultaneous appearances is at most H_ij/2 (the positive half of the support intersection). The verifier enumerates possible binary s from all compatible three-layer patterns, tests the three inequalities above for x positive, and discards duplicate s only for this inventory. Each of the last 45 price coefficients must be nonnegative, so using these pair upper bounds in place of the true smaller sum is safe.
2. **All 99 stations.** Use all layer choices (s,z), all Y(x) in {−1,0,+1}, and the positive/negative direction σ for F when allowed. The complete row totals start with 99, each |S|=14, each |W|=15, and all four pair intersections SiSj, WiSj, SiWj, WiWj for each i>j. Light totals are 2,2,2,2; heavy totals are 4,0,0,0. Append counts of positive and negative Y vertices (6,17), each positive Y count on Si (a_i), the signed Y sum on Wi (6a_i−18), then each positive Fano shore (7), positive Fano pair intersections (H_ij/2), and both invisible/positive Fano counts (1 for light, else 0). The two per-sign half-intersection counts follow from the even-Fano physical intersection table. All these are equalities.

For each price the checker verifies nonnegative price on every physical column and strictly negative price on its total. It checks that every and only the 272 spectra are accounted for. Exactly 248 spectra fall under the first test and 24 under the second. The compressed data in the checker consists solely of indexed, sparse integer weights; no field samples or pointwise classification are taken on trust. All three projection tests, the station classes, and the signs and totals are regenerated from scratch. Python standard library: `python verify.py`. No numerical optimizer or floating point is used in verification.
Independent standard-library cold replay regenerated all four complete coherent mothers, all 272 signed contact spectra (82,74,31,85), 248 six-positive-station and 24 whole-graph inventory prices. Every prescribed exact integer price passed its full column domain, giving the stated per-native-field upper bound nine.
