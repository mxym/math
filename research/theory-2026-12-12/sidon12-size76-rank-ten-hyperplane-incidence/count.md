# A rank-ten 76-point candidate needs at least 229 maximum hyperplanes

**Theorem.** Let S be a Sidon set of 76 points in binary twelve-space: no two different unordered pairs of distinct points have the same sum. Suppose the maximum intersection with any affine hyperplane is at most 45, the point sum g is nonzero, and the quadratic function

    q(v) = k(v)/2 modulo two,   k(v) = #{s∈S : v·s=1},   v∈H=g⊥

has polar rank ten. Then S has at least **229 distinct affine hyperplanes with 45 points**. Every one meets at least **51 others in 29 points**. In particular S has at least **5,840 different affine ten-flats with 29 points**.

These are necessary conditions, not a new upper bound on the unrestricted Sidon problem. The second statement holds for every 76-set satisfying just the Sidon and hyperplane conditions. The first uses the [included rank preliminaries](rank-preliminaries.md) only for the final sharpening at a preserving 40 + 36 split.

## 1. Two halves of the spectrum

Use unnormalized Walsh transforms, whose signs are (−1) raised to a binary pairing; inverse transforms divide by the group size. Denote the transform of S by W. Thus W(v)=76−2k(v), with nonprincipal absolute values at most 14. For v∈H the weights k are even. The polarization of q is the sum over S of the products of its two evaluations, by the weight formula for adding binary vectors. Write a for the nonzero generator of its polar radical, and δ=q(a).

Choose u with u·g=1. Extend q to all frequencies by binom(k(v),2) modulo two, a quadratic since this counts pairs of evaluations. Translate S so that q(u+v)=q(v) throughout H: the initial discrepancy is affine-linear in v, and translating by t changes q precisely by (u+v)·t on this coset and leaves it unchanged on H. Indeed, replacing a weight by 76 minus itself changes the binomial parity precisely for odd weights. The translation also leaves g unchanged. In this calibration,

    ∑_{s∈S} (u·s)(a·s) = 0  in the binary field.

This follows by polarizing the extended quadratic; the extra product of the two weight parities vanishes.

For v∈H set σ(v)=(−1)^q(v), E(v)=W(v), O(v)=W(u+v), T(v)=σ(v) O(v). Away from the principal frequency E has magnitudes 4 or 12 on q=0, and 0 or 8 on q=1. On the odd coset O is 2 modulo eight at q=0 and −2 modulo eight at q=1. Thus

    T ∈ {−14,−6,2,10}.

Let P count the occurrences of T=−14. This counts exactly the 45-point hyperplanes, since only the odd coset can attain magnitude 14, and the larger side is then unique.

On H⋆ = V/⟨g⟩, let m(x) count unordered pairs of distinct points of S whose sum projects to x. Then 0≤m≤2, e=m(0)≤1, and

    E² = 76 + 2 m̂.

Put Λ=32 times the normalized inverse transform of σ, and κ=Λ(0). Then Λ takes values 0,±1, with support exactly the 1,024 labels satisfying a·x=δ and with 528 positive entries. To see this, translate by a to get the support condition. On a complement of the radical, the sign is a quadratic of full polar rank ten, so its Walsh coefficients all have absolute value 32: square and sum over differences, where only zero difference contributes. The sum of Λ is 32 since σ(0)=1. In particular κ is 0 when δ=1 and ±1 otherwise.

## 2. An exact count by physical deficits

Define

    M = ∑_{Λ≠0} m,             D = ∑_{Λ=+1} (2−m),
    n = #{s∈S:a·s=δ},
    w = #{s∈S:a·s=δ and (−1)^(u·s) Λ(s mod g)=−1}.

We claim the identity

    P = −96 + M/4 − n/2 − 4e − 13κ/2 + D/2 + w.           (1)

Here are the moment computations. Write angle brackets for averages over H, b=⟨T⟩=(n−2w)/32, and Z for the number of zeros of E. The zeros lie on q=1, so the average of (1−σ)(64−E²) is 128Z/2048. It follows that

    Z = ∑mΛ − 32e − 192 + 6κ
      = 1920 − M − 2D − 32e + 6κ.                         (2)

Indeed ⟨σ E²⟩=(76κ+2∑mΛ)/32. The even second moment is 76+2e. There are 1,024−32κ frequencies at q=1. Counting the magnitudes in the even second moment therefore gives

    #{|E|=12} = 531 + 32e + 12κ + Z/2.

In the fourth moment this implies

    ⟨E⁴⟩ = 23776 + 320e + 60κ + 3Z.

