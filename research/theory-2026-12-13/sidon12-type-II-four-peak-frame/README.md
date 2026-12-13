# Only one frame and a four-peak pattern for the Type II four-cell 24 case

Assume a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at the nonzero radical element, a 36+40 split, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. Take **Type II, physical sizes 4,12,12,12, with cross weights (16,16,24)** in order of label differences 1,2,3. We prove that the frame must have **c=1, a=2** with the four-peak pattern in §5. We do not exclude or assert existence of this last case.

## 1. First two frame exclusions

By §§1 and 7 of [the Type II frame proof](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md), the four-cell must be N. Indeed a distinct zero-sum four-list is a plane of rank two and its marked parity has weight sixteen; a repeated four-list with zero sum consists of two equal pairs and has rank zero. Only N has one of these allowed parameter pairs in each frame. Use the frame parameter a in what follows.

Write qᵢ for the ordinary Walsh sum divided by four modulo two, including at the principal position. In the linear coordinates (y,b) with y=x+la and b=(l,w), §3 of [the cross dichotomy](https://github.com/mxym/math/blob/86de2499a8b75823746b47c7189dfe37b23e8ef6/research/theory-2026-12-13/sidon12-type-II-cross-dichotomy/README.md) shows that A=q_H+q_N has weight 40 and is independent of b. Thus its restriction to b=0 has weight ten. Moreover the coincidence count ρ over the four projected lists in K equals one.

**c=0.** Here N is an affine plane in direction J=⟨16,32⟩, so q_N=1 everywhere on b=0, the annihilator of J. Consequently q_H=1+A there has weight six. But [the four-cell projection lemma](https://github.com/mxym/math/blob/19c435bb5ccce4a029e8f6891731fd3725ae047f/research/theory-2026-12-13/sidon12-type-II-four-cell-projection/README.md) forces weight ten. To recall the numerical step: the two complementary signed planes for H give exactly six odd positions after projection to K/J. Hence the sum of the integer parts of half the multiplicities is three; the number r of coincident pairs after this projection is at least three. At each nonprincipal frequency of b=0, N contributes a square of sixteen, so the ordinary H magnitude is zero or four. With w the weight of q_H on this four-space, Parseval gives

    16(12+2r)=144+16(w−1),

where the term at the origin is 12² and q_H(0)=1. Thus w≥10, a contradiction. Here r refers to the coarser projection, not to the coincidence count ρ in K.

**c=1, a=0.** The marked polar at N has rank zero, so a plane of distinct points is impossible. The two repeated pairs would already give at least two coincidences in K, contradicting ρ=1.

This leaves c=1,a=1 or 2, with N an affine plane. Neither remaining frame is excluded by this argument.

## 2. Coordinates and ordinary parities for c=1

From here assume c=1, a=1 or 2. Use the common linear coordinates t=(y,l,w), with y=x+la in the four-space, and put z=(0,0,1). Write Q(y)=y₁y₂+y₃y₄, E=⟨1,4⟩ in low bit notation, and α(y)=B_Q(a,y), where B_Q is the polar of Q. Both allowed a are nonzero and Q(a)=0. We use the ordinary cell frequencies, not marked frequencies, for all peaks below.

The marked parity of N is (1+l)(1+α(y)) by the frame formula. The polar M_N has image the physical plane J spanned by the functional α and the l-coordinate functional (both acting on t). The actual N list is a translate of J since its four points are distinct and have zero sum. Its ordinary Walsh magnitude is four exactly on J⊥, so

    q_N=(1+l)(1+α(y)).

Let A_H=q_H+q_N, A_D=q_D+q_N and A_C=q_C+q_N over the binary field. By [the dichotomy, §§2–3](https://github.com/mxym/math/blob/86de2499a8b75823746b47c7189dfe37b23e8ef6/research/theory-2026-12-13/sidon12-type-II-cross-dichotomy/README.md), these are A, A+R and R respectively, functions of y only, all zero at y=0. They have four-variable weights 10,10,8, and quadratic parts Q, Q+y₂y₄, y₂y₄. All qᵢ are therefore independent of w: z lies in each polar radical and qᵢ(z)=1.

The complement of the three cross supports consists precisely of the eight points

    S = {(y,l,w): y∈{0,e}},

where e is the unique nonzero common zero of A and R. Indeed the supports have total size 56, depend only on y, and do not contain zero. Moreover e∉E. On E, the three functions A,R,A+R restrict to linear forms. None vanishes identically: for R this follows from balance, since otherwise it would descend to a nonsingular two-variable quadratic; for A,A+R the six zeros cannot contain a plane. In fact each nonzero derivative of a nonsingular four-variable quadratic is balanced, so its six zeros have exactly (6+6−8)/2=2 points in common with their translate by any nonzero direction. Thus the three forms on E are nonzero and pairwise distinct and have no common nonzero zero.

All peaks (nonprincipal ordinary magnitudes eight) must be in S, by the ordinary squared-magnitude bound. In S all qᵢ agree, and by (4) of the dichotomy no nonprincipal frequency is completely zero. Hence every nonprincipal position in S with q_N=0 is a peak of exactly one twelve, and there are no others. In particular:

* If α(e)=1 there are six peaks: S except 0,z.
* If α(e)=0 there are four peaks: the four positions in S with l=1.

Let i run over H,C,D. With Wᵢ=wt(Aᵢ) in four variables and sᵢ the number of its ones on α=0, the six-variable ordinary parity has

    wt(qᵢ) = 16+4Wᵢ−4sᵢ.                                                (1)

In fact q_N has 16 ones and its overlap with Aᵢ has size 2sᵢ. For H,D the number sᵢ is 4 or 6: the sign sum on α=0 is half the sum of the zero and α coefficients of the sign of Aᵢ, namely (−4±4)/2. For C the same calculation gives s_C=2,4 or 6 since the rank-two balanced R has sign coefficients 0,±8. Thus H,D have weights 32 or 40 and C has weight 24,32 or 40. Also the rank table in §1 of the frame proof gives rank four for M_H,M_D and rank two or four for M_C according as a=1 or 2. These are ordinary moment ranks since marking changes only the affine terms of the parities.

## 3. Three peak-count facts

For one twelve write F for the unnormalized ordinary sum, q=F/4 modulo two, M its polar, G the peak set, h=|G|, r the number of coincident pairs in K, and P(v) its number of unordered pairs of distinct indices at physical difference v. All counts retain repeated indices; r≤1 here. Parseval and inversion give

    h = 10+2r−wt(q)/4,
    P(v) = 1 + q̂(v)/8 + h/2 − #{t∈G:t(v)=1}       (v≠0).              (2)

Indeed (F/4)²=q+8δ₀+4·1_G, since q(0)=1. Its transform at zero is 4(12+2r), and at nonzero v it is 8P(v). Thus all h are even and at most six.

At a peak t exactly two indices are in the minority of its evaluations. Their point sum is M t since the total list sum is zero. For two different peaks the minority pairs cannot be the same, since their sum frequency would have magnitude twelve. If they share one index the sum frequency is another peak, and if disjoint it has magnitude four. Also, when v=M t≠0 for a peak t, translating the sign of q by t gives

    q̂(v) = 32−wt(q).                                                    (3)

To see this, q(t)=0 and q(0)=1, so the Walsh coefficient of (−1)^q at v is minus its coefficient at zero. At nonzero v that coefficient is −2q̂(v).

**Two peaks t,t+z cannot be the entire peak set of a rank-four twelve.** Their minority pairs are disjoint since q(z)=1. They have the same difference v=M t=M(t+z), necessarily nonzero or there would be two coincident pairs. Both evaluate to zero on v. If r=1, then wt(q)=40 by (2), and (2)–(3) give P(v)=1, impossible. This r=1 argument does not require rank four.

If r=0, wt(q)=32 and P(v)=2. The remaining eight distinct points, after removing the two disjoint minority pairs, have fixed evaluations at t and t+z, hence lie in an affine four-space with v in its direction. None of their pairs has difference v. Modulo ⟨v⟩ they fill an affine three-space once each, while the two removed pairs become equal pairs. The projected second moment is zero: every quadratic or lower monomial has even sum on the full three-space, and each double cancels. A matrix becoming zero on removing one row and the corresponding column in an adapted basis has rank at most two. This contradicts rank four.

## 4. The six-peak case is impossible

Suppose α(e)=1. The six available positions form the three nonzero cosets of ⟨z⟩ in S. Within a cell, two peaks in different cosets have sum in a third nonzero coset, where the common parity is zero. Thus the sum cannot have magnitude four. By the minority-pair rule the two minority pairs share one index and the sum is a peak of that same cell.

It follows that any cell meeting two cosets must contain all six positions. It meets all three, and h is even, hence some coset occurs twice. Adding its two members to a peak in a second coset gives both members in the third, and then the same rule fills the second.

In such a cell h=6 forces r=1 and wt(q)=24 by (1)–(2). On S all parities equal (1+l)(1+α(y)), with radical ⟨z⟩ for the restricted polarization since α(e)=1. Thus for t in any nonzero coset the vector v=M t is nonzero and exactly four of the six peaks evaluate to one on v (the two other cosets). Equations (2)–(3) give P(v)=1+1+3−4=1, yet t and t+z give different minority pairs with this same difference. This is impossible.

Otherwise every cell meets at most one coset; all three cells must then have a z-pair as their entire peak set. This contradicts §3 for H and D.

## 5. Four peaks force a=2 and C balanced

Suppose α(e)=0. The sum of any two available peaks has l=0 and nonzero ordinary magnitude four in every twelve since q_N=1 there. Hence minority pairs of same-cell peaks are disjoint. One cell cannot contain all four peaks: their frequencies sum to zero, so the product of the four evaluation vectors is constant, whereas correcting each by its majority sign gives exactly eight negative indices, neither zero nor twelve. Thus the three peak counts are 2,2,0 in some order.

By (1)–(2) a zero-peak twelve has r=0 and weight 40. Since ρ=1, one two-peak twelve has r=1 and weight 40, the other r=0 and weight 32. The first cannot take a z-pair by §3. Both two-peak cells therefore have one peak at (0,1,w) and the other at (e,1,w′) for suitable w,w′. In particular both have a minority pair at difference

    d = Mᵢ(0,1,w) = α ∈ J,                                               (4)

since each Aᵢ depends only on y. This uses the physical functional α≠0.

The weight-32 cell must be C. Indeed if it were H or D, (1) gives sᵢ=6. On J⊥, defined by l=0 and α(y)=0, the weight of qᵢ is then 2(8−sᵢ)=4. At every nonprincipal frequency there N contributes magnitude four, so |Fᵢ|≤4 by the common squared-magnitude bound and divisibility by four. Writing r′ for the number of pairs of this twelve identified on K/J, Parseval would give

    16(12+2r′)=144+16(4−1),

hence r′=0, contrary to (4).

Finally a=1 would give rank two for M_C. Its two peaks t,u are orthogonal by q(t+u)=1, q(t)=q(u)=0, q(0)=1. Their images are nonzero since C has no repetition. In the nonsingular alternating two-space modulo the radical, two nonzero orthogonal vectors must be equal. Hence M_C(t+u)=0. But t+u=(e,0,w+w′), so the polar of q_N kills it by α(e)=0 while the polar of R does not, since e∉E. This contradicts q_C=q_N+R.

Thus only c=1,a=2 with α(e)=0 remains. C has two peaks and weight 32; one of H,D has two peaks and the unique projected coincidence, and the other has no peaks. Both have weight 40. These conditions are not claimed sufficient.

Proof archive: `sidon12-size76-40-type-II-four-peak-frame.zip`, SHA-256 `1525323c73179870f3413df987f51989e6a7e95839ffde3912b9f161d06d6afb`.
