# A genuine 228 with two distinct 016-invoice roots forces both a 123 and a 125 on a real edge

Zhang, Yongxian

Use the [physical same-shore invoice](../2026-12-26-all-rank-016-angle-five-independent-339/README.md): a paid root P={x,y} for a genuine 228 v is a positive nonadjacent pair with d_x+d_y−v=f_1+f_2, where the genuine signed 016s f_i take +1 at x,y and have f_1·f_2=1. Write d_x=(3I−A)e_x. By all-016 Sidon the parent pair is fixed by v,P. A 228 has precisely three positive sites. The following is an all-rank statement; it does not require absence of any primary marking.

**Theorem.** If v has two invoice roots, its positives can be named x,y,z so that the two invoices are xy and xz. Then yz is a physical edge. At that edge the two invoices jointly force a genuine signed-unit 125 and a genuine signed-unit 123, both having a positive edge yz. Thus without any genuine 125, **each actual 228 supplies at most one invoice**, not three. No restriction on raw translations of 125 is intended.

Write F=f_1+f_2=d_x+d_y−v and G=h_1+h_2=d_x+d_z−v. All four lines take +1 at x. The two pairs have no common line: if they had a common signed summand, that field would be +1 at y and z, yet F(z)=−1−A_yz<0 cannot be the sum of +1 and a single unit entry. Opposite summands cannot both be positive at x. The products F²=G²=34, so

    F·G = 34−(d_y−d_z)²/2 = 13 if y,z are nonadjacent, 6 if adjacent.

If two 016s have positive product ≥3 and both signs occur oppositely at any coordinate, their difference has a double. This is impossible: the [rank-free angle-three theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md) explicitly excludes all nonunit norm-26 differences, and neutral fields at cost ≤24 are unit. Thus every cross pair with an opposite-sign coordinate has signed product ≤2. Distinct lines in a hypothetical graph have absolute product at most six (only the established seven/eight and larger exclusions are needed here; the argument makes no use of a five/six exclusion).

If y,z were nonadjacent then F(z)=G(y)=−1, so one f is negative at z and one h is negative at y. Three of the four cross pairs have a sign disagreement at y or z, hence their product total is at most six. The fourth pair contributes at most six more. This gives F·G≤12<13. Consequently y,z are adjacent, F(z)=G(y)=−2, and all f's are negative at z and all h's negative at y. Every cross product is now ≤2.

For w=f_i−h_j, one has w(y)=2, w(z)=−2 and w·(d_y−d_z)=28. The complementary difference is d_y−d_z−w, of equal square since (d_y−d_z)²=56. Thus t_11=t_22 and t_12=t_21 for t_ij=f_i·h_j, while Σt_ij=6. Integers at most two whose sum in one row is three must be one and two. For any such pair y,z are its *only* coordinates of sign disagreement: their two signs already exhaust the one-per-sign allowance; two further disagreeing sites of the same f sign as either one would, after reversing h and orienting the two marks positive, give two common positive sites at negative signed product. That is forbidden by the two-positive-site budget (the candidate would have charge two, two specified +1s, but cost less than 26).

Set Y=d_y−w. Its coordinate sum is −11 and its square is 23+(32−2t_ij)−28=27−2t_ij. It is +1 at y,z. Elsewhere away from the neighbors of y it is unit-valued since w has no further double. At every other neighbor u of y the value of f_i is 0 or −1 and that of h_j is 0 or +1 (independent shores), so w(u) is 0 or −1 there, since −2 would be an additional disagreement. Hence Y(u)=−1−w(u) is −1 or zero. This proves that Y is a genuine signed-unit field, not just a raw 125/123 possibly obtained by translating a lower shell. The two cross products give the two asserted fields. In particular the graph on the three positives of a double-invoiced v consists of an edge and an isolated vertex, and the third pair is not an eligible root even when 125 is allowed.

This is a conditional multiplicity reduction, not a claim that the last no-125 support is empty. It strengthens the 228 coefficient in the all-rank same-shore price to 1 when true 125 is absent (to at most 2 without that absence); other angle terms retain their own published scope.