In both moments include the principal value 76. Over the entire ambient dual the second and fourth moments are 76 and 3·76²−2·76, because the only ordered zero-sum quadruples are paired repetitions. Consequently

    ⟨T²⟩ = 76−2e,          ⟨T⁴⟩ = 10576−320e−60κ−3Z.

The four possible levels satisfy T⁴+8T³−136T²−608T+1680=0, so

    ⟨T³⟩ = 76b + 6e + 15κ/2 + 3Z/8 − 240.

Counting −14 by the polynomial −(T+6)(T−2)(T−10)/3072 now gives

    P = 384 − 16b − 12e − 5κ − Z/4.

Substituting (2) and b proves (1).

For δ=1, the number M counts cross pairs, so M=n(76−n) and n=34,38 or 42. Equation (1) gives P≥236 already. For δ=0 one has M=binom(n,2)+binom(76−n,2) and n=32,36,40 or 44. For κ=−1 this gives P≥239. For κ=+1 the principal label contributes 2−e to D. The lower bounds from (1), simply using e≤1 and rounding up, are

| n | 32 | 36 | 40 | 44 |
|---|---:|---:|---:|---:|
| P at least | 239 | 229 | 227 | 233 |

It remains to sharpen only κ=+1, n=40, e=1 (when e=0 even this size gives 231).

## 3. The odd fibers of the deficit

Assume from now on κ=+1, n=40, e=1. Let C be the size-40 section a·s=0, and C′ the size-36 section a·s=1. Each point sum belongs to {0,g} since a is radical on H. The calibrated relation in §1 makes the sum of C′ zero and that of C equal to g.

Project each into X=ker(a)/⟨g⟩ after translating into ker(a), and retain multiplicities. Write A and A′ for their respective binary second moment matrices, i.e. sums of xxᵀ over their projected lists. Both projected sums are zero, and both sizes are even, so these matrices are alternating and independent of these translations. Choosing the translation of C′ as a vector r with a·r=1 identifies the projected lists with the linear projection of all of S along r and g, split into the two sections. Hence B=A+A′ is nonsingular: it represents the polar pairing on H/⟨a⟩. The signed support of Λ is X. On X write Λ=(−1)^(Q⋆) with Q⋆(0)=0. The polar matrix of Q⋆ is B⁻¹. Indeed q descends to the quotient by a, and shifting in its character sum by the vector representing the linear term under B completes the square. Its mean sign is positive.

Consider precisely the single-pair positive fibers

    R = {x∈X : Q⋆(x)=0, m(x)=1}.

Each contributes one to D. Let t be the binary sum of Q⋆(x) over the projected C list. Equivalently t is the pairing between the quadratic coefficients of Q⋆ and the off-diagonal entries of A, once per unordered pair of indices. We will prove

    |R| even,       ∑_{x∈R}x = 0,       ∑_{x∈R}xxᵀ = A + tB.      (3)

### Moment calculation for the pair counts

All statements in this calculation are over the binary field. The pairs counted by m on X are precisely the within-list pairs from the two projected lists, with distinct indices even in case of repetition of a projected point. For either list its pair-sum moments of degrees zero through three vanish. For degree zero this uses divisibility of the length by four. For higher degrees expand the product of coordinates of a sum: the terms from just one endpoint contribute the original monomial sum, since the length is even. Each unordered nontrivial splitting of the coordinate indices between endpoints adds the product of the two separate moment sums plus the original monomial sum, by subtracting the diagonal. In degrees two and three each split has a singleton and there are one and three splits respectively, so everything cancels. Degree one follows by zero point sum.

On four distinct coordinates i,j,k,l the same expansion leaves the three pairings

    A_ij A_kl + A_ik A_jl + A_il A_jk

for the first list, and likewise for A′. Indeed there are seven splits, and the four with a singleton contribute no separate products. The formula also gives zero on repeated indices by alternation, in agreement with the lower moments.

The indicator of R is m(x)(1+Q⋆(x)) modulo two. Thus the preceding vanishings give the first two assertions of (3). For the second matrix, the only contributions come from contracting the four-coordinate moments with Q⋆. For a symmetric zero-diagonal matrix U representing a list, the contraction is

    t_U U + U B⁻¹ U,        t_U = ∑_{k<l} (B⁻¹)_kl U_kl.

The first term collects the first pairing above. The other two together give the matrix product. Here t_A=t and t_A′=1+t because t_B=1: in a symplectic basis B consists of five exchange blocks and the sum is five modulo two. Equivalently the pairing contracts an alternating form with its inverse bivector and does not depend on the chosen basis. Since A′=A+B, adding the two contractions gives A+tB, proving (3).

### Finishing the bound

If t=0, (3) gives A, which has rank at least two by the rank preliminaries. If t=1 it gives A′, which has rank at least four by the same result since the original 36-list has sum zero. A nonempty list of even size r with zero sum has second moment rank at most r−2: its row code lies in the even-weight hyperplane, whose dot product has the all-ones vector in its radical and rank r−2. Thus R has at least four points in the first case and at least six in the second.

