# Four J7 petals are impossible by a norm-24 projection

Zhang, Yongxian

Let J be a signed K3,3 minus two disjoint edges, three plus and three minus. The [signed sunflower theorem](https://github.com/mxym/math/commit/c7d09ca18b3147e8d0f549cac01b86b1812e92d6) shows that if at least three genuine 016 fields agree on J, they have pairwise ordinary inner product six. **There are at most three such fields**, at every rank.

Indeed let A be the adjacency matrix of an SRG(99,14,1,2), and j the signed indicator of J, zero elsewhere. It is orthogonal to the all-ones vector. Since A²=12I−A+2·11ᵀ, the integral field L=(3I−A)j is neutral and A L=−4L. There are seven opposite-sign edges and no same-sign edges on J. Hence j²=6, jᵀAj=−14, and
```
L² = 7 jᵀ(3I−A)j = 7(18+14) = 224.
```
Take any four of the putative petals and write U=f1+f2+f3+f4. Each single-petal inner product is L·f_i=7j·f_i=42; meanwhile U²=4·16+2·6·6=136 by the six distinct pairs. Consequently the integral neutral g=L−U has squared norm 224+136−2·168=24. At the full positive J vertex p all three J-negative sites are neighbors, so L(p)=6 and U(p)=4, giving g(p)=2 (the full negative vertex gives −2).

This is impossible by the [rank-free signed charge-one norm floor 21](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-23-129-multiple-common-stars-six-cap.md). Explicitly d_p=(3I−A)e_p is an integral charge-one station of square 23. Since g is neutral, g·d_p=7g(p)=14, and g−d_p has absolute charge one and squared norm 24+23−28=19. This establishes the contradiction without any search, inventory assumption, or conditioning on a particular set of actual heights.

Every actual product-six pair therefore belongs to a unique signed kernel with **two or three**, never four, fields. This does not exclude genuine three-petal or isolated two-petal kernels.
