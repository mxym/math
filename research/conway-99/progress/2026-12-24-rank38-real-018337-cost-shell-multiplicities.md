# Rooted charge-two multiplicities for every actual mixed 018–337 incidence

Zhang, Yongxian

Work at rank 38 in a hypothetical SRG(99,14,1,2). This is a tariff for all genuine 018 incidences, not for only one representative in each short component. It is not a global contradiction. Use the same genuine rooted charge-two inventory j_T as in 49f09a31 and b585b69; these are separate inequalities on the same resources, not sums of independent supplies.

For an actual four-neighbor good slot s=(p,Q), let f range over all oriented unit 018s having positive root p and four negative neighbors Q; their negative and positive shores are independent. Let b range over all genuine 337s with b(p)=1, b(Q)=0 and b=-1 on the remaining ten neighbors of p. Put d_i=(3I-A)e_i and D_Q=sum_{i in Q}d_i. On this occurrence define
```
D=8+b·f,     h=b+f-d_p,      K=f-b+d_p+D_Q.
h²=22+2D,    K²=54-2D.
```
Directly, h(p)=-1 and h vanishes on the fourteen neighbors of p. K(p)=-1; the four +1 neighbors of K are Q, the four −1 neighbors are their triangle partners and the other six are zero. Thus a rooted actual receipt (K,p) recovers the slot and its polarity without any choice. The signed sums of h and K equal −22. The mass floor gives D≥0 from h and K²≥30 from its four positive singles, hence D≤12. D=1 would give the impossible raw charge-two cost 24 (explicit proof in 36d2017e). Define A_D as the number of these actual ordered (s,f,b) incidences of grade D. Each maps to j_(54−2D); write μ_D for its maximum multiplicity.

**A unique zero on each row.** If D=0 then h is the negative characteristic of a 22-vertex independent Hoffman coclique: the signed sum and squared norm force all entries to be 0 or −1; at negative vertices its equation Ah=−4h−4 gives zero neighbors in its shore. At q, the other positive of b, f(q)=−1, because p,q are nonadjacent and b(q)=1. Any two such 018s share all four negative Q and q, and share the positive root and at least two positive QQ vertices: each uses at least four of the six QQ. (QQ are the six remote sites with two parents in Q.) Opposite overlaps are absent for any two 018s in this slot, by the unit-difference theorem underlying 90b87ad4; hence their ordinary product is ≥8. For distinct such f,g, their difference is also the difference of two distinct Hoffman characteristic vectors. Its half squared length 18−f·g is 8 or 10, since the ordinary distinct-slotmates' products are exactly among 7,8,10. Hoffman distances 8,9,10 are unconditionally impossible: the independent difference shores of size r and their 22−r common blind points force (r−7)(r−11)≥0 (the independent-shore n0 bound). Thus at most one 018 in this slot has D_b(f)=0 for the fixed b. This uses no absence hypothesis.

**True relative prices.** Suppose a rooted receipt has multiple sources (f_i,b_i). Write c=b_i−f_i, independent of i. All sources have exactly the same D because it is fixed by K². Distinct sources have different anchors and 337s, and for i≠j
```
r_ij=(b_i-b_j)²/2=(f_i-f_j)²/2=18-f_i·f_j ∈ {8,10,11},
D_(b_i)(f_j)=D-r_ij.
```
The second relation follows by subtracting the products with b_i and using ||b_i||²=||b_j||²=37. The alternatives on the right must occur as actual grades on that same b_i row, not just formal integer values.

