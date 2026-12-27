# Two actual 228 fields forced by either rare-twin signature

Zhang, Yongxian

Work on either selected E212, rank-seven, t=4, negative-center, m=3 spectrum (119/5 or 120/6), after the true twin reduction 0c32191875a03a8686af0fa7fb6d98ac11265ec0. This does not discard either entire spectrum. Use A for the Conway adjacency, d_x=(3I−A)e_x, and Δ for the actual symmetric station matrix, commuting with A. At an ordinary station o its column is d_{f(o)} for the true ordinary involution f; p has column s, the signed-unit charge-one minimum. Write U₁,U₂ for the two low matched p-neighbors, R for their shared neutral remote, z,v for the shared positive points in the opposite footprints, b₁,b₂ for their private neutral points. On each side the two indicated private points are distinct and nonadjacent. R is adjacent neither to p nor to Uᵢ; the p-remote R has precisely C₁,C₂ as p-neighbors. At each low Fᵢ the matched edge in its physical triple pairs bᵢ to just one of z,v. Write ν for the number of the two bᵢ adjacent to z. Every Uᵢ,bᵢ,R is a cost-six station, i.e. its charge-one Δ column has norm 29.

## Forced transfer, without extending f to an actual graph automorphism

For each o in O, let S(o)=N(o)∩X. Applying ΔA=AΔ to e_o and canceling the ordinary terms by f gives
```
sum_(x∈S(o)) Δ_x = sum_(x∈S(f(o))) d_x.
```
The two low physical triples are {p,Uᵢ,R} against {z,v,bᵢ}. Hence two exact neutral fields a,b satisfy
```
a=Δ_U₁−d_b₁=Δ_U₂−d_b₂,       b=Δ_b₁−d_U₁=Δ_b₂−d_U₂.
s+Δ_R+a=d_z+d_v,             Δ_z+Δ_v+b=d_p+d_R.
```
Each cost-six column h has alphabet −2,−1,0,1: h−d_x has neutral norm 48−14h(x) and cannot vanish, and h+d_x has charge two and norm 56+14h(x). Apply the selected neutral minimum 22 and charge-two minimum 28. From norm 29 of a+d_bᵢ, the value a(bᵢ) is independent of i. Its off-diagonal value in the U-by-b block of Δ is a(bᵢ), while its diagonal value is three greater, since b₁,b₂ are nonadjacent. Both must be in [−2,1], so the block is exactly [[1,−2],[−2,1]]. The reverse block follows by symmetry. This argument does not need a hypothesis that the two unordered pairs are disjoint.

Consequently
```
T=a+d_b₁+d_b₂=Δ_U₁+d_b₂=Δ_U₂+d_b₁,
V=b+d_U₁+d_U₂=Δ_b₁+d_U₂=Δ_b₂+d_U₁
```
are genuine charge-two norm-28 fields. Both are signed-unit with three positive and 25 negative sites. Indeed u−d_x at a site ≥2 would violate the charge-one cost floor, while u+d_x at a site ≤−2 would violate the charge-three floor 33 (the respective trial norms are 43−14u(x) and 59+14u(x)). In particular a(b₁)=a(b₂)=b(U₁)=b(U₂)=−2, with neutral norm 34 in both cases.

## One complete positive support

T is positive at b₁,b₂; V is positive at U₁,U₂. Substitute the four native stations for a,b in the previous transfer identities. The second identity at R gives
```
Δ_R(z)+Δ_R(v) = 3−V(R).
```
Each left term is ≤1 and V(R)≤1, so Δ_R(z)=Δ_R(v)=1 and V(R)=1. Thus **the three and only positive sites of V are U₁,U₂,R**, an independent triple. Also Δ_R(b₁)=Δ_R(b₂)=1 by the two expressions for V. The first identity at z and v gives T(z)=1−ν and T(v)=ν−1. Its third positive is therefore z for ν=0, v for ν=2, and a different physical site in X for ν=1. No positive of T is ordinary, by its two station formulas, and its positive triple is independent: if the third positive touched b₁ or b₂ one of Δ_U₁,Δ_U₂ would there have value two.

For clarity, the transfer K_ip/7 with K=Δ²−(3I−A)² vanishes at U₁,U₂,R. Already K(e_p+e_Uᵢ+e_R)=0 by the ordinary Cᵢ eigen-equation, K_pp=0 and K_UᵢUᵢ=K_RR=6, so K_pUᵢ=K_pR=0 by taking the diagonal quadratic value. Thus s·T=−3, since s·Δ_U₁=2−7 and s·d_b₂=2. The new 228 fields give more than the vanishing transfer by itself.

## The forced ordinary vertices and a five-point component

The p-coordinate of V is −1 (bᵢ is s-neutral and Uⱼ is adjacent to p). Its C₁,C₂ coordinates are both −1. An arbitrary vertex of V-value −1 has its number of negative neighbors equal to its number of positive neighbors by AV=−4V−4·1. At p that number is two, so C₁,C₂ are its only negative neighbors. At Cᵢ it is likewise two. Its physical neighbors in X are only p, Uᵢ,R; hence its other negative neighbor is an ordinary yᵢ. Necessarily this is the unique remote station with p-slot {Cᵢ,Uⱼ}, j≠i. Otherwise V(yᵢ)=−1 in Δ_bᵢ+d_Uⱼ would force f(yᵢ) to meet both Fᵢ and bᵢ. Their unique common vertex is already the physical mate of bᵢ in the triple Fᵢ, impossible. So f(yᵢ) meets Fᵢ and bⱼ by the other expression for V. This identifies the true matched ordinary images, not just their number.

At yᵢ, the positive-neighbor count is 1+[yᵢ∼R], since its two p-anchors are Cᵢ,Uⱼ. If yᵢ∼R, the edge Cᵢ–yᵢ has its unique common vertex in X. By ordinary-graph transport the edge Fᵢ–f(yᵢ) also has its unique common vertex in X. This must be the unpaired positive in the triple Fᵢ, since both members of its internal edge already have their other physical mate as their common neighbor with Fᵢ. As f(yᵢ) sees bⱼ, that unpaired positive cannot be the internal mate of bⱼ in the other triple: the corresponding edge already has common neighbor Fⱼ. Thus if ν=1 both yᵢ miss R. The vertices
```
y₁ – C₁ – p – C₂ – y₂
```
then form an **entire isolated five-point path component of the negative support of V**. This applies to both original root spectra whenever the private choices are mixed, without imposing a particular full signed root board or a rank/symmetry hypothesis beyond the stated physical branch.

The companion checker verifies the finite shell arithmetic, all possible internal mate orientations and the local component implication. The true station transfer, integrality and existence of the two fields are proved above; no abstract local example is claimed to be a Conway graph.