# A size-77 binary Sidon set cannot have maximum hyperplane section 45

**Zhang, Yongxian.** December 12, 2026.

Let S be a Sidon set of 77 points in F₂¹², so no four distinct points have XOR zero. We prove that its largest affine eleven-flat section cannot have size 45. Together with the [published maximum-width dichotomy](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md), this forces every hypothetical size-77 set to have maximum width **46**. This does not rule out width 46 or prove an upper bound of 76.

## The actual 76-point puncture

Suppose the maximum width is 45. By [the fixed full-rank, center and pair-count theorem](https://github.com/mxym/math/commit/5cfde031193a6c3a442f4bb41fbbd57baadd8c0c), translate S by its XOR, so that its XOR is zero and it contains 0. Set C=S{0}. Then C is an actual 76-point Sidon set, XOR(C)=0, no three distinct elements have XOR zero, and every nonprincipal Walsh value satisfies |W_C|≤12. Its binomial phase q(u)=binom((76−W_C(u))/2,2) mod 2 has full polar rank 12. Write σ(u)=(−1)^q(u) and K for its normalized inverse Walsh transform (denominator 4096). Put s=64K(0)∈{+1,−1}; s=+1 is hyperbolic and s=−1 is elliptic. All K values are ±1/64. The same theorem gives **exactly 2044** genuine C pair differences on K-positive sites in the hyperbolic case and **exactly 2070** in the elliptic case. Pair differences here are unique because C is Sidon, not incidences in a projected set.

## A seven-value moment calculation bounds positive C-points

Write a=#{c∈C:K(c)>0}. For a nonprincipal frequency put w=W_C(u). Since XOR(C)=0 and |C|=76≡0 modulo 4, w is an integer multiple of 4 and lies in {−12,−8,−4,0,4,8,12}. On precisely these values, with σ=(−1)^binom((76−w)/2,2), the following identity holds:
```
24576 · 1_(w=−4) =
    5760 −2496w +64w² +24w³ −w⁴ +5760σ −960σw.
```
It is checked independently at all seven values. The expression on the right at the principal frequency w=76, σ=1 equals −924·24576.

The ordinary moment totals over all 4096 frequencies are
```
Σ W_C = Σ W_C³ = 0,
Σ W_C² = 4096·76,
Σ W_C⁴ = 4096·(3·76²−2·76) = 4096·17176.
```
Indeed 0 is not a member of C, and three distinct members do not sum to zero, so the first and third moments vanish. In the fourth moment only the repeated-index pair partitions contribute, by Sidonicity. The two signed totals are
```
Σ σ = 4096 K(0) = 64s,
Σ σ W_C = 4096 Σ_{c∈C} K(c) = 64(2a−76).
```
Summing the seven-value identity, using the principal correction and substituting these totals, gives the exact number of frequencies with W_C=−4:
```
n_(−4) = 22 +15s −5a.
```
It is nonnegative. Hence a≤7 if s=+1 and a≤1 if s=−1.

## The actual pair counts are impossible in both signs

The nondegenerate polarization b of q gives a unique linear isomorphism L from physical vectors x to frequencies satisfying b(u,Lx)=u·x for all u. Set Q(x)=q(Lx). By completing the square in the Walsh transform of σ, K(x)=K(0)(−1)^Q(x). The polarization β of Q is nondegenerate. Thus for each fixed c∈C, the functional d↦β(c,d) is nonzero (c≠0). By |W_C|≤12, at most 44 d∈C have β(c,d)=0 and at most 44 have β(c,d)=1.

Partition actual C into the a points with K positive and the b=76−a points with K negative. There are at most ab mixed pairs and at most binom(a,2) pairs wholly in the positive class. For a pair of distinct negative-class points c,d, Q(c)=Q(d), so Q(c+d)=β(c,d).

- **Hyperbolic case:** K-positive pair differences have Q(c+d)=0. Within the negative class each c has at most 43 other eligible mates, since β(c,c)=0 is already among the at most 44 zeros. Hence the number of actual positive pairs is at most
  `43(76−a)/2 + a(76−a) + binom(a,2) ≤ 3975/2 < 2044`
  for a∈{0,…,7}.
- **Elliptic case:** K-positive pair differences have Q(c+d)=1. Within the negative class each c has at most 44 eligible mates, now for β(c,d)=1. Hence the number is at most
  `44(76−a)/2 + a(76−a) + binom(a,2) ≤ 1725 < 2070`
  for a∈{0,1}.

Each strict upper bound contradicts the exact actual count. Thus maximum 45 is impossible.

## Reproduce

Run `sha256sum -c SHA256SUMS` and `python3 -B -S verify.py` to check the seven-value identity, principal correction, signed moment arithmetic and every pair bound. The proof is analytic and uses no branch enumeration, code classification or optimization solver.

See the [scoped independent audit](AUDIT.md).
