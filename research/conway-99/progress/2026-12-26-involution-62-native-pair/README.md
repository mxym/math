# A 62-site induced involution with at most 122 complementary edges spans fifteen even directions; a 37-site native-pair complement always qualifies

Zhang, Yongxian

Let A be an SRG(99,14,1,2) adjacency matrix and P=(27I−9A+J)/63 its orthogonal projector to the real −4 space. On any 62 vertices O, let f be an involutory automorphism of the induced subgraph. If its 37-vertex complement S has at most 122 edges, then dim span{P(e_i+e_f(i)): i∈O}≥15. **The edge hypothesis is automatic if S contains the support of any native difference (3I−A)(e_p−e_q), p≠q.** Neither assertion assumes modular rank, global symmetry, or a lower bound on the number of localized eigenvectors.

In the selected no-Fano N412 (M,S)=(0,1) problem at physical E=212, this finishes the last size for the six-mode high-trace obstruction: whether or not the radial price equals 212, all six-mode cases have tr B≤12. Indeed at most 37 exceptional vertices are possible and, at 37, both zero-price copies of the same nonnative column s are necessary since at most 35 positive-price sites exist. Their difference lies in the native defect space: K(e_p−e_q)=−7(3I−A)(e_p−e_q), supported in S. The ordinary complementary columns are paired by f, and their even projections lie in the +7 eigenspace of Δ. At six modes its dimension is (38+(−44−tr B)/7)/2, so a lower bound of 15 gives tr B≤12. For up to 36 exceptional vertices use [the 63-point theorem](https://github.com/mxym/math/commit/349f21e7405ba88245e39a6c389a2044d3e05cc9). This is not a full E=212 exclusion.

## The 37-vertex native-pair edge cap

Write a=A_pq. All 12 exclusive neighbors of p, set P_x, and all 12 exclusive neighbors of q, set Q_x, lie in S, as do p,q. There are 2−a common neighbors; h of them lie in S and ℓ outside. The remaining R⊂S has r=11−h vertices. The part formed by p,q,P_x,Q_x plus the h common neighbors has exactly b₀=56+4h edges when a=0 and 49+2h when a=1.

For clarity, every vertex neighborhood is a matching of seven edges. In the nonadjacent case the two common neighbors cannot be adjacent (they already share p,q); each is matched to one P_x and one Q_x in the corresponding neighborhood. Thus there are 5+5 same-shore edges, 22 edges between P_x and Q_x (each x∈P_x has exactly two common neighbors with q, of which zero or one is in the common pair), and 24 anchor edges, totaling 56; each retained common vertex adds 4. In the adjacent case the sole common vertex pairs with the opposite anchor in each neighborhood, leaving 6+6 same-shore edges; there are 12 cross-shore edges, because each exclusive neighbor has the opposite anchor's other endpoint as its first common witness and needs one on the opposite shore. Add 25 anchor edges and 2 per retained common vertex.

Let j_i,j_o count R-edges to the common vertices inside and outside S. Every vertex of R sees at most one common vertex: if there are two, they already have both p,q as common neighbors. Each vertex of R has exactly two neighbors in the neighborhood of each anchor. The R-edge count toward each exclusive shore is b=2r−j_i−j_o. If v denotes internal edges of R then e(S)=b₀+2b+j_i+v. For T(n,s)=the balanced minimum of the sum of binomial(degree,2) for n nonnegative degrees of total s, we must have
```
T(r,2v)+2T(12,b)+T(h,j_i)+T(ℓ,j_o) ≤ r(r−1)−v .
```
Indeed each pair of R-vertices has at most two common neighbors, or just one for an edge; witnesses in R, either exclusive shore, and either part of the common neighbors are disjoint. Including the external common vertices is valid. The checker tries all j_i+j_o≤r and 0≤v≤r(r−1)/2. The maximum resulting e for (a,ℓ)=(0,0),(0,1),(0,2),(1,0),(1,1) is respectively 116,119,122,110,115. In particular e≤122. These are upper bounds, not examples.

## The 62-site threshold for all such complements

Suppose the orbit projection has dimension at most 14. Use the 63-point reference above for the induced-orbit ledger, and its preceding 29-adjacent-pair obstruction. With c transpositions, a adjacent transpositions, F fixed vertices, b complete K₂,₂ contacts between two nonadjacent transpositions, t fixed-to-S edges, e_F fixed internal edges, and C the sum of common S-neighbors of the transposed pairs,
```
F=62−2c,  a≤28,  C=2c−a−(14F−t−2e_F)/2−4b,
X=28·62−27c−9a,
D=2·37·62+45(14·37−2e)+81t+162C,
s₂=63X−D/2,  X²≤14s₂ .
```
Here X,s₂ are the first two moments of the compressed matrix G=63P on the even orbit space. The same fixed-witness bounds apply: (14F−t−2e_F)/2≤a+2(c−a−2b) and F(F−1)−e_F≤2(c−a−2b)+(F−2)_+e_F+(F−1)_+t/2. Enumerating all integer populations with e≤122 leaves 19 necessary tuples. At a fixed site with d neighbors in S the Rayleigh value of the frame operator on its own frame direction is H=63−(37+63d)/28; (14H−X)²≤13(14s₂−X²), as in the 63-site proof. Even enforcing merely that t lies within F times the min/max of the feasible individual degrees leaves just two:
```
(c,a,e,F,t,e_F,b,C)=(30,28,122,2,2,1,1,16) or (30,28,122,2,4,0,1,16).
```
The two fixed vertices have no common witness among the swapped sites: an adjacent swapped pair cannot be simultaneously adjacent to both fixed vertices, and both nonadjacent pairs use all their common neighbors in their complete K₂,₂. Thus the two fixed sites have exactly 1 or 2 common S-neighbors according as they are adjacent or not; in either row the sum t is twice that number. Hence their S-neighborhoods are identical. The two associated leakage columns of the scaled projection to S are identical. Their projected difference is a nonzero 63-eigenvector of the frame operator, using G²=63G−LᵀL; it is nonzero as the fixed two-point Gram on the difference is positive. Cauchy on the remaining 13 eigenvalues now demands (X−63)²≤13(s₂−63²); the exact excesses on the two rows are 780 and 1833. Contradiction.

Run `python3 -I -B verify.py` (standard library; nothing downloaded).

Independent cold replay confirmed the five complement edge caps, nineteen orbit tuples, and the final two strict moment gaps of 780 and 1833.
