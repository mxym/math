# Six Type II frames and the zero-moment eight obstruction

> [Correction and dependency check](../sidon12-marked-magnitude-erratum/README.md): the local test may allow one marked magnitude twelve. The results and numerical checks below are unchanged.

Keep the [nonconstant two-partition hypotheses](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md): a 76-point binary Sidon set in dimension twelve, width at most 45, nonzero sum g, polar rank ten, q(a)=0 at its nonzero radical element, a 36+40 split, projected 40-side rank two, λ=1/8, Z empty, L nonconstant. Assume **Type II**. We give six simultaneous frequency representatives and necessary size conditions. The size-only tests in §§2–3 and the individual rank tests leave 54 marked rows. We also constrain local projection types; these tests do not certify existence of any row.

Use K for the six-space, Y for a projected cell list in K (with index multiplicity), F for its ordinary Walsh sum, v for the Walsh sum weighted by the marked ξ signs. Write gᵢ=vᵢ/4 mod 2, Mᵢ=∑ yyᵗ for its polar. The [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) gives zero cell sums, physical size patterns 4+12+12+12, 8+8+8+16 or 8+8+12+12, and ∑ Fᵢ(t)²≤64 for each nonzero t. Across the four cells the number of unordered pairs of different indices at the same projected position is one or three; the number at each nonzero internal direction of K is [odd and at most five](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md). On S₁, and also everywhere for any cell of size at most eight, marked magnitudes belong to {0,4,8}. Marked peaks of magnitude eight occur only at p=1. A single marked magnitude twelve can occur in the local test only on S₀ at p=1.

## 1. Simultaneous representatives

Use label order H,N,C,D for the four ordered pairs of part sizes (12,0),(0,12),(8,12),(12,8). In particular H has empty second part and N empty first part. These are sizes of frequency parts, not physical cell sizes.

