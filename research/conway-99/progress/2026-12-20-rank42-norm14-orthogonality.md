# Norm-14 vectors: inner product seven is impossible; the full shell has at most 56 vectors at rank 42

Research progress, 2026-12-20. Zhang, Yongxian.

Let A be the adjacency matrix of an SRG(99,14,1,2), L=ker(A+4I)∩Z⁹⁹, H=27I−9A+J, Π=H/63, and r=rank(H mod 7). Here norm means squared norm in the ordinary coordinates.

1. In every rank, two integer norm-14 vectors in L cannot have inner product 7 or −7.
2. In every rank, **at most four members** of a mutually orthogonal family of norm-14 vectors use a given coordinate. Such a family contains at most 28 vectors when one chooses just one sign from each line.
3. If r=42, all norm-14 vectors are pairwise orthogonal up to opposites. In particular the full signed shell has at most 56 vectors (28 pairs) and its scaled root system is of type A₁^m with m≤28. No Fano split, symmetry, or Baker binary rank is assumed in the shell bound.

**The two seven-point shores of a single vector.** L is orthogonal to the constants. For an integer x of norm 14 let T be its positive mass, equal to the negative mass in absolute value. If some coordinate has |x_i|≥2, then 14=Σx_i²≥Σ|x_i|+2=2T+2, so T≤6. But at such a coordinate the opposite-sign neighbors must supply at least 4|x_i|≥8 units by Ax=−4x. Thus all entries are 0,±1, with seven entries of each sign. Each vertex in either shore has at least four opposing neighbors. Counting pairs of positive vertices through their opposing neighbors gives at least 7·binom(4,2)=42 incidences and at most 2·binom(7,2)=42, since a pair has at most two common neighbors. All bounds are tight. Each vertex has precisely four opposite neighbors and no same-sign neighbors; every distinct pair of vertices on a single shore has its two common neighbors both on the opposing shore. Swap signs to cover both shores.

**No inner product ±7, in any rank.** Negating a vector if necessary, take f·g=7. Then h=f−g also has norm 14; it too has only entries 0,±1. In their intersection f and g cannot have opposite signs (h would have magnitude 2). Their common support therefore has exactly seven vertices. Put B=supp(f)\supp(g), again seven vertices. On B the vectors f and h agree and are nonzero. For every pair of positively signed B vertices, all of their two common neighbors must belong both to the negative shore of f and to that of h. The intersection of these negative shores is exactly the negative part of B. By the same argument any two negative B vertices have both common neighbors in its positive part. Consequently the bipartite incidence inside the seven vertices has exactly two common neighbors on the other side for every same-side pair. Such a bipartite graph does not exist: write its part sizes s≥t, s+t=7. The larger side has s≥4. If t≤1 there are not two opposite neighbors. If t=2 all s vertices of the larger side meet both smaller vertices, violating their codegree two. If t=3 and s=4, each of four large-side vertices has degree ≥2 and the sum of their binomial degrees is 2·binom(3,2)=6. Hence the degrees are 3,2,2,2. The three degree-two neighborhoods must coincide (their pairwise intersections have size two); their common two vertices then have at least three common neighbors. This contradiction proves (1).

**The projector bound.** Take an arbitrary orthogonal family f₁,…,f_m in L of norm 14. The matrix
           
    Q = 126 (Π − Σ_j f_j f_jᵀ/14) = 2H − 9Σ_j f_j f_jᵀ
           
is 126 times an orthogonal projector. In particular Q²=126Q and Q1=0. Every integer entry x=Q_ij is 2 mod 9. Consequently (x−2)(x+7)≥0 term by term. On summing in a row and using its zero sum,
           
    126 Q_ii = Σ_j Q_ij² ≥ 14·99 = 1386.
           
In fact Q_ii>11: equality at 11 forces every entry in the row to be either −7 or 2, contradicting its own diagonal entry 11. Since Q_ii=56−9 t_i, where t_i counts the family's vectors supported at i, t_i≤4. Thus 14m=Σ_i t_i≤396, implying m≤28. This proves (2), independently of r.

**Why the rank-42 shell is orthogonal.** Use the full-metric local decomposition from the [rank-seven linkage note](2026-12-20-fano-rank7-linkage.md). At r=42, L⊗Z₇=U₂ ⊥ 7V₄₂ where the binary unimodular plane U is anisotropic mod 7. Thus any element of L of norm divisible by 7 lies in the preimage of the mod-7 radical, namely L⁰={x∈L : (x,L)⊂7Z}. In particular, the mutual inner products of norm-14 vectors are multiples of 7. Equality ±14 in Cauchy–Schwarz only occurs for equal or opposite vectors; claim (1) excludes ±7. This proves (3).

Equivalently, since the radical quotient has dimension two, [L:L⁰]=7², and the bilinear form (x,y)/7 on L⁰ is integral and even (ordinary norms are even and 7 is odd). From det L=9·7^42 its determinant is (7²)^2 det L/7^44 = 441. Its entire norm-two root system consists of the scaled norm-14 vectors above; each such reflection x↦x−((x,f)/7)f preserves L⁰. The orthogonality proves it is just an orthogonal sum of A₁'s. This does not rule out r=42 or imply the existence of any norm-14 vector.
