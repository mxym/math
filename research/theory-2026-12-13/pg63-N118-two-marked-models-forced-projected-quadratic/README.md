# A projection quadratic forced to vanish, with no exterior quadratic hypothesis

Author: Zhang, Yongxian.

## Three distinct assertions

Take the seven marked 46-point sections of mxym/math 54327b674f07d0fec0295313ab3e830462b330ca in PG(6,3). Coordinates, a,b, and the 4×6 matrix R are as in that note. The 72 exterior points have labels x∈F₃⁶. Put T=Σx. W denotes the eight 19-point cuts in H. A companion of a cut means any other ambient hyperplane through it.

1. **W alone.** Assume each cut in W has all three companions of size 43. Then T is in ker R=〈a,b〉. This follows because each W normal has all three exterior counts 24, and four such normals give the rows of R. This does **not** give T≠0 or either particular component nonzero.
2. **One selected side.** Write T=t_a a+t_b b. On side a assume t_a≠0 and all 18-cuts of H with normals p(a)≠0 have their three companions of size at most 43. On side b interchange a and b. Either side alone forces, for groups 0 and 1,

       q(h)=Σ_x (h·Rx)² = 0   for every h in F₃⁴.

   For the other groups the necessary restrictions are in the table below. No full six-dimensional exterior quadratic form is prescribed. In particular this statement imposes no companion condition on the unselected side.
3. **A symmetric application.** For groups 0 and 1 one may therefore assume just T≠0 in addition to W and the bound 43 on companions of 18-cuts whose normals do not annihilate T. Pick a nonzero component and use its side. Indeed an 18-cut has Q_H(p)=46−18=1=(p·a)²+(p·b)² over F₃, hence precisely one evaluation is nonzero. There is no requirement that T itself represent a cap point. There is no assumption of balance on the cuts annihilating T.

For the same two groups the degree-through-three projected moment vanishing and all-directions congruence of 54327b6 also follow in these weaker hypotheses. This is not an exclusion of those sections or a change to a global bound.

## Exact normalization of the selected side

Use side a in the argument, writing a,b in reversed order if b was selected. Negating all exterior labels if necessary makes t_a=1. It preserves H projectively and only permutes residues. Choose the section S of R of the cited computation, and write x=S(y)+ia+jb. Choose p₀ vanishing on S, with p₀(a)=1, p₀(b)=0. The 36 selected normals are oriented as p(s)=p₀+Rᵀs, where s ranges over the 36 actual frequencies specified in traces.json. In particular p(s)·T=1 for every s, including those outside the selected 36.

For Q_X(p)=Σ(p·x)² one has Q_X(p(s))=q(s)+l(s)+c where l is linear. Translating every exterior label by **one** z preserves T and adds 2(p·T)(p·z) to Q_X(p) because 72=0 in F₃. The five rows p₀ and R are independent, so choose z solving 2p₀·z=−c and 2s·Rz=−l(s) identically. This simultaneously removes the affine part. The W histograms remain 24,24,24 because they are only permuted. For any h, hR annihilates T, so q is unchanged. This proof is for one side at a time; it does not choose different origins for different normals in a side or require a shared phase between two separate side tests.

Each W histogram forces q(h)=0 at its projected normal. The ten reduced degree-two monomials and all eight W evaluations give a rank-eight matrix in each case. The two kernel basis words are tabulated in the listed monomial order. Thus there are exactly nine possible q before the 36-row test.

For one of the 36 oriented normals, the three counts are each ≤25, total 72, with n₁−n₂≡1 and n₁+n₂≡q(s) modulo three. They are uniquely determined:

| q(s) | n₀,n₁,n₂ | n₁−n₂ | Σ_j n_j ω^j |
|---:|---|---:|---|
| 0 | 24,23,25 | −2 | −1−2ω |
| 1 | 23,25,24 | 1 | −1+ω |
| 2 | 25,24,23 | 1 | 2+ω |

## Two independent obstruction checks

