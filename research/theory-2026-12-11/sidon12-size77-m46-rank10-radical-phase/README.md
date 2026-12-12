# The rank-ten ambient radical phase of a maximum-46 Sidon 77-set must vanish

**Zhang, Yongxian.** December 12, 2026.

Let S⊂F₂¹² be a hypothetical binary Sidon set of size 77 with maximum affine eleven-width 46, and suppose its centered ambient binomial phase has polar rank 10. The phase must restrict **trivially** to its two-dimensional polar radical. Moreover at least two of that radical's three nonzero normals must define genuine width-45 sections. Every actual width-46 bank in this ambient rank-ten case has local restricted polar rank six or eight. This is not an exclusion of all ambient rank ten, of maximum 46, or of size 77.

## Fixed geometric inputs

Translate S by its own XOR so that XOR(S)=0. Then W_S(u)≡1 modulo 4, so the nonprincipal values are in {−15,−11,−7,−3,1,5,9,13}. A width-46 section has W=−15 and lies on side 1; a width-45 section has W=13 and lies on side 0. Denote the centered phase by q(u)=binom((77−W_S(u))/2,2) mod 2, its sign by σ, its polar matrix by M, and its two-dimensional polar radical by R=ker M. For centered S the polar matrix is precisely Σ_{x∈S}xxᵀ. Thus M u is the true XOR of the side-1 bank.

Use the [fixed local maximum-46 width and XOR conclusions](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md). Every real H46 contains a real A30, and the opposite 16 in that H46 has XOR zero, whereas XOR(A30) is nonzero. The other actual ten-flat companion sizes of A30 in the ambient space are 16,16,15. Thus A30 lies in exactly two H46s with normals u,v; both have the same nonzero side-1 XOR, so w=u+v is a nonzero member of R. Their symmetric-difference normal w has a true H45 on side 0, composed of A30 and the width-15 companion. In particular W(w)=13 and q(w)=0. The same local XOR statement implies that **no member of R can have W=−15**.