The parity of w is 1+t, since the original sum of C is g, so that ∑_{s∈C} u·s=1 in the binary field. In the first case w≥1. In either case D/2+w≥3. Equation (1) here reads P=226+D/2+w. This proves P≥229.

## 4. Incidences of the maximum hyperplanes

Let A be **any** 45-point binary Sidon set in dimension eleven with every affine ten-section of size at most 29. Translate it to have sum zero, possible by odd cardinality. Write F for its Walsh transform, h=1_A(0), τ for the number of unordered triples of distinct points summing to zero, and α(v)=(−1)^((45−F(v))/4). The exponents are integers by the point sum; they are quadratic modulo two by the weight formula. Put b′=⟨α⟩ and p=⟨α F⟩, now averaging over the eleven-dimensional dual.

The number d of 29-point sections is the number F=13, since F≡1 modulo four. The nonprincipal levels are −11,−7,−3,1,5,9,13. A direct moment identity gives

    d = 69 + 30h + 2τ + 16(p+b′).                              (4)

Indeed the averages of 1,F,F²,F³,F⁴ are 1,h,45,133h+6τ,5985, by counting repetitions. Together with α and αF these determine the seven nonprincipal multiplicities after removing F(0)=45. The attached check verifies the identity by interpolation.

Write J for the normalized inverse of α. For polar rank 2j, put d₀=2^j. By squaring the character sum and summing over differences, J has d₀² nonzero entries, each of magnitude 1/d₀, on an affine 2j-space U. Their sum is 1, so there are (d₀²−d₀)/2 negatives. Also b′=J(0) and p=∑_{x∈A}J(x).

The intersection of A with an affine six-space has size at most nine. Otherwise the augmented columns (1,x) of ten such points have a dependence code of dimension at least three. All its nonzero words have weight at least six by even parity and the Sidon property. In any three-dimensional subcode the weights thus sum to at least 42, but at most 4·10=40 by summing over coordinates. Also an affine nine-section of size c has three companions of sizes at most 29−c, so 45≤c+3(29−c), giving c≤21. Likewise for an eight-section of size r we have 45≤r+7(21−r), giving r≤17.

It follows that p+b′≥−2 in every rank. More precisely for j=0,1,2 the total negative mass is at most 3/2 and the origin costs at most another 1/d₀ (zero extra cost if j=0); for j=3,4,5 we can use −10/8, −18/16, −30/32 respectively by counting points of A on U and including the origin again. Thus h=1 already gives d≥51. For h=0 all j except 2 and 3 also give d≥51 immediately (in ranks zero and two the negative mass alone suffices).

Assume h=0. We need a second moment identity, with η the indicator of the distinct pair sums of A:

    22b′ + 2∑ηJ − 2p = 12 − τ/2.                              (5)

To see it put K=F−1. Then ⟨K²⟩=46 and ⟨K⁴⟩=6256−24τ. Since (−1)^(K/4)=−α, direct evaluation on the magnitudes 0,4,8,12 and at the principal value 44 gives

    K⁴ = 112K²−1152 + 48α(K²−24) + 2048·1680 δ₀.

The inverse transform of K²−24 is 22δ₀+2η−2·1_A. Averaging proves (5). In particular

    12−τ/2 ≤ 22b′ + d₀+1 − 2p

by the total positive mass of J.

For j=3, if b′≥0 then p+b′≥−9/8, as desired. Otherwise b′=−1/8 and p≥−9/8 imply τ≥7 by (5), more than sufficient. For j=2 and b′≤0 we have p≥−3/2, τ≥8 and p+b′≥−7/4; (4) again gives d≥51. If j=2 and b′=1/4, the only remaining possibility with p+b′<−9/8 is p=−3/2. Then A contains all six negative sites in the linear four-space U. The fifteen pair sums of these six points exhaust U∖{0} by Sidon. Consequently ∑ηJ=1−1/4, and (5) gives τ=4. This last case also yields d≥51.

Finally any affine ten-flat cutting S in c points has three parallel companions of sizes at most 45−c, so 76≤c+3(45−c) and c≤29. At c=29 the three sizes are exactly 16,16,15 in some order. Hence exactly two of the three hyperplanes containing that flat have 45 points. Conversely a pair of 45-point hyperplanes meeting in 29 points determines that ten-flat uniquely. Applying the preceding local bound inside each 45-section gives the asserted degree and at least ⌈229·51/2⌉=5,840 distinct ten-flats.

The proof uses no numerical search. Run `python3 check.py` for the elementary arithmetic and moment checks.
