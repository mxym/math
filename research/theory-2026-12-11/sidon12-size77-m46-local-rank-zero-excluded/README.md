# A true width-46 bank cannot have local restricted rank zero

**Zhang, Yongxian.** 2026-12-11.

Let S be a hypothetical 77-point binary Sidon set in F₂¹² whose maximum affine eleven-section is 46. Center S by its total XOR. For any actual H46, let g be its actual XOR in the common linear coordinates of its direction, h(u)=u·g, and let q_H(u) be the binomial phase choose((46−W_H(u))/2,2) modulo 2. Then the polar rank of q_H restricted to h=0 is not zero. Together with the [independent local rank-two exclusion](https://github.com/mxym/math/commit/5ad8b0926db1b1a8b9e003185085a645814e4d2c), this gives ranks 4, 6, or 8 for every actual H46. The existing odd Gauss restriction at rank four is unchanged. This is not an exclusion of all maximum-46 or all size-77 sets.

## Fixed local geometry

Use the previously published [size-77 ambient rank theorem](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md), notably its §1 for the following real local geometry. Every H46 has an A30, and its true widths 30 and 16 have XORs g≠0 and zero respectively, independently of the choice of real A30. Those inputs come from the locally scoped upper77 sources Q22/T20/K9/K8-low. We also use the ambient theorem's r_S≥4, and the independently fixed upper bound 77 for inclusion maximality. We do *not* assume ambient rank at least eight.

Let A=H46 be the transverse affine side 1 and B its true width-31 opposite side, in common base coordinates. Their XORs are both g. Every real local width-30 split gives a frequency u with |W_A(u)|=14, h(u)=0, and M_Au equal to 0 or g because it is the XOR of an actual width16 or width30. Thus each such u belongs to the radical of the local polar form on h=0. Translating A alone by t via the ambient linear shear (x,v)↦(x+vt,v) preserves both XORs and all the geometry. On h=0 it adds u·t to q_A; on h=1 it has no effect on the phase. Normalize q_A on the restricted radical to zero, as in the earlier local theorem. Supposing local rank zero, this means q_A≡0 on h=0, and all actual ±14 peaks read +14.

## The actual number of A30s and the true opposite rank

Write N for the number of real A30s in A. On h=0, away from the principal and +14 peaks, A's signed Walsh palette is exactly contained in −10, −2, 6. Thus the polynomial
$$
P(a)=(a+10)(a+2)(a-6)=a^3+6a^2-52a-120
$$
vanishes there, while P(14)=3072 and P(46)=107520=35·3072. Invert on the actual physical quotient V/⟨g⟩ of size 1024. If a bar denotes the sum over the two physical lifts of membership f, pair count η or unordered triple count τ, the constant real term in the inverse of P at quotient zero is
$$
6\bar\tau(0)+84\bar f(0)+12\bar\eta(0)+156=3(N+35).
$$
This follows by substituting the true ordinary identities W²=46+2η̂ and W³=136 f̂+6τ̂, and by keeping the actual 35 principal contribution. Consequently N=17+2τ̄(0)+28f̄(0)+4η̄(0)≥17. No assumption that the quotient projection is Sidon is used.

Each actual A30 belongs to exactly one other H46: the four ten-bank widths in its parallel pencil are 30,16,16,15, since the two lying outside the chosen H46 sum to31 and neither can exceed16. That other H46 has the same nonzero XOR as the given one, because both of its actual width16 mates have XOR0. The difference w of their distinct ambient normals is therefore radical for the true ambient polar form: for a centered S, multiplication by the ambient moment matrix gives the XOR of the actual side1 and this is H46 for either normal. Two different A30s in the given H46 give different other H46s, since their literal affine intersection with the given H46 is the A30 plane. Thus there are at least N distinct nonzero radical normals. Since N≥17, the ambient radical has dimension ≥5, so r_S≤6 by evenness of alternating rank. The published minimum r_S≥4 leaves only 4 or 6.

In frequency coordinates (u,v) for the two ambient lifts, the ambient quadratic phase is
$$
q_S(u,v)=q_A(u)+q_B(u)+h(u)+v(1+h(u)).
$$
The term h is the true cross term of the binomial when both local evaluation weights are odd. Switching v complements the width46 bank, adding 1+h to its binomial phase. The ambient polar form pairs v with the unique h-direction; on h=0 the remaining polar matrix is q_A+q_B. Since q_A is zero there, the genuine rank r of q_B restricted to h=0 is r_S−2∈{2,4}.

One further physical restriction is needed for the finite check. For a true +14 peak of A at u, the radical normal w just constructed has base coordinate u and some lift bit v. Its signed full Walsh is +13 (the real third H45, since S is centered), whereas the other lift w+normal(A) has Walsh −15. Writing a=W_A(u) and b=W_B(u), this means b+(-1)^v a=13, b−(-1)^v a=−15, hence b=−1 and v=0 because a=+14. The radical relation then implies that u is in the radical of q_B restricted to h=0. Moreover q_B(u)=0 from the literal B weight (31−(−1))/2=16. So every one of the N peaks is in the kernel of all r active coordinates of q_B on h=0, and also of its one extra radical coordinate if its radical restriction is nonzero.

## Finite, exact, and complete check

On h=0 put q_B into the ordinary rank-r hyperbolic (type 0) or elliptic (type 1) form with zero radical restriction, or the hyperbolic active form plus one independent linear bit (type 2, nonzero radical restriction). This is the elementary canonical form for binary quadratic functions: in type 2 any chosen active linear terms can be absorbed into the one radical bit. Write d=r or r+1 for the count of these genuine coordinate forms. On h=1, the actual A phase is a linear form ℓ plus a constant δ, because its even restriction is zero. In the fixed basis, ℓ is either in the span of the d coordinate forms or can be used as one additional independent coordinate. Within the span, take representatives of actual Q-isometries; outside, choose the next independent linear form. The checker enumerates all normal classes, retaining δ=0 and 1. This gives 24 cases for opposing rank 2 and 26 for opposing rank 4 (some overlap is harmless). The groups are constructed as actual invertible linear maps preserving Q. For nonzero radical restriction they are the symplectic maps on the rank-r active coordinates with the uniquely compensating adjustment to the extra bit; a subgroup suffices for a covering orbit partition. No assumption is made about the form of q_B on h=1.

Use the exact ordinary and mixed moment rows described in the [preceding local check](https://github.com/mxym/math/commit/5ad8b0926db1b1a8b9e003185085a645814e4d2c), including true bank sizes A46/B31, the ambient signed inequalities b+|a|≤13 and b−|a|≥−15, and the genuine actual mixed intersection bounds from the cross-sum set of size 1,426. The actual upper-77 result implies true inclusion maximality, hence the two real triple-coverage inequalities. The A parity follows its actual phase; for B on h=0 its true Walsh belongs to b≡3 mod4 and q_B(u)=1 exactly when b≡3 mod8. On h=1 only its true b≡1 mod4 is used. Off principal, a=+14 is allowed only when all the genuine d B coordinates are zero, by the physical argument above. Therefore
$$
17\le N\le 2^{10-d}-1.
$$
There is no added ambient quadratic-weight test, no assumption on unused B couplings, and no use of the profile of q_A outside its actual linear/affine phase.

All Fourier rows are normalized by the true count of inactive frequencies. Summing over inactive choices is equivalent to restricting to the dual physical coordinates where the inactive coordinates vanish, so all pointwise Sidon inequalities remain valid. A feasible vector would average over paired frequency and inverse-transpose physical actions; this averages linear inequalities, not sets.

The fixed checker reconstructs exactly those 50 canonical cases, both orbit partitions and every row. For each it adds a fixed positive-integer combination of inequalities and obtains a nonnegative vector of variable coefficients with a strictly negative RHS (least gap 98,304). This needs only Python standard library integer arithmetic. Run python3 verify.py; the original output, fixed SHA-256 and successful exit are in VERIFICATION.txt. No numerical LP result is a premise.

See the [scoped independent audit](AUDIT.md).
