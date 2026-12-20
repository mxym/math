# A shared far zero triangle for concentrated 337 fields on one positive pair

Zhang, Yongxian · 20 December 2026

Fix a nonadjacent pair P={p,q} in a hypothetical SRG(99,14,1,2). There are exactly 85 physical triangles that miss both P and their neighborhoods.

To see this, let H be the 99-by-231 vertex–triangle incidence matrix. Each vertex lies in seven triangles, so HHᵀ=7I+A. Write a=1_P, s=Aa, and s(T)=Σ_{x∈T}s_x. Then Σ_T s(T)=7·28=196. Also
```
 Σ_T s(T)^2 = aᵀ A(7I+A)A a = aᵀ (72I+6A+40J)a = 304.
```
Here A²=12I−A+2J and aᵀAa=0. Four of the fourteen triangles through P have s(T)=3, the other ten have s(T)=2. Indeed there are two common neighbors of p,q. Each gives one triangle at p and one at q touching the other positive; these four triangles are distinct, since the two common neighbors are nonadjacent (an edge would have two caps). On the remaining 217 triangles, s(T) is 0,1 or 2, as neither p nor q can touch more than one vertex of an exterior triangle. Their sum is 164 and their sum of squares 228; the corresponding counts are 85,100,32.

Consider distinct clean 337s sharing this fixed positive pair, with negative-triangle numbers θ_i. By the [far zero triangle bound](2026-12-20-337-far-zero-star.md), if Σ_i max(8,14−θ_i)>85 then two fields have a common all-zero triangle T anticomplete to P. In particular seven fields suffice if Σ_i θ_i≤12, including the case of seven triangle-free negative shores. The excess over 85 lower-bounds the number of unordered pairs of fields counted with a shared witness, since binom(k,2)≥k−1 for k≥1 in each bucket. This assertion is graph-wide and does not presume common eligibility in a seven-extension or that each such pair gives a distinct triangle.

For both fields the corresponding 040s obtained by subtracting D1_T, D=3I−A, are units with T negative. Their two positive sites missed by T are exactly the same original P. On the twelve exterior neighbors private to each vertex t of T, both original fields have six negative and six zero entries (the eigen-equation at t and the absence of P there). Consequently each of the three wings of T has balanced exchanged labels, separately. No uniqueness for fixed P,T is being asserted.
