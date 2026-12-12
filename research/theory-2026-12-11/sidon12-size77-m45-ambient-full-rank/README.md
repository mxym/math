# Maximum-45 Sidon 77 candidates have full ambient polar rank and contain their XOR

**Zhang, Yongxian.** December 12, 2026.

Let S be a Sidon set of 77 points in F₂¹² whose largest affine eleven-flat intersection has size 45. Then the ambient binomial phase of S has polar rank 12, and XOR(S) belongs to S. The latter implies that translating its XOR to zero and deleting that point gives an actual Sidon set C of 76 points with XOR(C)=0, no distinct triple adding to zero, and |W_C(u)|≤12 at every nonprincipal frequency. This is a necessary condition, not an exclusion of maximum 45 or an improvement of the global bound 77.

The only previous theorem used is the [fixed ambient polar-rank floor for maximum 45](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md), which restricts the rank to 8, 10, 12. Neither the intrinsic B32 theorem nor the earlier mixed maximum-45 case exclusions are inputs. A standard-library script checks the finite arithmetic in this analytic proof.

## 1. Exact shifted Fourier identity

Translate S by its XOR, which makes its XOR zero because it has odd size. Below S denotes the translated set. The ambient phase `q(u)=binom((77−W_S(u))/2,2) mod 2` is quadratic; its polarization can also be obtained directly as that of Σ_{a<b}(u·a)(u·b). Translation does not change the polar rank. At every nonprincipal frequency |W_S|≤13 by the maximum-45 assumption, and W_S≡1 modulo 4 since the XOR is zero.

Let σ=(−1)^q and z=W_S−1. For nonprincipal frequencies, if σ=+1 then z∈{−12,−4,4,12}, and if σ=−1 then z∈{−8,0,8}. Both classes satisfy the single exact identity
```
z⁴ = (112+48σ)z² −1152−1152σ + C₀ δ_(u=0),
C₀ = 76⁴−160·76²+2304 = 32,440,320.
```
Write f=1_S and η, τ, T for the actual unordered distinct pair, triple and quadruple sum counts. Hats denote unnormalized Walsh transforms, and K is the inverse transform of σ with denominator 4096. The usual coincidence decomposition gives W²=77+2η̂, W³=229W+6τ̂, and W⁴=17633+908η̂+24T̂. Consequently
```
z² = 78+2η̂−2 f̂,
z⁴ = 18096+920η̂−920f̂+24(T̂−τ̂).
```
Substitution and full inverse transform give the exact physical identity
```
T−τ = 330 −438δ₀ −29η+29f +108K +4K*(η−f).
```
All quantities on the right refer to the true S. In particular η(0)=T(0)=0 by Sidonicity; if f(0)=1, then τ(0)=0. Otherwise the zero-sum triples are pairwise disjoint: a shared point would yield two different pairs with the same sum unless the triples are identical. Hence τ(0)≤25 without making any Fourier-side assumption about real triples.

## 2. Ambient polar ranks eight and ten are impossible

Write a=2^(−r/2). The inverse of a quadratic sign of polar rank r is supported on an affine r-flat, with absolute value a on its support; it has total sum σ(0)=1. For example, squaring the normalized inverse and summing one of the two inputs first leaves precisely the character sum over the polar radical. Thus K has exactly P=(2^r+2^(r/2))/2 positive entries. Put f₀=f(0). Evaluating the physical identity at zero gives
```
108−29 f₀−τ(0) = (108−4 f₀)K(0) + 4 Σ_{x≠0} K(x)(η(x)−f(x)).
```
Since η≤1, the positive sites contribute at most aP to the latter sum. Since f has 77−f₀ other points, the negative sites contribute at most a(77−f₀). Using K(0)≤a gives the upper bound `a(416+4P−8f₀)`. The left side is at least 83 when f₀=0 and is 79 when f₀=1. The upper bound is 60−f₀/2 when r=8, and 79−f₀/4 when r=10. It is strictly smaller in all four cases. The published floor leaves exactly rank 12.

## 3. The XOR point belongs to S

At full rank the inverse sign has no zeros. Put s₀=64K(0)∈{−1,+1}; let e count the true pair differences at positive kernel sites and let m₊ count S points there. The total number of pair differences is binom(77,2)=2926, and f has size 77. Therefore direct evaluation at zero in Section 1 gives
```
2(e−m₊) = 4577 −464 f₀ −16τ(0) −27s₀.
```
If f₀=0, in fact τ(0)≤24. Indeed 25 disjoint true zero-sum triples would leave two distinct points; their sum would be the XOR of S, namely zero, which is impossible. Hence the displayed equality gives e−m₊≥2083 in either sign case. But the total number P of positive kernel sites at rank 12 is only 2080. This forces f₀=1.

For the true C=S\{0}, the Walsh transform differs from S's by −1 identically and XOR(C)=0; triples with sum zero are forbidden by the Sidon condition on S together with 0∈S. Its binomial phase agrees with S's (the half-weight does not change). The pair-difference set of C is the pair-difference set of S with the 76 actual C points removed, since {0,c} realizes c and true pairs are unique. Therefore the number of C pair differences on positive kernel sites is e−m₊+1 if s₀=+1 (hyperbolic), and e−m₊ if s₀=−1 (elliptic). The exact counts are **2044** and **2070**, respectively.

## Reproduce

Run `sha256sum -c SHA256SUMS` and `python3 -B -S verify.py`. The checker verifies the seven nonprincipal Walsh options, the principal correction, both ordinary polynomial expansions, the four rank contradictions and the final center/count arithmetic. The proof itself is analytic.

See the [scoped independent audit](AUDIT.md).
