# Maximum-46 Sidon 77 candidates cannot have ambient polar rank ten

**Zhang, Yongxian.** December 12, 2026.

Let S⊂F₂¹² be a binary Sidon set of size 77 with maximum affine eleven-width 46. This proof rules out ambient polar rank ten of its centered binomial phase. The already established lower and upper rank restrictions leave **ranks 4, 6 and 8**. It does not exclude all size-77 sets.

Use the independently verified [rank-ten reduction](https://github.com/mxym/math/commit/da610064ff3995b2a9ff0cee47f9f48a955b1837): if rank ten occurs, the ambient phase is hyperbolic with trivial phase on its two-dimensional radical R; all three nonzero elements of R are genuine H45 normals, and at least two of the three opposite exterior 32-banks have rank four with nonzero radical restriction. In the same notation the number λ of genuine H46s is at least 82 when the centered origin is absent and 73 when it is present. Each true radical H45 supports at most 15 or 14 genuine H46 pairings in these respective cases. If its exterior rank is at least six, these bounds improve to 11 or 10. We also use the [actual A30 peak/zero-XOR companion and sum-free restrictions](https://github.com/mxym/math/commit/dd58a4552cdb53735b9dff275d355975a51d8e1d), and the [actual Sidon quadruple lower bounds](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md). No cap classification is rebuilt here.

## 1. The actual radical chart and all 15 cases

Center S at its XOR. Choose the two independent real radical H45 normals as transverse coordinates; the third is their sum. Walsh inversion from W(0)=77 and all three W_R=13 gives four genuine banks of sizes 16,16,16,29 at the transverse positions 11,10,01,00, respectively. They live in a common physical ten-space by linear coordinate choice; write A₁,A₂,A₃ for the three 16-banks and D for the 29-bank, in that order. All four actual bank XORs are the same vector γ: each radical direction means the true two-bank width32 on its side1 has XOR zero, and the total centered XOR is zero. The actual center indicator f₀ is the membership of 0 in D. The ambient phase on the base ten-frequency space is a nondegenerate hyperbolic quadratic Q, independent of either radical coordinate.

An actual H46 normal has at least one partner across a nonzero direction of R (from a real A30). Conversely every two actual H46 normals in one R-coset intersect in a real A30: their overlap is (77−(−15)−(−15)+13)/4=30 by the actual real H45 of their difference. Four H46 normals in one coset would give three A30s in a single H46, contrary to the fixed sum-free condition. Thus each occupied R-coset has exactly two or three H46 normals. Its H46s contribute one or three pairing edges, respectively. If y counts the cosets of size three, then 2Σα_w=λ+3y; so y≤2 without the center and y≤3 with it from α_w≤15/14 and λ≥82/73.

Every actual H46 normal annihilates γ. To see this, choose any A30 partner across real radical w for that H46. In the exterior of w, its induced normal t is polar-radical for the B32 phase: the physical split is 16+16 with both true XORs zero. The exterior's original two 16-banks in the radical chart have XOR γ, so the polar image of their original separating normal t₀ is γ. It follows that t·γ=tᵀM_B t₀=0. In base frequency coordinates all H46-containing tuples therefore have h(u)=u·γ=0.

By permuting the three nonzero radical directions, take the first two exteriors to be rank-four with nonzero radical phase. Their normalized sign sums are both zero. If the third has rank four it has the same type. If it has higher rank, its α is at least 11 without the center, or at least 9 with it, since the sum of all α is at least ceil(λ/2) and each of the other two is capped. As in the fixed proof, α counts actual W_A=−15 in U=ker(q_B|rad). At dim U≤4 the linear bound is 8, so the third exterior necessarily has rank six and trivial radical phase. In its hyperbolic sign, the pure exterior moment identity K_B*η_B(0)=−1−4K_B(0) and K_B(0)=1/8 force at least 12 actual B-pair differences of P=U^⊥. Thus the A-pair count there is ≤63−12=51; the same squared-polynomial formula in the fixed proof caps α at 9. This rules out third hyperbolic rank six when the center is absent; when present it fixes α=9. For third elliptic rank six the earlier caps 11/10 apply.

The genuine exterior Gauss sums used are thus (0,0,z), with z=0 for rank-four nonzero radical phase, z=−256 for elliptic rank six, or z=+256 for hyperbolic rank six. For exterior A_i∪A_j they are exactly the sums over all base frequencies of
```
(−1)^binom((32−(b_i+b_j))/2,2) + (−1)^binom((32−(b_i−b_j))/2,2),
```
where b_i,b_j are the real Walsh sums of their 16-banks. These are the actual two lifted frequency values; the principal base frequency contributes 2.

Let ℓ be the unique frequency vector with β_Q(u,ℓ)=u·γ for all u, where β_Q is the nondegenerate polarization. There are exactly three possibilities up to the real orthogonal group: ℓ=0, ℓ≠0 and Q(ℓ)=0, or Q(ℓ)=1. Fix canonical ℓ=0,1,3 in a standard hyperbolic input basis. The table of all cases is the same in each row for those three possibilities:

| ℓ class | no center, third exterior | center present, third exterior |
|---|---|---|
| zero | rank 4/R or rank 6 elliptic | rank 4/R, rank 6 elliptic, rank 6 hyperbolic |
| nonzero singular | rank 4/R or rank 6 elliptic | rank 4/R, rank 6 elliptic, rank 6 hyperbolic |
| nonsingular | rank 4/R or rank 6 elliptic | rank 4/R, rank 6 elliptic, rank 6 hyperbolic |

The missing no-center third-rank-six hyperbolic branch is excluded by α≤9<11, not by a solver. No third rank≥8 or rank-six nontrivial-radical case survives the U dimension bound.

## 2. Actual coordinate orbits and the necessary system

In canonical coordinates Q(u)=Σ_{j=0}^4 u₂ⱼu₂ⱼ₊₁. Write J for swapping each coordinate pair, so β_Q(u,v)=u·Jv and γ=Jℓ. For a nonsingular vector v define T_v(u)=u+β_Q(u,v)v. This involution preserves Q and its polarization. When β_Q(v,ℓ)=0 it fixes ℓ and preserves h. Its inverse-transpose acts by JT_vJ on physical vectors; this identity follows from T_v preserving β_Q and T_v being self-inverse. The verifier generates the orbits with these actual involutions, checks they are exactly the frequency tags (whether u is 0 or ℓ, Q(u), h(u)), and uses their images under J for the physical orbit groups. Hence rows may be averaged over a verified actual linear symmetry, without assuming a physical bank is symmetric or invoking unverified transitivity.

For each nonprincipal base frequency let a=W_D and b_i=W_{A_i}. The actual four ambient lifts are a±b₁±b₂±b₃ with the transverse character signs (the coefficient of the 11 bank is the product of the two others). They lie in [−15,13], all have the sign phase (−1)^Q(u), and contain zero, two or three occurrences of −15; if h(u)=1 there are none. The congruences a≡1−2h (mod 4), b_i≡−2h (mod 4) come from the actual XOR γ. The genuine global nine-cap21 gives |a|≤13; all three actual radical exteriors satisfy |b_i±b_j|≤12 on nonprincipal base frequencies. Equivalently |b_i|+|b_j|≤12. The principal base tuple is (16,16,16,29), giving four ambient lifts (13,13,13,77) in the indicated sign order.

Variables are the nonnegative counts of each allowable tuple per frequency representative (averaged on its true orbit), and the nonnegative actual physical point, pair, triple and quadruple counts of each bank (averaged on the true inverse-transpose orbits). The following are the necessary row families in the verifier:

- Each frequency orbit's normalized mass and each bank's first four ordinary Fourier moments, keeping the true principal. Pair flags are disjoint across the four banks and vanish at zero. Membership is at most one; triple and quadruple rows use genuine nonrepeated representations, τ_i≤floor(n_i/3)(1−f_i), 6T_i+2(n_i−2)η_i≤binom(n_i,2), and T_i(0)=0.
- A cross bank sum A_i+A_j consists of n_i n_j distinct true points. Its autocorrelation is ≤n_i n_j and exactly that at zero. The two disjoint cross sums with equal transverse difference form a true union of size 16·16+29·16=720 in all three cases: their autocorrelation is at least 416 at every point and exactly 720 at zero, and it is at most 720. Cross-disjointness follows from the ambient Sidon property. A four-bank convolution at zero vanishes, and at any target is ≤256, since it is an intersection of translates of a 256-point two-16 sumset and a 464-point other cross sumset.
- For different banks i,j, the mixed third f_i*f_j*f_j is between n_j f_i and n_j, since their first cross sum is injective. For the three banks not indexed by i, the convolution U_i has upper bound min_{j≠i} n_j times (1−f_i): two-bank injectivity bounds the count and any occurrence alongside f_i=1 would give a forbidden true quadruple. For a point missing from bank i, global inclusion-maximality supplies some distinct triple in all of S. In this transverse chart the triple must be all in i, or one from i and two distinct from another bank, or one from each of the other three. This gives exactly the local mixed lower row after removing the diagonal n_j f_i.
- True ambient first four moments on each physical transverse coset come from the actual four lifted values and the true principal tuple there. For a nonzero physical target x the known true bound 293≤T_S(x)+25η_S(x)≤487 follows by pairing actual unordered pair differences in the quotient by x; if η_S(x)=1 remove its actual endpoints first, which are forbidden in a true four-point sum targeting x. At zero T=η=0. True maximality also gives τ_S≥1−f_S, with τ_S≤25(1−f_S) and the sharper 24(1−f_S) at the centered origin because 25 disjoint zero triples would leave two distinct points of XOR zero.
- In the center-present case the genuine puncture C=S without 0 has size 76 and the same pair-direction argument gives 268≤T_C(x)+25η_C(x)≤475 at nonzero x. Indeed without a true pair of difference x the lower numerator is binom(76,2)−2047=803; with such a pair remove its endpoints and their 74 doubled directions, giving binom(74,2)−1973=728. The upper numerator is binom(76,2) or binom(74,2), divided by six. For nonzero x the true relations T_C=T_S−τ_C, τ_C=τ_S−η_C and η_C=η_S−f_S express this extra row as 268≤T_S−τ_S+26η_S−26f_S≤475. All are ambient counts, not proportions in a projected toy chart.
- Genuine exterior Gauss signs and the α_w caps/lower bound for the third exterior are imposed from Section 1; each spectrum quadruple's α contribution is its number of unordered pairs of −15 values separated by that fixed radical difference. Likewise the frequency count of three-H46 cosets and λ have their genuine bounds.

The code uses direct unnormalized Walsh moment sums and needs no projection beyond the actual orthogonal orbit averaging above. Auxiliary variables may remain real after averaging, so a contradiction in this larger system rules out the original geometry.

## 3. Fifteen exact contradictions

The bundled standard-library verifier checks one explicitly stored nonnegative integer row combination for every table entry. Every resulting variable coefficient is nonnegative and the resulting right side is strictly negative. It verifies actual row generation and actual involution groups. Numerical optimization proposed the multipliers only; no optimization library is used in verification.

Run `sha256sum -c SHA256SUMS` and `python3 -B -S verify.py`. The proof is complete for ambient rank ten only.

See the [scoped independent audit](AUDIT.md).
