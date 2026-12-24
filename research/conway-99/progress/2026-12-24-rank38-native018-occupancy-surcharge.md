# A native occupancy surcharge on the full rank-38 short-or-mixed receipt inequality

Zhang, Yongxian

All variables are on the actual same graph at rank 38, with the original untrimmed 016/018/026/337 ledger. Let N=N018 count *all* ordinary signed-unit 018 fields, keeping the two orientations, L=L016 the actual unoriented 016 lines, O the number of distinct actual slots occupied by at least one such 018, and m_s their multiplicity. The following is a new substitution into d0c98063; it does not presume that a particular slot has three short components.

Every oriented 018 has exactly nine positive sites, and each sees exactly four of its independent negatives (its eigen-equation and the independent positive shore); the four therefore lie on four distinct matched axes of the root and form one actual ordinary four-neighbor slot. Conversely a field has just this one slot at that positive root. It follows that on *all* ordinary slots, **Σ_s m_s=9N exactly**, not merely an inequality for a selected sample.

By db6b79c6, if t_s counts actual ten-edges, then m_s≤12 and Σt_s≤43L. The following lower bound by multiplicity suffices:
```
m       1 2 3 4 5 6 7 8 9 10 11 12
t_s≥    0 0 0 0 0 0 2 3 6  8 14 22.
```
The lower convex envelope in the high-occupancy region has vertices (6,0),(8,3),(10,8),(11,14),(12,22). Direct verification on all 12 possibilities gives 3m≤18+2t, 5m≤34+2t, 6m≤52+t and 8m≤74+t. Summing each **only over occupied slots**, and including the old cap, yields the five simultaneous integer constraints
```
 18 O + 86 L ≥ 27 N,       34 O + 86 L ≥ 45 N,
 52 O + 43 L ≥ 54 N,       74 O + 43 L ≥ 72 N,       12 O ≥ 9 N.
```
Let O* be the largest of the five rounded-up lower bounds (and zero). These are supporting lines on one physical L budget; they are not independent pools of 016 directions and their right sides must not be added.

**Substitution on the same original cross-root basis.** Use E_{≤27},M,J,A,N026 of d0c98063 without changing the basis or selecting new 337s. The physical 016 slot disjointness/separation gives total neutral occupied slots O_N≥8N016+O. Consequently the original argument gives
```
 E_{≤27}+M ≥ 2[B−A−55440 + 8N016 + O] − J,
```
improving its previous intermediate right side by 2(O−3N/4). Nothing in the original 138-coordinate native certificate or its independent bound on J is changed. In particular its final full-domain statement now implies
```
877270(E_{≤27}+M) + 23492223 N + 1398176 N026 + 1754540 A
 ≥ 41761714828 + 877270·2(O*−3N/4).
```
The same is true with the actual O in place of O*. If a separately certified many-anchor count on this very basis satisfies M^+≥M+Δ (e.g. 71770d90, b585b69), replace M by M^+ *and add* 877270 Δ to the right. This addition is algebraic substitution between the same physical quantities: the native graph-wide O improvement first strengthens the requirement on the old M, and Δ then prices new distinct receipts beyond precisely that M. It does not buy extra copies of the 43L edge inventory.

**What changes numerically.** Even before rounding, when 33N>86L the last supporting line gives strictly more than 3N/4 positions; e.g. in the middle integral tariff regime N=2,200 and L=500 these rows alone give O≥1,872 (old lower floor 1,650), requiring at least 444 extra receipts on that same baseline. This is an illustration of the inequality, not a claim that those are realizable native populations. At L=0 all multiplicities are ≤6, so O≥ceil(3N/2); the former O contribution doubles. On the genuine 016+337 face N=N026=0 these 018-occupancy rows have **zero** improvement; the certified 47,606 there remains unaltered. This is not an exclusion of a rank or a construction.

```python
from fractions import Fraction as F
p=[0,0,0,0,0,0,2,3,6,8,14,22]
lines=[(18,2,3),(34,2,5),(52,1,6),(74,1,8),(12,0,1)]
for m,t in enumerate(p,1):
    assert all(k+b*t>=a*m for k,b,a in lines)
def up(q): return -((-q.numerator)//q.denominator)
def o(n,l):
    return max(0,*[up(F(9*a*n-43*b*l,k)) for k,b,a in lines])
assert o(0,500)==0 and o(2200,500)==1872
assert 2*(o(2200,500)-F(3*2200,4))==444
assert all(o(n,0)>=up(F(3*n,2)) for n in range(1000))
print("PASS all supporting lines, graph-wide physical surcharge examples")
```
