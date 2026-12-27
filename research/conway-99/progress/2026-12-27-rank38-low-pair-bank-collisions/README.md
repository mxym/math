# All-cost three-pair banks and their low, uniquely rooted physical receipts

Zhang, Yongxian

In the rank-38 no-018/no-genuine-026 branch fix a physical neutral slot (p,Q), and a **pair sum S** of two distinct sources. Write k for its number of unordered decompositions. Without restricting the cost of any third-source field:
* In the 016/020/022 bank k≤3. At k=3, S²=50, at least two opposite pairs consist entirely of 022s, and this bank pays a unique physical charge-four field of norm 54 (no extra root factor).
* Including 024s, at S²≥58 one has k≤3, and at S²≥60 one has k≤2. Three at S²=58 require at least two pure 024 opposite pairs, and pay a distinct **rooted** physical charge-four pair (Y,p) of norm 62; unrooted uniqueness is not asserted at 62. Every k≥4 in the full bank therefore lands at S²=50,52,54 or 56: its marked Y=S+D_Q has norm 54,56,58 or 60, all in the existing original station table. For 54,56,58 the physical Y uniquely recovers p; at 60 at most two p are possible. The norm-62 statement is a mathematical injection only, not automatic index availability.

## A real inverse family, not pairwise compatible hypothetical owners

Suppose first that every diagonal u_i=a_i−b_i of the actual opposite pairs a_i+b_i=S has d_i=u_i²≤38. Distinct pairs have disjoint endpoints. Each pair i,j of diagonals has cross endpoint squared distances `||(u_i±u_j)/2||²`; both are ≥14 and not 18, and their sum is (d_i+d_j)/2≤38. So at least one is 14 or 16: a true short difference (called short below). Its two physical edges are a perfect matching between the endpoints of i and j. No triangle of three true short edges can occur on distinct sources, by the [physical blind-angle restrictions](https://github.com/mxym/math/commit/896dec9c2d4678501ccedda564ccb2cc8e802cb5). With ≥3 groups, no pair of groups can have *both* cross distances short: a third group's endpoint has a short neighbor in both groups, making a triangle. The unique short matching on each pair can be signed consistently so that for all i,j it pairs opposite signs, i.e. `h_ij=(u_i+u_j)/2` is short. Indeed orient each group against a fixed first one; the wrong matching on any remaining pair would close a short triangle through one endpoint of the first.

Four groups would give `h12+h34=h13+h24`. A vanishing four-short relation must consist of two opposite pairs by the [physical four-short proof](https://github.com/mxym/math/commit/faf5ac337efa6d0bf071ba7196e514595a4e6107), whose scalar argument only uses short line products and applies to these actual directions. An equality across the two sides would make the diagonals of two groups equal, impossible. Thus both sums are zero. Put a=h12,b=h13,c=h14. Since Σu_i=0, the four u_i are a+b+c, a−b−c, b−a−c, c−a−b. Their average squared norm is a²+b²+c²≥42, exceeding 38. Hence k≤3.

For three groups put a=h12,b=h13,c=h23, so the three diagonals are a+b−c, a+c−b, b+c−a. The short lines a,b,c are distinct even projectively: positive equality identifies two u_i; negative equality, for instance h12=−h13, would give h23=−u1. Then d1≤16 and for any other group d1+dj≤54, contradicting d1+dj≥56. Blind 014 pairs have absolute product 2; blind 016 pairs have 0,1,2,4 as possible absolute products; mixed pairs have absolute product ≤6. The signed-angle check gives only these four necessary tables, up to permutation of the three short lengths:
```
a²,b²,c²    a.b,a.c,b.c      the three d_i
14,14,14      2,2,2           38,38,38
14,16,16      4,4,4           38,38,38
14,16,16      5,5,4           38,38,34
14,16,16      6,6,4           38,38,30
```
No realizability of any table is asserted. Since d_i=2(i_a+i_b)−S², two d_i=38 force the extremal pure opposite pairs and the asserted S² in each stated bank. The universal lower S²≥50 and the original input norms make the required d_i≤38 immediate for s≤22, or for s≤24 and S²≥58.

## Physical prices and an exact common-source triple collision identity

Y=S+D_Q has value −2 at p, +1 on Q, −1 at their four mates and zero in the other six positions in N(p); Y²=S²+4. Recover Q and S from (Y,p). Two eligible roots need at least two −2 and six positive vertices since any distinct vertices have at most two common neighbors: defect ≥16, ruling them out at Y²≤58. At Y²=60, three roots plus six positives require defect 18>16. This proves the claimed finite multiplicity. Distinct rooted classes (S,p,Q) map into distinct (Y,p); in the k=3 size≤22 subcase no two use the same physical Y at all.

At each actual slot with m sources in a fixed bank, the number of **unordered pairs of distinct ternary owners** with the same total F and one source in common, summed over all F, is exactly
```
(m−4) Σ_S binom(k_S,2)     (understood as zero when m<4).
```
Two opposite pairs for one S supply four different sources, and their common founder f can be any of the other m−4. Conversely one shared source is uniquely recoverable from two distinct ternary owners. In the size≤22 bank `Σ binom(k,2)=Σ(k−1)_+ + #{S:k=3}`, and the last term across the whole graph has the unique actual norm-54 receipt above. This formula does not count disjoint ternary-owner collisions or multiply one Y by the number of possible common founders when claiming the number of **pair-sum** classes.

The four charge-four marks are E: edge (−2,+1), W: centered wedge (+1,−2,+1), T: triangle (−2,+1,−1), U: triangle (−2,0,0). As in the [norm-56 inverse](https://github.com/mxym/math/commit/ed3649ec7083676d4ba22b8adab27f5ca3fce1ac), eligible root count is bounded by min(E/4,W/6,T/4,U/3), with physical multipliers 1386,8316,1386,693 on each single-position frequency. Use 344W−343C at the isotropic norm 60. The included code checks sixteen W and four C labels against the original station atlas. No overall rank-38 exclusion is claimed.

Reproduce: `node verify.cjs` and `python3 -IB marks.py station-atlas.tar.gz`.