Use the normal coordinates from [the six-space change of variables](https://github.com/mxym/math/blob/733737ec02c3b57717eadc63a42adb981dd5f959/research/theory-2026-12-13/sidon12-size76-40-type-I-six-frequency-frames/README.md), §§1–2, which use only p,L and the nonconstant affine chart in the change of variables. For t=(x,l,w) the four bits in x have values 1,2,4,8 and l,w have values 16,32. Put

    Q=x₁x₂+x₃x₄,      p=1+Q+lw,     L=l+c,     Sⱼ={t:L=j},
    T=16 in K,        z=32 in K*,   U=T⊥.

Write B for the polarization of Q, and P for the rank-four polarization on U with radical ⟨z⟩. All part indicators are constant along z in their own halves. In the two four-dimensional quotients by z the rank-two indicators have the same Lagrangian direction (a maximal totally isotropic plane), since their common polar has isotropic normal plane. This uses the Type II classification. Identify normals by B.

In either quotient the part of size six with polar B must be Q(x+u) for one u: the linear term determines u and complementation would give ten points. The part of size four is the unique affine plane of the given Lagrangian direction contained in its complement. In fact, after moving the common direction to E=⟨1,4⟩, Q vanishes on E, and Q is constant on a translate of E only for E itself, by E=E⊥. The required four-set is therefore u+E. The last nonempty part is the complement of these two.

The common direction can be sent to E by extending a basis to a symplectic basis. As in the cited change of variables, if S is symplectic, choose the unique shift b with Q(Sx+b)=Q(x). On l=0 act by Sx+b and on l=1 by Sx+d with d arbitrary, using the common w correction B(Sx+b,b+d)+Q(b+d). This preserves p,L. The parameters u for the two six-point parts transform by Su on l=0 and Su+b+d on l=1. Hence we can set the parameter on l=1 to zero, and on l=0 take

    a=0,1,2,

representing zero, a nonzero element of E, and a vector outside E. Here a denotes only this four-bit parameter. Indeed the symplectic stabilizer of E induces its full general linear group by using inverse transpose on a complementary Lagrangian. A vector outside E may first be given any prescribed nonzero coordinate in the complement; the remaining coordinate in E can be changed arbitrarily by a symmetric shear, since a symmetric two-by-two matrix can have any prescribed first column. These actions are joint on the two halves, and the physical lists and signs are transported by the inverse transpose and ξ shear in the cited proof. No independent changes of the four cells are used.

For explicit evaluation set y=x+a for l=0 and y=x for l=1, let h=Q(y), r=1_E(y), s=1+h+r. The marked parity rows in order H,N,C,D are

    (h,0,r,s)                  on S₀,
    (0,h,s,r) + p(1,1,1,1)    on S₁.

This gives the following table of (polar rank, weight gᵢ). The entries can be checked by taking the six coordinate differences and all 64 values of the displayed formula.

| c | a | H | N | C | D |
|---|---|---|---|---|---|
|0|0,1,2|(6,28)|(2,16)|(4,24)|(6,28)|
|1|0|(4,32)|(0,32)|(2,16)|(4,24)|
|1|1|(4,32)|(2,16)|(2,32)|(4,24)|
|1|2|(4,32)|(2,16)|(4,24)|(4,32)|

## 2. The shared peak when c=1

For an eight-list let D₀ be the direction of its affine span, of dimension d. We have im M⊆D₀ by translating into D₀ (the sum is zero and the length even). The augmented matrix of columns (1,y) has rank d+1, and its Gram matrix has zero first row and column and remaining block M. Thus 2(d+1)−8≤rank M.

Suppose c=1 and the cell has rank four and weight 32. The preceding bound gives d≤5. On ker M the derivative of gᵢ is constant in the base point and linear in the direction. This linear function cannot vanish identically: otherwise gᵢ descends to a nondegenerate four-dimensional quadratic, which is not balanced. Its kernel in the two-dimensional radical is exactly ⟨z⟩, since the formula in §1 is independent of w when c=1. Every direction in D₀⊥ belongs to ker M and has zero derivative, because it multiplies the marked transform by one overall sign on the affine span. Thus

    d=5,     D₀⊥=⟨z⟩,     |F(z)|=8.

The last assertion concerns the **ordinary** transform, whose unweighted summands agree there. Consequently in frame c=1,a=2 the physical H and D lists cannot both have size eight. This proof allows repeated indices throughout.

## 3. In frame c=1,a=0, N cannot have size eight

Here g_N=L=1+l and M_N=0. Suppose N has size eight. By the augmented bound its affine direction D₀ has dimension at most three. For every nonzero t in D₀⊥ its ordinary magnitude is eight, so every **other** ordinary transform vanishes there. Inverting these restricted character sums shows each other list is uniform over K/D₀. In particular each other size is a multiple of 2^(6−d), at least eight. This rules out the profile with twelves and forces d=3, with sizes 8,8,16 in the other slots.

The projection of N is all eight points of one translate of D₀, once each. To see this, translate into D₀. The parity of the multiplicity function is orthogonal to all monomials of degrees at most two on this three-space, by even length, zero sum, and zero moment. Those seven monomials are independent and the constant-one vector is orthogonal to all of them, hence the parity is constant. All multiplicities even would cost at least four coincident pairs, impossible. Thus each point occurs once.

The marked parity g_N is invariant under D₀⊥, hence D₀⊥⊂U. By uniformity the restriction of M_H to D₀⊥ as a **bilinear form** vanishes: for any two frequencies there the products of their evaluations sum to zero in the binary field on a uniform three-dimensional quotient (a nonconstant linear form has weight four and two independent ones have intersection two). But on U that form is P. A totally isotropic three-space in U must contain z, since its image in the nondegenerate four-dimensional quotient has dimension at most two. Therefore z∈D₀⊥. By §2, H cannot be another eight. H must have size sixteen.

There are two entries of H and one of each other remaining eight in every D₀ coset. Thus H contributes eight unordered index pairs whose projected sum lies in D₀, one from each coset. At each of the seven nonzero directions N already contributes four pairs; the two other eights contribute none. Oddness and the five-pair bound force **one** H pair at each such direction. The last H pair has projected sum zero in K, i.e. coincident K values in the same cell. This is not a count at zero in X or in the original Sidon set. Since D₀⊥⊂T⊥, we have T∈D₀, so H has just one pair at T and one at zero.

For a last contradiction let m_H and ℓ_H⁻(T) count only H pairs at these two respective projected values, weighted by products of ξ signs. Both absolute values are at most one. The marked H parity is exactly p on S₁ and no marked peak is possible there: at p=1 the parity is odd, at p=0 peaks are forbidden. The unnormalized sum of squared marked H coefficients on S₁={t:t(T)=0} is therefore 20·16. Orthogonality on that linear five-space gives

    20·16 = ∑_{t∈S₁} v_H(t)² = 32(16+2m_H+2ℓ_H⁻(T)).

Indeed the diagonal gives sixteen and the only other surviving ordered pairs have difference in ⟨T⟩. Hence m_H+ℓ_H⁻(T)=−3, impossible. This argument concerns only the specified frame and size.

## 4. The complementary signed planes at H when c=0

This holds for every physical H size. Write a point of K as (y,τ,β), with y in the low four-space, and use σ=±1 for its ξ sign. Project to K/⟨T⟩, keeping β, and define the integer arrays

    m_β(y)=∑ σ (−1)^τ

over the indices with those y,β values. Their transforms u_β(x)=∑ᵧ m_β(y)χ_x(y) obey

    v_H(x,1,w)=u₀(x)+(−1)^w u₁(x).

On l=1 we have L=1, g_H=p=1+Q(x)+w. Thus the value at w=Q(x) is ±4; the other value vanishes because magnitude eight is forbidden when p=0. Adding and subtracting these two values gives

    |u₀(x)|=|u₁(x)|=2,              u₁(x)=(−1)^Q(x) u₀(x).              (1)

For each β we have ∑ᵧ m_β(y)²=∑ₓ u_β(x)²/16=4. This is an equation on **integer signed multiplicities after cancellation**, not on individual indices. The only choices are a single ±2 or four ±1 entries: a magnitude at least two uses the whole square budget. In the four-entry case the coefficient at zero is ±2, so the product of the four signs is negative. Negating all four if needed, write y₀ for the single negative point. The transformed sum has magnitude two at every x, so the four signed terms still have negative product for every x. Hence the four points have XOR zero and form an affine plane y₀+⟨r,s⟩. Its normalized transform is, up to overall sign,

    u_β(x)/2 = χ_x(y₀) (2·1_{x(r)=x(s)=0} − 1).

Its Boolean exponent has polarization rsᵗ+srᵗ, of rank two and image the plane direction. In the single ±2 case the exponent is affine and has rank zero. By (1) the two polarizations sum to the nonsingular polarization of Q. Therefore **both halves give signed four-point planes, their directions are complementary, and the two tensors sum to the polar of Q**.

At the index level we may keep one surviving entry for each of the eight signed positions. The remaining (n_H−8)/2 pairs cancel within their own (y,β) fibers: they either have equal K coordinates and opposite σ, or differ by T and have equal σ. This does not assert that the projection was injective. In particular each β half has at least four entries. At size eight there are no cancelling pairs; the two planes give all eight projected points.

## 5. Restrictions using an eight-list at N when c=0

Here im M_N=⟨16,32⟩ in physical bit coordinates and g_N=l(1+w). Suppose first that the K projection of N is **injective**. By the augmented bound it spans at most four affine dimensions, and it cannot be a full three-flat, which would have moment zero. Its affine direction D₀ therefore has dimension four. Its annihilator U₀=D₀⊥ lies in the four-bit frequency space (l=w=0).

Parseval on K gives 16·16+64h=64·8, where h is the number of marked peaks. Hence h=4. At a peak of this eight-list all signed summands agree, so the peaks form one coset of U₀. That coset lies in p=1. The second differences of p along its direction must vanish, so P restricts to zero on U₀. On the other hand, as in §3, all other cells are uniform on K/D₀. If H had size twelve, each of the four quotient points would occur three times, and the sum of the products of two basis evaluations of U₀ would be three, not zero modulo two. This contradicts M_H restricted to U₀ being P. Thus **an injective N eight-list precludes a twelve-list at H**. No such inference from the peak argument is made for a repeated N projection.

There is a second restriction if both N and C have size eight, now **allowing repeats in N**. We still have dim D₀=4: a smaller dimension would give a three-space or less, in which the parity function of multiplicities can have nonzero second moment, but the only possible repeated pattern for rank two is a plane plus two doubles. To see this, remove an equal pair. Six distinct remaining entries of zero sum would have no proper nonempty even dependency, giving affine dimension four and moment rank at least 2·5−6=4. Thus another pair can be removed, leaving a plane since rank is two. The two doubles must be distinct and off that plane by the coincidence budget. In dimension three their sum is a nonzero plane direction; the four pairs between the doubles plus two on the plane exceed the five-pair bound.

The uniform C projection on K/D₀ has two copies of each value, so M_C vanishes as a form on U₀. In the four-bit frequency space M_C restricts to the polarization of 1_{a+E}, with kernel E. The image of U₀ in the quotient by E is totally isotropic of dimension at most one, giving a nonzero u in U₀∩E. For the full six-dimensional M_C we have E=ker M_C: the parity is 1_{a+E}(x) on l=0 and w+1_E(x) on l=1 and is invariant under E, and the rank is four. If C had a repeated projection, removing one equal pair would leave six entries of zero sum with the same rank four. They span at most four affine dimensions and therefore a translate of im M_C. At u all six ordinary terms agree; adding two more cannot give zero, contrary to uniformity. Thus in this joint size case C is injective.

## 6. Eight-list dictionary at polar rank six

In c=0 this applies to H and D. For any such eight-list Y, the image condition forces full affine dimension. Its sole nonzero even dependency is the entire list by zero sum and augmented rank seven. In particular no repeats occur and any seven points are affinely independent. Every even signing is affine on the indices: affine evaluations give seven independent dimensions, all of even weight.

The ordinary parity q₀=F/4 mod 2 has the specified polar M and q₀(0)=0. Indeed for a linear evaluation row its weight is even, and the second difference of half that weight modulo two gives the dot product of the two evaluation rows. Only the principal coefficient has magnitude eight. Thus (F/4)²=q₀+4δ₀ and Parseval gives weight 28 for q₀. Inverting this square determines all 28 edge sums: at nonzero y the unordered pair count is (4+q̂₀(y))/8. They are distinct by absence of a proper even dependency.

These edge labels determine Y up to translation. Two different edge labels have sum again an edge label exactly when their edges meet. For disjoint edges, equality to a third edge label would give a nonempty even dependency on at most six points after cancellations: the four endpoints cannot equal a two-element set. Hence any seven pairwise adjacent labels are a star of the complete graph on eight vertices. Indeed a pairwise adjacent family containing two edges through one vertex either stays in their star or is contained in the triangle on their three endpoints. Adjoining 0 to the seven star labels gives the original list translated to its center.

For completeness there are exactly 36 such projected shapes up to translation at fixed nonsingular M, before choosing the marking. Every list is an affine image of seven affine basis points with the last point fixed by zero sum. Such a list exists, for instance 0, the six basis vectors and their sum; its moment has rank six by the augmented bound. Any nonsingular alternating matrix is attained by congruence. The physical linear transformations preserving M form a group of order 63·32·15·8·3·2=1,451,520 by counting symplectic bases. Every permutation of the eight points extends to a unique affine automorphism preserving M. None except the identity is a translation: a nonzero translation would repeat a pair direction. Orbit-stabilizer on translation classes gives 1,451,520/8!=36.

The 36 forms q₀ are distinct by star recovery. They are all quadratic forms with this polar, constant zero and weight 28: for the specified gᵢ of weight 28, its 64 translates exhaust the affine-linear corrections of fixed sign of the bias. More explicitly any quadratic with this polar differs from a unique translate by a constant, since the polar is nonsingular, and complementing changes weight to 36. Precisely the 36 translates by t₀ with gᵢ(t₀)=0 have zero constant. For each, signing by χ_{t₀} gives gᵢ and the unique peak at t₀. This must satisfy p(t₀)=1. Thus the single-cell dictionary with the marked parity and positive peak test has exactly the following sizes:

| a | H | D |
|---:|---:|---:|
| 0 | 20 | 12 |
| 1 | 12 | 20 |
| 2 | 12 | 16 |

These are counts for one cell, with overall sign immaterial. They can be obtained simply by counting gᵢ=0 and p=1 in §1. No simultaneous compatibility or lift is asserted.

## 7. Size bookkeeping and controls

An ordinary twelve-list spans affinely in K, since any missing direction gives nonprincipal magnitude twelve. Its moment rank is at least 2·7−12=2 by the augmented bound. A size-four list is either an affine plane, giving rank two and marked weight sixteen by even signing, or two doubles, giving rank zero (four copies of one point exceed the coincidence budget). Thus in c=1,a=0 the empty-first-half cell N has size four or sixteen, not eight or twelve.

Apply just the individual rank tests and §§2–3 to the fourteen permutations of the three profiles. In order (c,a)=(0,0),(0,1),(0,2),(1,0),(1,1),(1,2), the respective surviving size counts are 11,11,11,2,11,8. By sorted profile they are 6 for 4+12+12+12, 19 for 8+8+8+16 and 29 for 8+8+12+12. They are upper lists of cases, not positive examples.

Run python3 -BS controls.py with assertions enabled and compare controls.log. The script checks both six-point parameters over every Lagrangian direction, covering 15·16²=3,840 ordered quotient triples per c. It checks the six formulas and radical derivatives, and prints surviving size indices in its stated order. Finally it gives two different levels of single-cell controls at c=1,a=0:

* The list 0,0,T,T with all positive signs realizes the stated N parity and no marked peaks.
* The sixteen-point graph (x,x₁x₂,x₁x₂+x₁x₃+x₂x₄) with sign (−1)^Q(x) has zero moment, the N parity, the local ordinary bound and local pair capacities. It **fails** the required positive location of five of its eight marked peaks. This is a control for the parity relaxation only.

Neither control asserts an extension to a full chart.

For the rank-six tensor at H with c=a=0 the script additionally performs the 36 star reconstructions. For two adjacent edges, the star is those two together with their common neighbors apart from their sum (the third triangle edge). The code checks all resulting ordinary parities and all 28 edges. On the 20 positive-peak examples it verifies §4 by literal signed projection and all sixteen inverse coefficients in both halves. Finally it checks the two columns of the dictionary table for each a.

Reproduction archive: `sidon12-size76-40-type-II-frames-and-two-planes.zip`, SHA-256 `3ea0035b0a69800c2b3b56e5e8f9f497ca3f92d8399bf4803e922e2ffd7592f1`.
