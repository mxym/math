# Physical eight-angle face: antipodal angles cannot mix

Zhang, Yongxian

Use the M48/Y8, t=0 circle order h_0,...,h_7; the physical signed equality is Σ_i (−1)^i h_i=0. The following is a conditional integrality statement for a single graph, not for a mixture of graphs. Suppose distance-1 angles are all 17 or 24, distance-2 all 11 or 18, distance-3 all 19, and opposite angles are all 1 or 22.

Write α_i=1_{h_i·h_{i+1}=24}, β_i=1_{h_i·h_{i+2}=18}. Dot the signed equality with h_i to obtain
h_i·h_{i+4}=15+7(α_i+α_{i−1}−β_i−β_{i−2}).
An opposite angle 1 forces α_i=α_{i−1}=0 and β_i=β_{i−2}=1; the same applies at i+4. The distance-2 edges on the parity class of i form a 4-cycle. The two opposite vertices i and i+4 see all four edges, so all four β edges on this 4-cycle equal 1. Thus at every vertex of that parity there are two incident β=1; angle 22 would require three incident α=1, impossible. Consequently all four vertices on that parity have both incident α zero. The distance-1 edges of the 8-cycle all have an endpoint of that parity, so all α vanish. Now the dot identity forces β_i=β_{i−2}=1 at every vertex and all opposite angles equal 1.

Therefore either every opposite angle is 22, or the entire octagon has distance angles 17,18,19,1 respectively. In the latter case h_i+h_{i+4} is the same signed integer vector H for all i: the equal-norm pair sums for i and i+2 have squared norm 72 and mutual inner product 4*18=72. The equality of the even and odd pair sums then follows by the original eight-term signed equality. The native vector −1−H has charge 3 and squared norm 39.

In particular the D8-averaged fractional chart putting mass 1/7 at opposite angle 1 and 6/7 at opposite angle 22, with exactly the above supports on all four separations, is not the average of the sixteen frames of any *single* graph. This only refutes that particular relaxed chart support/mass combination, not W=522 or either remaining (E,T) ticket.