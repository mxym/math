# In maximum 46, ambient rank ten forces the hyperbolic type and three real radical 45-sections

**Zhang, Yongxian.** December 12, 2026.

Let S be a hypothetical binary Sidon 77-set in F₂¹² with maximum affine eleven-width 46. Suppose its centered ambient binomial phase has polar rank ten. Then:

1. Its radical phase is trivial and its sign is **hyperbolic**.
2. All three nonzero normals in the ambient polar radical are actual normals of width-45 sections.
3. At least two of these three actual exterior 32-banks have polar rank four, with nonzero phase on their own radicals.

This is a necessary condition, not an exclusion of rank ten, of maximum 46, or of size 77.

## Fixed physical inputs and the 46-pairing bound

Center S at its XOR; the centered XOR is then zero and all signed nonprincipal Walsh values are in {−15,−11,−7,−3,1,5,9,13}. We use the [published rank-ten ambient and local restrictions](https://github.com/mxym/math/commit/dd58a4552cdb53735b9dff275d355975a51d8e1d). In particular, the ambient radical phase vanishes, at least two radical normals are genuine H45 normals, and each real H46 participates in a real pair of H46s whose XOR of normals is such a radical H45 normal. A real H46 is the affine side 1 of its normal, with Walsh −15; a real radical H45 is the side 0 of its normal, with Walsh +13. Write λ for the number of actual H46s.

For each genuine radical H45 with normal w, write α_w for the number of unordered pairs {u,u+w} of actual H46 normals. Every real H46 belongs to at least one such pair, so λ≤2Σ_w α_w. Fix w and write A45 and B32 for the real banks on its two sides, in common linear eleven-dimensional coordinates. Both true XORs vanish. The [general radical H45 exterior theorem for maximum at most 46](https://github.com/mxym/math/blob/11af2f0af4544fbab6d1d69ff7dd45f7c7cb9bd3/research/theory-2026-12-11/sidon12-radical-H45-exterior-analytic/README.md) gives exterior rank≥4, with nonzero phase on its radical if that rank is four, and the exact identity
```
Σ_x K_B(x) η_B(x) = −1−4K_B(0).
```
Here K_B is the genuine normalized inverse sign of q_B, and η_B is a 0/1 flag of true B-pair sums. The two banks' true pair flags η_A,η_B are disjoint at every nonzero physical point.

Let U be the subspace of rad(q_B) on which q_B vanishes, let d=dim U, and let P=U^⊥ inside the physical eleven-space. As in the fixed rank-ten proof, each α_w pairing restricts to a unique nonzero u∈U with W_A(u)=−15. Indeed both lifts have Walsh −15, so W_B(u)=0, and the true A30 intersection ensures the opposite two 16 banks each have XOR zero. Thus u belongs to the radical of q_B and its weight 16 in B has q_B(u)=0. Always d≤6. The support of K_B is contained in P because every u∈U is a translation symmetry of the quadratic sign.

Set k_A=|Δ_A∩P| and m_A=|A∩P|, where Δ_A is the actual set of unordered pair differences. At nonprincipal u∈U the quadratic polynomial (W_A(u)−1)(W_A(u)−5) is nonnegative: W_A≡1 modulo 4. At W_A=−15 it equals 320. Orthogonality on U and the ordinary second moment give the exact bound
```
320 α_w ≤ Σ_{u∈U{0}} (W_A(u)−1)(W_A(u)−5)
        = 2^d(50+2k_A−6m_A)−1760.
```
The principal polynomial value 1760 is (45−1)(45−5), and m_A≥f₀ where f₀ records membership of the centered origin in S. This bound uses actual physical occupancy and true pair incidence, not an assumed lattice configuration.

- If d=6, the exterior has rank four with nonzero radical phase, so K_B(0)=0 and every nonzero |K_B| is 1/4. The exact identity above forces at least four true B directions in P. Since |P|=32 and both actual pair flags are disjoint and omit zero, k_A≤31−4=27. Hence α_w≤15 if f₀=0, and α_w≤14 if f₀=1.
- If d=5, the exterior has rank six with zero radical phase. Then K_B(0)=±1/8 and the absolute value of its nonzero entries is 1/8. The signed pair sum has magnitude at least 1/2, so again at least four B directions lie in P. Here |P|=64, so k_A≤63−4=59. The upper bounds are 11 and 10 for f₀=0,1.
- If d≤4, elementary summation of W_A on U gives α_w≤floor((45+15·13)/28)=8: use the true principal 45, all other values at most 13, and the same nonnegative sum of actual membership. This is stronger than either general rank-at-least-six upper allowance above.

Thus every α_w is at most 15 or 14, respectively, and if its exterior rank is at least six it is at most 11 or 10.

## Sign and exterior consequences in ambient rank ten

The shifted quartic defect argument in the [fixed rank-ten proof](https://github.com/mxym/math/commit/dd58a4552cdb53735b9dff275d355975a51d8e1d) implies λ≥65 for every ambient rank-ten candidate, regardless of whether its origin belongs to S. If there were just two true radical H45 normals, the preceding bound would give λ≤2(15+15)=60. All three nonzero radical normals must therefore be genuine H45s.

In the notation of the same defect identity, choose any real radical H45 normal w and a radical basis partner t. Both remaining nonzero radical Walsh values are now b=W(t)=13 and c=W(w+t)=13. The actual four transverse sizes are (29,16,16,16); their sizes and the inverse-sign support give the defect bound factor J=1056−k+m=319 at that position. Explicitly, k=Σ binom(n_ij,2)=766 is the true pair-direction count on the kernel support, m=29 its membership count, and the support has 528 positive sign sites. At the origin, for sign s=32K(0)∈{+1,−1}, the defect identity gives
```
108−29 f₀−τ(0)−λ/2
  ≤ (108s + 4(319−(2+f₀)·1_{s=+1}))/32.
```
As in the fixed proof, τ(0)=0 when f₀=1 and τ(0)≤24 otherwise. For elliptic s=−1 the right side is 36.5, giving λ≥95 if f₀=0 and λ≥85 if f₀=1. The preceding genuine pairing upper bounds give λ≤90 and λ≤84, respectively. Thus elliptic is impossible.

For hyperbolic s=+1 the right side is 43−f₀/8, so λ≥82 without the origin and λ≥73 with it. If at most one of the three exterior banks had rank four, then at least two would have rank at least six, and the upper bounds would be λ≤2(15+11+11)=74 or λ≤2(14+10+10)=68, again impossible. At least two exteriors therefore have exactly rank four and necessarily nonzero radical phase. The hyperbolic case with these necessary conditions is not ruled out.

## Reproduce

Run `sha256sum -c SHA256SUMS` and `python3 -B -S verify.py` for the small integer checks. This proof uses actual Fourier and pair identities only.

See the [scoped independent audit](AUDIT.md).
