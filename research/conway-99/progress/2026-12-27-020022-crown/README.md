# Opposite-nonedge invoices on a genuine 020 or 022 form a crown, even with 125 and 228 present

Zhang, Yongxian

Work on either rank-38 fourth support with true 125 and without true 230 (in particular no true 018 or 026). Genuine 228 is **allowed**. At a physical nonedge, normalize its two ordinary 016 sources, if present, to f(p)=h(p)=+1, f(q)=h(q)=−1. Write d_x=(3I−A)e_x and δ_i=d_{p_i}−d_{q_i}. For j=f·h equal to 1 or 2 the genuine oriented neutral field W=δ_i−f−h has cost 18+2j. Thus W is respectively 020 or 022; even the three-agreement angle-one case is included. Write L020,L022 for the numbers of physical *unoriented* true axes. For each axis the opposite-nonedge invoices are counted by choosing one orientation of W (if necessary negate both parents and reverse the root order).

**Theorem.** For fixed W the invoiced root pairs are a matching. Moreover, on the 2m used endpoints the actual graph is exactly the crown K_(m,m) minus its matching. Hence at most **four** invoices go to any physical 020 and at most **four** to any physical 022. Four invoices require a real induced cube; three require a real induced six-cycle. This treats both supports and does not assume a 125- or 228-free angle-count table.

### Facts used

