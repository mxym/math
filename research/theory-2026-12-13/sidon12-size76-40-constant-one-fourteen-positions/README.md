# Fourteen marked positions in the constant-one case

Assume the [constant-one partition hypotheses](https://github.com/mxym/math/blob/ba85260baf9fbd4bd3a06c7afe0cc5c08ce9acc5/research/theory-2026-12-13/sidon12-size76-40-constant-one-partition/README.md): binary Sidon size 76 in dimension twelve, width at most 45, nonzero sum g, second-weight-bit polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, rank two for the projected 40-side, λ=1/8, Z empty and L identically one. We give a joint normal form for the four selector flats with the cell sizes attached, and a small list of possible **eight-cell projections modulo translation** for each marked position.

Before sizes are attached there are seven selector positions. After the size tests below we need nine marked representatives for 12,12,8,8 and five for 16,8,8,8. These are necessary rows only. Neither the existence of lifts nor the exclusion of either profile is claimed.

## 1. A common three-space suffices

Use the notation of the cited partition proof. On the six-space K* the quadratic sign s sums to eight and has invertible polar matrix J:K*→K. Write B(x,y)=⟨J⁻¹x,y⟩ on K and ŝ(x)=8(−1)^Q(x). The four affine four-flats

    Dᵢ = {t∈K* : t|_{Eᵢ}=aᵢ}

partition K*, with Eᵢ planes in K. The selectors of any two cells disagree on some nonzero common vector. Put Nᵢ={x∈Eᵢ : Q(x)+aᵢ(x)=1} and rᵢ=|Dᵢ∩{s=+1}|=12−2|Nᵢ|. We use the intersection and compatibility results of §§2–4 of the cited proof.

The span R of the four planes has dimension at most three. Take two different planes, with their common line h. Any third plane missing h lies in the three-space of the first two since it meets both. In the presence of that plane, no plane through h outside the three-space can occur. If instead all contain h, at most two different planes are possible as distinct ones require opposite assignments on h. The identical-plane case has dimension two.

The restriction of B to R has rank two: the only alternative is zero, which would make all rᵢ equal to 8 or 12, requiring three values 8 since ∑rᵢ=36. That was excluded in §3 of the partition proof. By symplectic basis extension we may use bit coordinates in which B pairs adjacent bits (0,1), (2,3), (4,5), and R is the low d bits, d=2 or 3. In dimension three take a symplectic pair in R and then its radical vector; the latter has a partner in the orthogonal complement of the first pair. Complete by a symplectic pair in the remaining two-space.

## 2. Signed transport

In these coordinates normalize Q(x) to x₀x₁+x₂x₃+x₄x₅. Indeed Q(0)=0 and the polar is B, so the only correction needed is a linear functional. Translating the common chart frequency by α multiplies ŝ(x) by (−1)^⟨α,x⟩ and provides precisely such a correction. The normalized s(t) is then (−1)^Q(t) in the dual coordinates, by the two-bit transform on each pair.

For a symplectic linear map G of K preserving R let α be determined by

    ⟨α,Gx⟩ = Q(x)+Q(Gx).

The right side is linear. Use the **single** affine frequency map t ↦ G⁻ᵀt+α throughout. It preserves the sign and sends selector aᵢ on Eᵢ to the selector with value aᵢ(x)+Q(x)+Q(Gx) at Gx. In particular Nᵢ moves to GNᵢ. For the sign, this follows by changing x to Gx in the Fourier inversion of ŝ. This transport is available in the actual splitting with marked W character ξ: take any u of W with ξ(u)=−1 and send

    (y,z) ∈ K⊕W   ↦   (Gy, z + ⟨α,Gy⟩ u).

The weighted character at the new frequency on the new point then equals the original one. This transformation fixes W, is invertible and extends by identity on the two label coordinates. It can also be used for the initial frequency translation. All other physical data are transported, not independently re-normalized.

In dimension three, the isometries of R send the pair (1,2) to any u,v in R with B(u,v)=1 and fix the radical vector 4. There are 6·4=24 possibilities. In dimension two there are six. Each extends explicitly: send 8 to the unique vector z in 8+⟨1,2⟩ perpendicular to u,v and leave 16,32 fixed. The program checks the six-bit matrices and all frequency maps in these formulas.

## 3. Selector and size enumeration

The flats in the quotient R* partition it into four singletons for d=2 or into four two-point lines for d=3. Every pair in a binary three-space is an affine line. Its normal plane consists of the vectors of R on which the two endpoints agree. Thus all 105 perfect matchings of eight vertices suffice. The recursion pairs the least remaining vertex with each possible mate, without any group assumption. Seven matchings have only one line direction and belong instead to d=2. Six more have three intersections of size eight and fail the necessary condition above. The other 92 fall into the six displayed orbits, with transfer matrices in maps3.txt. The orbit of singleton sets is recorded in maps2.txt.

For each representative the program enumerates every assignment of the two allowed size patterns. It retains only the following necessary conditions:

* An eight-cell cannot have rᵢ=8.
* If an eight-cell has rᵢ=6, another cell has size twelve exactly when its own plane is isotropic (rⱼ=8 or 12).
* Two eight-cells cannot have intersecting N sets. Indeed an eight-cell with rᵢ=12 has empty Nᵢ, while at rank four each nonzero n∈Nᵢ forces magnitude eight at **the same trivial-sheet frequency** J⁻¹n. Two simultaneous eights contradict the energy bound.

Any permutation of four cell labels is affine on the binary label two-space, since the affine group has order 4·6=24 and acts faithfully. Relabeling is allowed together with all attached data. For a fixed matching the assignment test uses only permutations induced by those signed transports stabilizing that matching. In the table the flats are listed in order of the singletons or paired endpoints in R*; each size word uses C=12, F=16 and 8=8.

| flats | r in that order | matching orbit | size words |
|---|---|---:|---|
| 0,1,2,3 | 10,10,10,6 | 1 | 888F, 88CC |
| 01,24,35,67 | 12,10,6,8 | 12 | 88CC |
| 01,24,36,57 | 12,10,6,8 | 24 | 88CC, C88C |
| 03,14,25,67 | 8,10,10,8 | 24 | C88C |
| 03,14,27,56 | 8,10,10,8 | 12 | C88C |
| 04,15,27,36 | 10,10,10,6 | 12 | 888F, 88CC, 88F8, 8C8C |
| 04,16,27,35 | 10,10,10,6 | 8 | 888F, 88CC, 88F8 |

In particular **all four normal planes are nondegenerate for the 16,8,8,8 profile**.

## 4. Small eight-cell dictionaries in the same K

The following counts describe projected possibilities for an individual eight-cell at a fixed selector, not a count of extensions of a marked row. Independent translations are used to list shapes only; a test of combined cells must restore their relative positions.

Let M=J+uvᵗ+vuᵗ with E=⟨u,v⟩ its normal plane, A=im M. This is the projected second moment. Write D for the affine direction of the eight-list in K. For a nondegenerate normal plane E we have A=E^⊥ under B, and on A the inverse alternating form of M is B restricted to A: indeed M J⁻¹x=x for x∈A. At r=10, N={n} and D has dimension five. Its annihilator is exactly ⟨J⁻¹n⟩ by §4 of the partition proof, so D=A⊕⟨n⟩. At r=6 the direction D=A has dimension four.

**r=10, injective: ten choices.** The augmented binary dependency code of eight distinct points in affine dimension five has dimension two and contains the all-ones word. The two remaining nonzero words must have weight four (weight two or six would give a repeated point). The list is two complementary affine planes with disjoint directions L,L′, since otherwise the affine dimension would be at most four. The matrix M is the sum of their two alternating basic pairs; for an affine plane of directions x,y its second moment is xyᵗ+yxᵗ. Hence L,L′ split A into orthogonal nondegenerate planes: in their combined bases the two blocks of M and its inverse are the two standard alternating pairs. There are (15·8)/6=20 choices of nondegenerate L in A by counting ordered symplectic pairs, giving ten unordered decompositions. Each gives one translate class represented by

    L ∪ (n+L′).

Indeed the offset is n modulo A and its two components in L,L′ can be absorbed into a common translation and the two plane origins. Interchanging L,L′ is obtained using translation by n.

**r=10 with a double, or r=6: sixteen choices for each of the two rows.** The projected list consists of six distinct points spanning a translate of A, together with two extra copies of a point. The six have sum zero and matrix M. Translate their affine span to A and choose a fixed such sextuple C. Up to translation in A this sextuple is unique for that matrix, as proved below. For r=10 add two copies of any point of n+A. For r=6 add two copies of any point of A, including the six possibilities giving a tripleton. In either case there are sixteen positions. Their lift constraints and any exclusions between different cells remain to be tested.

**r=12: thirty-six choices.** Here M is nondegenerate on all of K and the eight entries are distinct of affine dimension six with sum zero.

For completeness the six-point and eight-point claims use the same argument. In even dimension m=4 or 6 an affinely spanning set of m+2 points of sum zero has the all-ones word as its only nonzero augmented dependency. Every such set is affinely equivalent to the origin, a basis and the sum of its basis. Its moment in these coordinates is I+11ᵗ, alternating and invertible over the binary field; hence a prescribed nondegenerate alternating matrix is obtained by a basis change. Translations do not affect the matrix. The translations preserving a set are trivial: a nonzero one would partition the set into parallel pairs, giving a proper four-term dependency. Every permutation extends uniquely to an affine map because it preserves the sole dependency. Thus, for fixed matrix and modulo translation, the symplectic group acts transitively with stabilizer of order (m+2)!. Counting successive ordered symplectic pairs gives group orders 15·8·3·2=720 for m=4 and 63·32·720=1,451,520 for m=6. The ratios by 6! and 8! give one and thirty-six respectively. This step does not allow independent basis changes when using these dictionaries together.

## 5. Reproduction

Run `python3 -BS proof.py` in a fresh directory and compare proof.log, maps2.txt and maps3.txt. The files of transfers give the source and target partitions followed by the six images of the binary basis in increasing bit order and the common affine frequency correction α. For d=3, read each consecutive pair of digits as one line. The enumeration covers §§1–3. Section 4 is a separate counting argument.