* D=0,2,3,4,5,6,7 or 9: multiplicity 1. Negative grades and grade 1 are impossible.
* D=8: multiplicity at most 2. Every other anchor at a fixed source must have grade zero there.
* D=10 or 11: all partners of a source have product 10, except possibly one with r=D, as that one consumes its unique zero. (The unused r is impossible by negative grade or grade one.) The graph of product-10 edges on the sources is therefore complete with at most a matching removed. By the diamond restriction at 90b87ad4, outside a ten-triangle any fourth vertex has at most one ten-edge into it. In a complete graph minus a matching a fourth has at least two; consequently any family of size ≥4 is triangle-free, and has at most 4 vertices. At four it is exactly an induced ten-cycle, with the two diagonals of product d=18−D. For diagonals (1,3),(2,4), h13=c+f1+f3−d_p and h24=c+f2+f4−d_p are negative Hoffman characteristic vectors, by D_(b_i)(f_j)=0. Their difference has ordinary squared norm
```
4·18 + 4d − 8·10.
```
For D=11 this is 20, so the cocliques are distinct at forbidden distance 10. Thus μ_11≤3. For D=10 this is 24, so μ_10≤4 and every fourfold receipt really produces two distinct Hoffman sets at distance 12, both containing p. This last fact alone gives no single-use bound on the set pair.
* D=12: μ_12≤7. In the ordinary square six-space mod seven used in 5a273012, center the charge-three c as C=c+(1/3)1. For every source f_i, C·f_i=D−26=−14, and C²=(71−2D)−11=60−2D=36 (c has signed sum −33). The image of C thus has nonzero square norm 1 and f_i lies in its five-dimensional square-determinant perpendicular. No product 7 can occur among these sources since r=11 would require grade 1. Their physical two-color 8/10 subfamily in the square five-space has cap 7 from the full three-orbit no-seven verification of 381be485. Its assumptions depend only on this five-space and true same-slot 018s, not on where C came from. No finite candidate is asserted to be attained as source.

**Global per-shell rows.** Accordingly
```
       D  0  2  3  4  5  6  7  8  9 10 11 12
       T 54 50 48 46 44 42 40 38 36 34 32 30
    μ_D ≤ 1  1  1  1  1  1  1  2  1  4  3  7
```
For each listed D, A_D≤μ_D j_T (and A_1=0). More precisely, if weighting each individual occurrence by the inverse of its physical preimage size or a proved upper bound thereon, take the strongest valid weight for that occurrence; do not add the weights for two overlapping counts. For any combination of grades use their disjoint cost shells. In particular incidences with D≤3 all pay individually in j_54+j_50+j_48. A nonnegative linear objective or additional physical-cap constraint can be combined with these rows before projection.

**QQ refinements.** At a QQ site y, K(y)=f(y)−b(y)−2. On QQ, b has values 0 or −1 (its second positive may not have two zero common neighbors with p, by 2026-12-20-unit-26-37-transport.md). The 018 values there are 0 or +1. Thus for a fixed K,p and fixed actual six-site mask J of b's QQ negatives, f's entire positive QQ signature is fixed. If the signature has size ≥4 all such distinct sources must have pair product 10 (≥5+4 and no opposed overlap), so there are at most 3; at size ≥5 at most 2, since a genuine ten-triangle must have exactly four common QQ positives, and at size 6 at most 1 (two would have product ≥11). At T=30, K has only unit coefficients by equality in the positive-mass floor. In particular its QQ sites can never be −2. For each such source its true f covers all QQ positions where b is zero. For the restricted collection of b's with no negative QQ (a=0), or with only one QQ negative and q adjacent to Q, one has D≥4 throughout: at least 4 of eight far positives of f are on QQ so at most 4+a can be b negatives; if q touches Q then f(q)≥0. Precisely D=9−|P_far(f)∩N(b)|+|N_far(f)∩N(b)|+f(q)≥4−a+[q touches Q]. Between any sources in this restricted collection a collision can only have D=12,r=8. Hence every such collision is T=30 and its anchors form a ten-clique. They cover at least 5 QQ positions each, so a triangle is impossible: multiplicity ≤2 over the whole a=0 or (a=1,q touches Q) subcollection. If one restricts to a=0 alone, all signatures at T30 consist of all six and multiplicity is 1. These are restricted improvements, not additional receipts to add to the all-source rows.
