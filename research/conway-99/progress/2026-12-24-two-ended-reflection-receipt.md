# Actual two-ended 337 comparisons: triangle-free corner receipts and short excess-degree payments

Zhang, Yongxian

Fix a graph and one actual cross-root basis as in [the surplus construction](2026-12-24-cross-root-basis-surplus.md) and [the two-ended theorem](2026-12-24-unanchored-r7-and-two-ends.md). Use the all-337 basis for the latter theorem; alternatively restrict the former mixed basis to leftover fields with two true 337 baselines. Baselines are distinct, individually assigned actual slots. No surplus field is a baseline. Each surplus field b counted below has its two distinct positive roots p,q assigned to two actual baselines a,c sharing the respective root **and its actual four zero neighbors**. Every actual unit 337 has two nonadjacent positives, 35 negatives, and exactly ten negative and four zero neighbors at a positive root. Write r(x,y)=||x-y||²/2. We study a subset selected from this fixed basis, not all possible competing basis choices.

Put F=b-a, G=b-c, t=F·G and W=a+c-b. These are actual integral fields: F,G are neutral, W has charge three. Equal squared norms of a,b,c give
```
W²=37+2t.
```
Opposite nonzero signs in F,G require b=0 and one of a,c at +1 at that site: at any site with b=±1, both differences have the same weak sign. Each baseline has only one possible new positive after its shared root; each opposite contribution is exactly -1. Thus t≥-2, and t≥-1 if one baseline preserves the source positive pair; t≥0 if both do. For t=-2,-1,0, W is a true unit 333,335,337 respectively. For completeness an integral charge-j field satisfies sum = -11j and Ax=-4x-2j·1; d_z=3e_z-Ae_z has charge one, norm 23 and d_z·x=7x_z+2j. A charge-three field of cost ≤37 cannot have x_z≥2 by subtracting d_z (charge two, cost at most 20 <22), nor x_z≤-3 by adding d_z (charge four, cost at most 30 <44). At x_z=-2, adding d_z leaves a positive at z and gives cost ≤44, which cannot accommodate a positive together with sum -44. Low charge-three fields are therefore unit.

## One inverse graph per genuine low corner

For each fixed actual W of one of those three types keep the baseline vertices i occurring in comparisons that give precisely this W. Let a_i be the physical baseline, with its single designated slot s_i=(p_i,Q_i), and v_i=a_i-W, r_i=v_i²/2. Distinct baselines are distinct fields. A central field b between i and j gives precisely the single edge ij of a simple undirected graph: b=W+v_i+v_j is uniquely specified by the two baselines and W; i≠j and p_i≠p_j. Also v_i=b-a_j vanishes on the closed star N[p_j], not merely at p_j. On every edge v_i·v_j=t and 2W·v_i+v_i²=37-W²=-2t. If i,j,k formed a triangle, Z=W+v_i+v_j+v_k would have charge three and squared norm W² (three single shifts and three cross terms cancel). At each distinct p_i,p_j,p_k it takes value +1, since the other two shifts vanish there. This contradicts cost ≤37 even without unitness, as three positive entries and sum -33 require cost at least 39. Thus the inverse graph is triangle-free. With n_W contributing actual baselines and m_W actual central fields one has m_W≤floor(n_W²/4) and 2m_W=sum_i deg(i). One should use this in conjunction with the actual degree budgets below: n_W is not an independent raw shell multiplicity.

## Opposite roots, and global nonoverlap of the new payments