**Centered mod nine.** Let C send 0,1,2 to 0,1,−1. For v∈F₃, the cube of any integer lift equals C(v) modulo nine. Apply this to i+s·y using centered variables. In the sum over the 72 labels, the pure coordinate cubes in s vanish because each coordinate of y is a W row with exact counts 24,24,24. The constant Σ C(i)³ is congruent to 1 modulo three by p₀·T=1. All remaining coefficients are multiples of three. Comparing with the exact odd histogram value −2+3·1_{q(s)≠0}, subtracting −2 and dividing by three produces a polynomial P(s) of degree ≤3 over F₃ with

    P(s) = q(s)²    on the 36 actual frequencies.

The homogeneous cubic part in reduced variables is

    P₃(s) = Σ_{|α|=3, αᵢ≤2} [3!/(3∏αᵢ!)] s^α Σ_x y^α.

Each W normal h also satisfies P₃(h)=0, by applying the same cubing to h·y without i, since both this count difference and all coordinate count differences vanish exactly. This gives a 44-row system on the 31 coefficients of P. The last eight rows use **only** the degree-three part, not the whole polynomial. The matrix has rank 31 in every orientation. For every discarded q an explicit 44-entry left-null word has nonzero pairing with the right-hand side (q(s)²,0). Thus the scalar tests alone certify every rejection in the table.

For q=0 the only P is zero. As the numerical factors in P₃ are nonzero modulo three, all 16 third moments vanish. The lower ones follow from 72, RT=0 and q=0 by polarization. These moment vanishings do not depend on the chosen translation: substitution in a polynomial of degree ≤3 cannot increase its degree. By the centered addition identity of 54327b6, the function h↦Σ_y (1−μ(y))C(h·y)/3 modulo three, where μ is the projected occupancy, is linear and zero on the W basis. Therefore g_h(0),g_h(1),g_h(2) are congruent modulo three for every h in the notation there.

**Eisenstein check.** For each site y write Z_y=Σ_{x:Rx=y}ω^i. Apply row elimination over Z[ω] to the rows (ω^{s·y}) in lexicographic site order. Subtract integer multiples of earlier rows, negate, and divide a row by π=1−ω when all entries are divisible. Apply *those same operations* to the varying right-hand side from the table separately for each q. In pairs (u,v) representing u+vω, divisibility means u+v=0 modulo three and the quotient is ((2u−v)/3,(u+v)/3). If at any division the right side fails this test then no integral Z can exist. Otherwise reduce modulo π, obtaining equations on the occupancies μ. Append the same eight integer odd rows B_h from 54327b6, with exact right-hand side zero. A left-null word with nonzero pairing is again a contradiction.

The two procedures agree on every retained and discarded q. The entries below are the coefficient pairs in the printed two-vector basis, **not** lift or existence claims. In particular only the stated groups force q=0 by this test.

| Group | Side a | Side b |
|---:|---|---|
| 0 | 00 | 00 |
| 1 | 00 | 00 |
| 6 | 00,01,02 | 00,01,02 |
| 7 | 00,10,12,20,21 | 00,10,20 |
| 8 | 00,10,20 | 00,10,12,20,21 |
| 12 | 00,10,20 | 00,10,20 |
| 13 | 00,10,20 | 00,10,20 |

## Reproduction

Use Python 3.10+ with assertions enabled.

    sha256sum -c SHA256SUMS
    python3 -B verify.py > checked && cmp checked verify.log

The script reconstructs the group representatives and the 24 geometric transports, both orientations, W bases, 36 actual frequencies per side, and both systems from scratch. All entries of traces.json are regenerated and compared. Frequencies, W normals and monomial columns are indexed from zero. Each sub operation uses a previously completed row; div and neg have the meanings above. In a PI rejection DIV gives the row, operation index and two right-hand-side integers before the impossible division. ROW gives the 44-entry witness, its nonzero pairing, and the tested 44-entry right-hand side. SCALAR gives an independent 44-entry witness and nonzero pairing. Winning the two necessary tests is labelled REMAINS.