We also use [the fixed exterior theorem for a radical H45 when the global maximum is at most 46](https://github.com/mxym/math/blob/11af2f0af4544fbab6d1d69ff7dd45f7c7cb9bd3/research/theory-2026-12-11/sidon12-radical-H45-exterior-analytic/README.md). Both genuine shores A45 and B32 of such a section have XOR zero in common linear coordinates. The phase q_B has polar rank at least four; when its rank is four it is nonzero on its own radical. This input is not restricted to the already excluded global maximum-45 case.

## A true radical H45 can supply at most 30 genuine pairings

Suppose w∈R is the normal of a true H45. Each unordered pair of H46 normals {u,u+w} restricts to one common nonzero frequency t on the eleven-dimensional direction space of that section. The two ambient Fourier values at those lifts are W_A(t)±W_B(t), both −15; hence W_A(t)=−15 and W_B(t)=0. Their actual intersection is width 30. It splits the opposite B32 into the two genuine 16 companions of XOR zero; thus t lies in the polar radical of q_B (M_B t is the XOR of one half), and q_B(t)=binom(16,2)=0. Distinct unordered pairs of lifts give distinct t.

Let U be the subspace of rad(q_B) on which q_B is zero. It has dimension at most six: rank four gives radical dimension seven and a nonzero restricted phase, while rank at least six gives dimension at most five. At every nonzero t∈U, W_A(t)≤13 by the two genuine nonprincipal ambient lifts. Orthogonality gives Σ_{t∈U} W_A(t)=|U|·|A∩U^⊥|≥0. With principal value 45, at most
```
floor((45+(2^6−1)·13)/(13−(−15))) = 30
```
frequencies in U can have W_A(t)=−15.

If exactly one radical normal is a true H45, every real H46 meets some other H46 across that direction, by its true A30. Translation by w is a fixed-point-free involution on these normals and every pair is one of the pairings just counted. Hence the number λ of genuine H46s satisfies λ≤60 whenever there is exactly one real radical H45.

## The exact defect identity gives λ>60

Let f=1_S, and η, τ, T count unordered distinct pairs, triples and quadruples of S with prescribed XOR. Let K be the inverse Walsh transform of σ, normalized by 4096. Put z=W_S−1. The [shifted quartic identity for the seven values at maximum 45](https://github.com/mxym/math/commit/5cfde031193a6c3a442f4bb41fbbd57baadd8c0c) remains exact at maximum 46 with a defect 49,152 at each of the λ nonprincipal W_S=−15 frequencies: z=−16 and σ=−1 there. Accordingly its physical inverse identity is
```
T−τ = 330−438δ₀−29η+29f+108K+4K*(η−f)+(1/2)Φ,
Φ(x)=Σ_{u:W_S(u)=−15}(−1)^(u·x).
```
At zero, η=T=0 and Φ(0)=λ. Put f₀=f(0), τ₀=τ(0). Then
```
108−29 f₀−τ₀−λ/2 = 108K(0) + 4 Σ_x K(x)(η(x)−f(x)).        (1)
```
If f₀=1 then τ₀=0 by Sidonicity. If f₀=0, the genuine zero-sum triples are disjoint, and 25 such triples would leave two distinct points with XOR zero because XOR(S)=0. Therefore τ₀≤24.

Choose the true radical H45 normal w given by the geometry, and t completing w to a basis of R. Write b=W(t), c=W(w+t). The actual sizes in the four cosets indexed by (w·x,t·x)=(00,01,10,11) are derived by Fourier inversion on these two coordinates:
```
n00 = (90+b+c)/4,   n01 = (90−b−c)/4,
n10 = (64+b−c)/4,   n11 = (64−b+c)/4.
```
The inverse kernel K has support of size 1024 and absolute magnitude 1/32 at every support point. It has 528 positive signs because Σ K=1. Its support is exactly the affine coset defined by matching q on R.

### Nonzero radical restriction

Its kernel in R contains only the one nonzero w, so w is the unique possible radical H45. Since q(t)=q(w+t)=1 and no radial frequency has W=−15, b,c are in {−7,1,9}. The support of K is the true 01 coset, hence K(0)=0. The number k of true pair differences there is n00 n01+n10 n11=(6098−b²−c²)/8, and the membership count there is m=n01. Because the true pair directions are distinct and K has 528 positive sites, the signed sum of η on its support is at most 1056−k. The contribution of −f is at most m in units of 1/32. Here
```
1056−k+m = (2530+(b²−2b)+(c²−2c))/8 ≤ 332.
```
Thus (1) has right side at most 332/8=41.5. Its left side forces λ≥75 if f₀=1, and λ≥85 otherwise. Both contradict ≤60 for the unique radical H45.

### Trivial radical restriction

For the additional necessary condition, both b,c are now in {−11,−3,5,13}. The support is the true 00 coset; write s=32K(0)∈{+1,−1}. Its pair-direction count is k=Σ binom(n_ij,2)=(5790+b²+c²)/8, and its membership count is m=n00. Hence
```
1056−k+m = (2838−(b²−2b)−(c²−2c))/8 ≤ 351.
```
If s=+1, the positive η count loses one possible site because η(0)=0, subtracting two from the signed η bound; the possible negative f count excludes the f₀ points at the positive origin. Therefore the right side of (1) is at most (108s+4(351−(2+f₀)·1_{s=+1}))/32. This is 47 for hyperbolic s=+1 with f₀=0, 46.875 for s=+1 with f₀=1, and 40.5 for elliptic s=−1. In all cases (1) gives λ>60 (in integers, λ≥74,65,87,77 in the respective sign and center cases). A unique true radical H45 would again be impossible, and at least one was already forced. This proves the additional assertion of at least two.

## Real A30 normal sets are sum-free

Fix a genuine width-46 bank H with centered ambient normal u. For every true A30 in H, the geometry already used supplies a second true H46 and thus a direction w on which the ambient radical phase vanishes. In the full affine H, A30 is exactly the side w=0: the two H46s are respectively u=1 and u+w=1. Distinct actual A30s give distinct w. If this direction set contained three distinct w,w′,w+w′, then the corresponding three actual Walsh values of H on these restricted characters would all be +14. Inverting on the real two-bit chart (w,w′) inside H, the 00 nine-flat would have size (46+14+14+14)/4=22. This violates the [genuine global nine-cap 21](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md).

Thus the nonempty A30 normal set inside the d-dimensional ambient radical phase kernel, d=12−r_S−1_{q_S nonzero on R}, is sum-free: it is disjoint from its translate by any one of its own elements, so it has size at most 2^(d−1). Every actual H46 has at most two A30s if r_S=10, and at most eight if r_S=8. This conclusion counts the actual affine cuts, not just abstract normals in a relaxed spectral distribution.

## Further local consequences from six exact moment certificates

Write h_H(v)=v·XOR(H) for the real nonzero XOR of the width-46 bank. The local rank is the rank of q_H restricted to h_H=0. The two fixed local results [rank zero excluded](https://github.com/mxym/math/commit/1d7f7e2c320ba57d197274492e8a8a64486f28d1) and [rank two excluded and rank-four odd Gauss nonnegative](https://github.com/mxym/math/commit/5ad8b0926db1b1a8b9e003185085a645814e4d2c) leave ranks 4, 6, 8. This upper end also follows because any true A30 peak is nonzero and lies in the radical on the even ten-dimensional frequency slice. The [new exact local checks](local-proofs.md) give:

- At local rank four, positive odd Gauss sum forces at least 3 genuine A30s, and zero odd Gauss sum forces at least 10.
- At local rank six, the odd Gauss sum is nonnegative (0 or +128).

Thus a local rank-four H46 is impossible when the ambient rank is ten. When the ambient rank is eight, local rank four is possible only with positive odd Gauss sum. These are still restrictions on hypothetical maximum-46 size-77 sets, not their exclusion.

## Reproduce

Run `sha256sum -c SHA256SUMS` and `python3 -B -S verify.py`. The finite arithmetic checks cover all nine nonzero-radical and sixteen trivial-radical Walsh pairs, the exact defect, the 30-pair upper bound and both signs in (1). This part is analytic. Then run `python3 -B -S verify-local.py` to check the six exact local integer combinations; no numerical library is required.

See the [scoped independent audit](AUDIT.md).