Fix i, group its neighbors j according to the actual root q=p_j. It must be a blind root of v_i. Fix two members j,k of that same group. Their central fields b_j=W+v_i+v_j and b_k=W+v_i+v_k have the same two positives p_i,q and the same real slot s_i; their q-slots actually differ since only one global baseline is assigned to any slot. The [same-positive obstruction](2026-12-24-double-slot-r10-three.md) at one shared slot rules out radii seven and eight; the neutral minimum rules out smaller positive radii. Thus d=r(b_j,b_k)=r(a_j,a_k)≥9. Orthogonality v_i·(a_j-a_k)=0 follows by subtracting ||a_j+v_i||²=||a_k+v_i||²=37=||a_j||²=||a_k||². Hence
```
r(b_j,a_k)=r_i+d.
```
At q, the slots of b_j,a_j agree, as do those of b_k,a_k. Let S_j,S_k be their respective four zero-neighbor sets and h=4-|S_j∩S_k|. There are 10-h common negative neighbors at q. Their shared positive q contributes 1 to b_j·a_k, and only the two other positive entries can contribute negatively to that dot product. Therefore
```
r_i+d ≤ 28+h ≤32.
```
If d=9 then h≤3. Indeed in the [same-positive midpoint](2026-12-20-conway-337-common-pair-midpoint/README.md), c=b_j−(A1_U−3·1_V−1) for U,V the two nine-point difference shores (with b_j=-1 on U). The common positive p_i is blind, q sees h on either shore. Hence c at these sites is 2,2-h respectively. It has charge three and squared norm 43−14e(U). The field u=c-d_(p_i) has charge two and cost 26−14e(U); since q is nonadjacent to p_i, u_q=2-h. An entry -2 would, by adding d_q, give charge three and cost ≤29<33. This excludes h=4. In particular **every actual blind opposite root q pays for at most one neighbor of i if r_i≥23**: for r_i≥24 no d≥9 fits, and for r_i=23 only the now-impossible (d,h)=(9,4) could fit.

For r_i=20,21,22 choose any tree in each nontrivial single-q group, selecting m-1 pairs of true central fields for a group of size m. They are genuine same-positive one-shared-slot pairs with 9≤d≤32-r_i (12,11,10 respectively); if d=9 then r_i+9≤31. All selected pairs are globally distinct, even as W,i,q vary. A central field has a unique W and a unique simple-graph edge for the chosen basis. Two distinct central fields for the same W yield two different edges; they share at most one vertex i. Their other root q is then determined. These C-C receipts share no unordered pair with any old basis-to-central C-B or basis-to-basis B-B comparison. In particular define g_i as the number of distinct opposite roots actually attained among the neighbors of i. Then
```
sum_(W,i: r_i=20..22) (deg(i)-g_i)
   ≤ #actual C-C pairs, same positives and one shared slot, 9≤d≤12,
```
and the finer per-r thresholds hold on the same joint assignment (do not add a loose bound for each radius after pooling). Also g_i≤n0(v_i), the number of closed stars on which v_i vanishes identically. This is a real C-C stock, not an extra charge from another basis.

## Absolute caps on blind-root degrees

Each v_i is the difference of true 337s sharing a positive root, so at most two of its entries have absolute value two (the two nonshared positives), and none have higher absolute value. For k such entries, 2r_i−4k entries have absolute value one, and the absolute mass is 2(r_i−k)=2m. With z=(2A+I)|v_i| the number of zeros is n0(v_i), all entries are nonnegative integers, exactly 2r_i−4k are odd, and
```
sum z=58m,     sum z²=98r_i+32m²
```
because (2A+I)²=49I+8J. Given a proposed n0, start the remaining odd entries at one and even positive entries at two. Greedily increment a smallest positive entry by two until the prescribed sum is reached; this realizes the smallest possible squared sum (exchange two units if the recipient's marginal cost is smaller). Reject negative/excess starting mass, parity mismatch, or minimal squared sum above the target. This necessary condition gives the following integer upper bounds, with columns k=0,1,2:
```
r        20       21       22       23       24       25       26       27       28
k=0       7        7        6        6        5        5        4        4        4
k=1       8        8        7        7        6        6        5        5        4
k=2      10        9        8        8        7        7        6        6        5
```
For reproducibility:
```python
def n0cap(r,k):
    from heapq import heapify, heapreplace
    m=r-k; odds=2*r-4*k; best=-1
    for z in range(100-odds):
        h=[1]*odds + [2]*(99-odds-z)
        d=58*m-sum(h)
        if not h or d<0 or d%2: continue
        heapify(h)
        for _ in range(d//2): heapreplace(h,h[0]+2)
        if sum(a*a for a in h)<=98*r+32*m*m: best=z
    return best
```
At radii 23,24,25,26,27,28 these are unconditional bounds on deg_W(i), at most 8,7,7,6,6,5 even without the double count k. At radii 20,21,22 excess above the tabulated number needs distinct actual C-C payments as proved above. Combine by 2 sum_W m_W=sum deg, with the residual radii counted separately. In particular this is an exact partition of actual double-ended demands, not a claim that every such demand has t≤0; t>0 is still open. It gives an inventory interface valid on mixed faces and does not itself exclude rank 38.

Independent integer calculation reproduced all 27 tabulated blind-root caps exactly.