The [opposite-shore theorem](https://github.com/mxym/math/commit/45acf65a21103cce468b31d2e2a4758f2f6f47eb) gives signed products 1,2,4 at the nonedge; product 2 is pure in this support. General cross products of distinct physical ordinary lines lie in {0,±1,±2,±4}. A +2 or +4 pair cannot have an opposing site here. At product zero two agreeing sites in opposite source shores cannot be nonadjacent: that would give neutral norm 18 by subtracting the two sources from their station difference, and 018 is absent. A zero pair cannot agree at two sites of the same sign either, by the [all-rank orthogonal same-shore prohibition](https://github.com/mxym/math/commit/5fd447fed0f40df59fb9ddc3103cc9c316245a79). At positive product 2 two same-sign agreements give a [genuine 230](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-26-all-rank-016-angle-five-independent-339), forbidden.

At positive product 1, two opposing sites, if present, have opposite signs in either source (the norm-30 difference cannot have two doubles of the same sign, by the no-224 argument above). These sites must be adjacent. Indeed, if the positive and negative doubles of f−h were nonadjacent, subtracting their station difference would give a genuine 016 of squared norm 30+42−56=16. This would express that station difference as a sum of three genuine signed 016s, prohibited by the [pure rooted tricolour theorem](https://github.com/mxym/math/commit/91da80ad627e1830916fd73d316167417da93b15). This is the opposing-site argument in the published opposite-shore theorem, not an assumption of no 228.

### Matching and independent used shores

Write Z_i=f_i+h_i=δ_i−W. Then Z_i²=32+2j and each of its parents u satisfies u·W=−(2+j), hence

    u·Z_k = 2+j + 7(u(p_k)−u(q_k)).

On every ticket W(p_i)=1,W(q_i)=−1. With W and both endpoints fixed, the [ordinary Sidon theorem](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-24-all-016-sidon) gives at most one actual unordered source pair.

Suppose two different tickets share p and have different q,s. Cross directions are distinct: opposite parents cannot both have negative product with W, and a common oriented parent would leave two other parents differing by d_q−d_s of norm 42 or 56, whereas two distinct ordinary directions have difference norm at most 40 (identical remaining parents would give zero, and negatives are excluded by W). Applying the row identity with q,s exchanged, the two i-parents both have value +1 at s since 16+j+7(−1−u(s)) must be at most 8; the two k-parents likewise have +1 at q. Every cross pair opposes at both q and s and so has ordinary product at most 1. But either i-parent now has row sum 2+j, which exceeds 2. This contradiction and its sign-reversed version prove the matching assertion.

No two used positive roots p_i,p_k can be adjacent. If they were and q_i were adjacent to p_k, Z_i(p_k)=−1, yet neither i-parent can be negative at a neighbor of its own negative site q_i. Thus q_i is not adjacent to p_k, and both i-parents are −1 at p_k because Z_i(p_k)=−2. Reversing i,k likewise gives p_i nonadjacent to q_k. So Z_i(q_k)=1+[q_i~q_k]≥1: some i-parent is +1 there. That parent's row sum is 2+j−14 < −8. Opposite cross directions were excluded by W; equal ones are impossible by their opposing signs at p_k. Contradiction. Sign reversal gives independence of the negative roots, also for potentially nonisolated 020 endpoints.

For distinct tickets, sharing a direction (of the same sign) would now force δ_i−δ_k to be a difference of two other ordinary parents, impossible: the coefficient vector uses four distinct sites, and its station square is 84−14t≥56 for t=0,1,2 crossing edges between {p_i,q_i} and {p_k,q_k}. Thus every entry of their cross-product matrix is in the stated seven-element spectrum.

### Exactly one crossing edge is impossible

If t=1, then Z_i·Z_k=(32+2j)−70/2=2j−3. Every row and column sum is 2+j modulo 7 and between −8 and 8. For j=1 the two sums are −4 and 3, while for j=2 they are −3 and 4. Order rows and columns by low then high. If the low-low element is a, the high-high one is a+7. No two elements of {−4,−2,−1,0,1,2,4} differ by 7.

### Zero crossings are impossible

All four roots now form an independent set. Set (p,q)=(p_i,q_i), (r,s)=(p_k,q_k). At r,s the first parent sum takes values −1,+1 respectively. A parent taking both cannot occur since its row sum would be 2+j−14. Let A take −1 at r and B take +1 at s; they each vanish at the other's station. Likewise C takes −1 at p and D takes +1 at q among the two k-parents. Consequently **each cross pair has two compulsory sign disagreements**. For A,C they lie at p,r (opposite signs within A); for B,D they lie at q,s (opposite signs within B). For A,D they lie at q,r (both negative within A); for B,C at p,s (both positive within B). All four pairs of disagreement stations are graph nonedges.

No cross entry can be 0: after reversing the second source its two disagreements become agreements, and either they are on the same shore (orthogonal prohibition) or on opposite shores at a nonedge (018 prohibition). No cross entry can be +1: its two opposing sites would have to be adjacent. Nor can any be +2 or +4 with an opposition. The two off-diagonal entries A·D and B·C cannot be −2: after reversing one source this would be a +2 same-sign agreement pair and hence give a true 230. These observations include the K2 cases rather than silently excluding them.

Every row and column now sums to j−5. For j=1 a row of strictly negative allowed entries summing to −4 must consist of two −2s, prohibited at the off-diagonal positions. For j=2 the only possibility is one −2 and one −1. The off-diagonal entries must therefore both be −1. But
     
    V = d_q+d_r − D+A = d_p+d_s − B+C,

the equality being exactly A+B−C−D=δ_i−δ_k. In the left expression D and −A both have value +1 at q,r and dot product +1. The two station norms and the two positive entries give V of charge 2 and squared norm 50+34−56=28, with V(q)=V(r)=1. The right expression likewise gives V(p)=V(s)=1. These are four distinct positive sites on **the same physical field**. Since the sum of V is −22, all the integers V_x(V_x+1) are nonnegative and sum to 28−22=6: four positive sites would contribute at least eight. This closes the last zero-crossing possibility even in the presence of 228.

Thus t=2 for every pair. The selected positives see every selected negative except their own partner. Two positive roots share at least m−2 common neighbors in the graph, so m≤4 by the ambient codegree two. This proves the theorem.

### Direct physical price

Let n2 be the number of the graph's 4,158 nonedges having two actual opposite-shore 016s. At product four a physical square contributes no opposite-shore nonedge, and a single-edge four-intersection contributes three; the two-star and 2K2 intersections are [excluded here](https://github.com/mxym/math/commit/9cfa7c4a79f6e3c8452332aae485b8984581da6b). Hence

    max(0,32D−4158) ≤ n2 ≤ 4L020 + 4L022 + 3B1.

There is one payment per actual double nonedge, not one for every same-shore 016 that happens to traverse it. The equality case per axis is a physical cube condition, not an assertion that all such cubes occur or that different axes cannot share one. No whole support is excluded by this single inequality. Run `python3 -IB verify.py` for exact integral sign, norm and contact checks.
