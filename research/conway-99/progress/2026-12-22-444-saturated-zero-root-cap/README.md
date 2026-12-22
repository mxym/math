# At most six fully paired zero roots of a literal 444
**Zhang, Yongxian.** Let h be an actual charge-four norm-44 field on a hypothetical (99,14,1,2) graph. Since its mass is −44 it consists of 44 negative ones H and 55 zeros Z. From the field eigenrow, H induces a quartic graph and Z a 6-regular graph. Say a zero root is saturated if all eight of its H neighbors are paired into four full edges in its 14-neighbor link matching; equivalently its six Z neighbors are three full link edges. We bound the number of saturated roots by six **for every h**, without assuming it is native, its rank, or any other marking absence.

Write θ for the number of induced triangles in H and T for that in Z. Every one of the 88 edges in H has a unique cap; exactly 88−3θ caps (with multiplicity) belong to Z. At each z∈Z the matching has one more H–H pair than Z–Z pairs since its seven edges have eight H endpoints and six Z endpoints. The sum of Z–Z pairs over these roots is 3T. Thus T=11−θ.

Let Y consist of u>0 saturated roots, with n_j triangles of Z meeting Y in j vertices. Then Σn_j=T, Σjn_j=3u, and e=e(Y)=n₂+3n₃: every edge with an endpoint in Y and both endpoints in Z has a cap in Z. In particular u≤T. Put β(v,d)=min Σ binom(d_i,2) over v nonnegative integers summing to d; balancing to adjacent integers attains it. The pairs in Y have in total u(u−1)−e common-neighbor flags. The Y sites contribute at least β(u,2e), the H sites β(44,8u), and the remaining Z sites at least max(n₂,β(55−u,6u−2e)). The n₂ term counts the caps of actual Y–Y edges whose triangles meet Y in just two vertices and is not to be added to the balance term. These lower estimates concern disjoint groups of centers.

The finite integer check (standard library: python3 verify.py) gives maximum u allowed by these inequalities for T=0,...,11:
0,0,0,1,1,2,2,3,4,4,5,6. At u=6 necessarily T=11, (n₀,n₁,n₂,n₃)=(0,4,7,0). These maxima are upper bounds, not constructions.

In any specified inventory with K literal 444 fields the corresponding number of saturated-root flags is therefore at most 6K. A comparison with a different pair or root census requires a physical injection or a proved multiplicity bound.
