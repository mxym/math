# Exact negative-forest resolvent for a true 129 field

Zhang, Yongxian.

Let G be an SRG(99,14,1,2), A its adjacency matrix, and f a unit charge-one field with f=+1 on nine vertices P, f=−1 on twenty vertices N, and Af=−4f−2·1. No mod-7 rank, automorphisms or absence assumptions are needed. Write e=e(P). At p in P, d_N(p)=6+d_P(p); at n in N, d_P(n)=2+d_N(n), so e(N)=e+7. The earlier rank-independent forest/degree/short-path reductions show every component of N is a path of order at most 8, a claw, or a claw with one leaf edge subdivided once.

Set Q=27I−9A+J=63 times an orthogonal projection (use A²=12I−A+2J); F=9f+1 lies in its image and ||F||²=2250. Hence M=2250Q−63FFᵀ is positive semidefinite. Since F_N=−8·1, M_N=20250(3I−A_N)−1782J. Write B=3I−A_N. B is positive definite: the components have maximum degree at most 3 and each has a vertex of degree strictly smaller than 3, so the quadratic form is a sum of squared edge differences plus Σ(3−d_i)x_i². Thus
   τ(N):=1ᵀB⁻¹1=Σ_C τ(C) ≤ 20250/1782=125/11.
Indeed evaluate M_N on B⁻¹1 and divide by τ>0.

Solving Bx=1 in the listed small trees gives
| tree | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | claw | once-subdivided claw |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| τ | 1/3 | 1 | 13/7 | 14/5 | 34/9 | 62/13 | 271/47 | 115/17 | 3 | 191/47 |

The two branching values are larger than those for the path of the same order. The eight path values have strictly increasing successive increments by exact subtraction. Consequently for k components on n vertices the minimum possible sum is attained by paths with lengths differing by at most 1: replace each nonpath by its same-size path, then transfer one vertex from a path of size a to another of size b whenever a≥b+2. Repeating decreases the sum until equitable. The statement also supplies a lower bound for the remaining components after one specified component is removed.

The whole positive shore gives a quick upper bound on e before balancing: on 1_P, 0≤1_PᵀM1_P=2250(27·9+81−18e)−63·90²=218700−40500e, hence e≤5. For e=5 the forest has 13−e=8 components on 20 vertices. Its minimum is 4τ(P2)+4τ(P3)=80/7>125/11, a contradiction. **Thus e≤4**, and there are at least nine negative components.

At e=4, an order-6 path would leave 14 vertices on 8 components, so τ≥62/13+2/3+6=446/39>125/11. At e=3, an order-7 path leaves 13 vertices on 9 components, so τ≥271/47+5/3+4=1612/141>125/11. At e=2, an order-8 path leaves 12 vertices on 10 components, giving τ≥115/17+8/3+2=583/51>125/11. These values also exclude longer components in the first two cases: for fixed total n and number k of components, the equitable minimum subject to one path having order at least m is realized at m (transfer toward a shorter component, preserving the condition); the subdivided claw has order only 5. The same bounds hold at higher e (fewer components increases the minimum, since splitting a path strictly decreases τ, readily checked from the table). We conclude that the longest negative path has at most 5, 6, 7, 8, 8 vertices for e=4,3,2,1,0 respectively. These are necessary bounds, not assertions that those paths occur. In particular P8 forces e≤1 purely by hand, independently recovering the 3384-board computation.

Moreover the class census from just these rules, counting multisets of tree isomorphism types and not graphs, is as follows (input is the 20-vertex forest with e+7 edges, component types from the table). The before→after counts for the τ cut at e=0,1,2,3,4,5 are 25→25, 37→36, 53→39, 76→29, 102→12, 135→0. These numbers are optional and play no part in the hand proof.


Independent arithmetic replay of the component-multiset count reproduces all six rows exactly. This result is rank-independent and does not assert existence of any remaining multiset.