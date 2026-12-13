# The residual eleven profiles per common-point orbit are impossible

Author: Zhang, Yongxian.

## Scope and conclusion

Use the hypotheses of mxym/math 651c016bef8f82ce820c6bd5ae49490380fa7a41. That is, X is a 118-cap of PG(6,3) with hyperplane maximum ≤46 and four-space maximum ≤19, every 19-pencil has widths 46,43,43,43, and every solid in a hyperplane of width at least 45 has size at most eight. The ambient Gram is aaᵀ+bbᵀ for distinct actual cap points. G is a 45-section of Gram bbᵀ with b its common 18-cut point. Let Y=X∖{a}.

We exclude the eleven **no46 profiles** in each of the two orbits of 651c016b, without assuming that a width-46 hyperplane exists. These are the profiles with no possible full phase, i.e. no possible second width-45 hyperplane through b in Y, after the Gram test. A cap of maximum width ≤45 is **not** automatically in this list: there could be a different full phase, so the other profiles must be treated separately.

Together with the separate exclusion of all profiles permitting fullness, this rules out such a G with its indicated common point. The qualification on that point matters. This is not a general exclusion of 45-sections, a new overall cap bound, or an assertion about other ambient Gram types.

## What is needed from the two tables

Use G as infinity, a as affine origin and project the other 72 exterior labels modulo b, obtaining 72 distinct vectors L in F₃⁵. The 121 normalized projective normals p (leading nonzero trit one) have 44,66,11 cuts of size h=18,15,9 in G. The counts nᵢ=|{y∈L:p·y=i}| have mᵢ=(nᵢ−24)/3 integral and ρ=−mᵢ mod 3 independent of i. Use the triple table and energy identity e=Σᵢ mᵢ²/6, Σ_p e=76 in b54c9edf5eb18c0560638f8fa52ccd8624f10833. Fullness means nᵢ=45−h. The 44 directions with h=18 are uniform.

The small finite input from 651c016b is checked by residual.py. In each of the 22 rows:

* ρ=2 exactly on a projective plane U of 13 directions, twelve with h=15 and one with h=9. The single h=9 direction on U fails the full-phase Gram test. All remaining residues are zero.
* Thus every p in U has m a permutation of (−2,1,1), e=1. In particular the possible h=9 alternatives with ρ=2 and a 36 are not used: they would be full. At h=15 off U only m=0 is possible. The ten h=9 directions off U admit m=0, a permutation of (−3,0,3), or one of (−6,3,3), with energies 0,3,9 respectively.

The remaining energy 76−13=63 requires either six nines and three threes, or seven nines and no threes.

## Odd checks and the plane

A given difference is annihilated by 40 projective normals if nonzero and 121 if zero. Consequently for all y∈F₃⁵,

    N(y) = 8 + Σ_p m_{p·y} = 27·1_L(y),

since (40·72−121·24)/3=−8. Write C=(0,1,−1) for the centered trit and d_p=(m₁−m₂)/3. Then N(y)−N(−y)=3Σ d_p C(p·y) vanishes modulo 27. Replace C(p·y) by (Σⱼ C(pⱼ)C(yⱼ))³ modulo nine. Reduce pure cubes of individual variables to linear terms: interpolation on 0,1,−1 is valid modulo nine since all differences are units. The mixed coefficients have factors 3 or 6. Thus d modulo three annihilates every reduced monomial of degree one or three in the coordinates of p, equivalently every homogeneous cubic evaluated on ternary inputs.

Energy nine or zero gives d=0 modulo three. Energy three gives d≠0 modulo three. If three such directions occurred, fix any one, say r. A linear form vanishing on U but nonzero on r exists. For each of the other two directions choose a linear form vanishing on it but nonzero on r (they are different projective points). Their product with the first form is a cubic supported, among the possible nonzero slopes, just at r, a contradiction. This argument does not require the three directions to be independent.

It remains to treat seven nines and no threes. On U the odd checks have rank exactly ten: on the underlying three-dimensional space choose three linear coordinates and extend them to the ambient space. The three linear terms, six terms xᵢ²xⱼ with i≠j and the product x₁x₂x₃ are independent by reduced polynomial interpolation. Vanishing on projective representatives would imply vanishing on the whole vector space by oddness. These ten span the restrictions since every homogeneous cubic reduces to such terms.

The kernel on U consists **exactly** of linear phases p↦p·v. Indeed, these evaluations have dimension three and lie in the kernel: the product of a linear form with any checked monomial is even of degree at most four and zero at the origin. Its sum over the three-dimensional space is zero modulo three, since a monomial summing nontrivially needs a positive even power in each variable, total degree at least six. This full sum equals twice the sum over the 13 representatives. Hence the kernel, of dimension 13−10=3, is precisely the claimed space.

For m a permutation of (−2,1,1), let τ be the phase of −2. In each of the three orders d≡−τ modulo three. Choose v with d_p=p·v on U. Under the one translation L↦L+v, all exceptional phases in U become zero. This merely permutes the inverse cells: the new N(y) is the old N(y−v). It need not preserve an original zero-phase requirement or keep the origin absent, neither of which is imposed. In each of the seven energy-nine directions the translated m₀ is 3 or −6. Thus

    N(0) = 8−2·13+3·7−9k = 3−9k,

which is 3 modulo nine, incompatible with both 0 and 27. This proves the residual exclusion.

## Reproduction

    sha256sum -c SHA256SUMS
    python3 -B -S residual.py > replay && cmp replay residual.log

Use Python 3.10+ with assertions. No output from the separate full-phase elimination is needed. The two JSON tables and input scripts are unchanged from 651c016b. The script regenerates the orbits and quotient coordinates, checks the indicated Gram failure, and lists the 13 actual labels of each plane. As redundant controls it verifies all odd ranks, linear orthogonality and the rank increment three on all 120 possible triples per plane, hence 1,320 tests per orbit.
