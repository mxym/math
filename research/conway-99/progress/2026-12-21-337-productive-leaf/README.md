# A 337 has at most one productive companion leaf

Zhang, Yongxian

Assume a hypothetical SRG(99,14,1,2) with no unit 026 in the graph or in the fixed maximal seven-extension under consideration. Use D=3I−A, d_x=D e_x and 337 b with positives p,q, common negatives C, two four-zero decks L,R, and charge-one companion v=b−d_p−d_q. Its ten positive sites K=C∪L∪R induce the usual path forest. A productive leaf is a cross edge xy of K with just one exterior K-neighbor t and a far-zero cap s. The cross-cap theorem forces t∈C; its component is a three-path t−x−y, taking x as the endpoint adjacent to t. The fixed-extension scope of the old path and 135 theorems applies throughout.

## The productive flag and the equal-ended C four-path

The companion reflection v'=d_x+d_y−v has exactly two negative doubles s,t and no positive double. Adding d_s+d_t gives a genuine 337 b' with positive pair s,t. Its companion K' contains the full four-path p−x−y−q, with remaining sites the six old far-negative sites missing x,y. The old p,q now belong to the same near deck of t, since they meet t and miss s. Of x,y, precisely x meets both s,t and is in the new C. Thus the new four-path has equal near ends and an internal C-site.

Conversely any four-path containing an internal C-site must have equal near-colored ends, with two different colors at the other near positions. Name it u−x−y−v, with x in C, y in L, and u,v in R. Reflect its middle edge x,y. The negative companion doubles are the endpoints u,v; the edge cap is old p and gives no extra double. After adding d_u+d_v, the new positives are u,v, the old p is a far zero, the old q is a common negative, and xy is a cross edge with q as its sole external companion neighbor. The other positive companion sites miss x,y by definition of the reflection. The middle-edge reflection is involutive, so we recover the productive flag with cap p. The uniqueness of a four-path on any one marking gives the exact linkage
```
sum_b l(b) = sum_b d(b),
```
where l counts productive leaf flags and d indicates an internal-C four-path.

For completeness the target's own cross leaf yq always has an old far-negative cap in the target. In source b, y is a near zero of q, so the cap a of yq is negative (otherwise PZZ gives 026). It is not common-negative: adjacency from another C-site would give an additional K-neighbor at the original leaf y. Hence a is q-only negative, with v(a)=0; a touches y and misses x because xy already has cap s. It follows that v'(a)=−1, so the unit b' forces a to miss both s,t and stay negative.

## No two productive flags

First, the cap s of any productive flag sees no old K-sites other than x,y. At every old K-site r outside {x,y,t}, v'(r)=−1 because its K-path is a component. The term d_s+d_t would create a forbidden −2 if r met s. And s misses t because they are the new two nonadjacent positives. Therefore s misses every old C-site, and distinct productive leaves have distinct caps.

Suppose two productive flags exist, with old path components t_i−x_i−y_i, caps s_i and switched fields b_i, for i=1,2. The two paths are distinct disjoint components (a 3-path with a C endpoint has only one cross edge). Each cap misses the other entire path, by the preceding locality. In b_1, the old x_2,y_2 both stay negative: their old companion values +1 reflect to −1 at sites missing x_1,y_1, and they miss both new positives t_1,s_1. The old cap s_2 has reflected companion value zero, misses t_1 (it misses all C), and has b_1-value −1 if s_1~s_2. Then x_2,y_2,s_2 would be an all-negative triangle of b_1 missing its positive t_1, since t_1 sees none of x_2,y_2,s_2. This contradicts the unconditional requirement that each negative triangle of a 337 sees both positives. Thus s_1,s_2 are nonadjacent.

Put S_i={t_i,x_i,y_i,s_i} and P={p,q}. Each S_i has four edges (triangle x_i y_i s_i and its one leaf t_i). The two S_i are disjoint and anticomplete, and the four edges between P and S_i are p–t_i, q–t_i, p–x_i, q–y_i. Each P∪S_i therefore has six vertices and eight edges. The identity D²=7D+2J gives ||D1_{P∪S_i}||²=86, ||D1_{S_i}||²=60 and D1_{S_1}·D1_{S_2}=32. Since b+b_i=D1_{P∪S_i}, we get b·b_i=6. Also b_1−b_2=D1_{S_1}−D1_{S_2} has cost 56, so b_1·b_2=9.

The neutral u=b+b_1+b_2+1 has squared norm 111+2(6+6+9)−99=54. At the four independent sites X={p,q,s_1,s_2}, u has value +2: old p,q become zeros in each b_i, and s_i goes from old zero to positive in b_i and stays zero in the other. At t_i and y_i, u is zero: t_i has labels (−1,+1,−1) in (b,b_i,b_{3−i}), and y_i has (0,0,−1). At x_i, u=−1: its labels are (0,−1,−1), since x_i is a common negative of the switched pair s_i,t_i. Every one of these six sites sees exactly two of X: both p,q for t_i, and its own original root plus s_i for x_i,y_i.

Now h=u−D1_X has charge −4 and norm 54+116−112=58, because X is independent and u·D1_X=56. Its coordinate sum is +44. On X it has four −1 entries; on t_1,y_1,t_2,y_2 it has four +2 entries (the two x_i have +1). Each of those eight entries contributes two to Σ h_j(h_j−1), and every integer coordinate has nonnegative contribution. But the prescribed norm and sum give Σ h_j(h_j−1)=58−44=14<16. Contradiction. Hence each b has **l(b)≤1**.

## Strict 040 population bound

Count oriented fields, and let B count 337 fields, T_- count distinct neutral norm-40 fields carrying an all-−1 triangle, and U121 count unit 121. In the earlier ten-lift counting argument, write n_i,e_i for the near/C degree histograms of K and j for the number of isolated cross edges. The number of further disjoint sign reversals, after charging possible overlaps over the population, is at least the sum of
```
  E = n_1+e_1+e_2 + max(0,n_0+e_0−j−l) − 2d .
```
All caps on other cross edges are negative, so only the j isolated edges and l productive leaves can charge a positive-triangle overlap. The checked 127 K-path lists give `2E−l+d ≥ 11` for the integer l range cut by l≤1. Summation and the exact linkage cancel l,d. The ten forward lifts, the additional orientations, and T_- all have no coordinates of absolute value 3. Subtracting the 156U121 known triple-coordinate fields from the raw total gives
```
               G040 − 156 U121 ≥ T_- + (31/2) B.
```
With no 026, T_-≥8B, so the bounded-coordinate count is at least (47/2)B. In the separately assumed all-θ=0 case T_-=31B and the bound is (93/2)B. These inequalities do not establish θ=0 or solve the graph.


Run the published [colored-paths verifier](../2026-12-20-conway-337-colored-paths/README.md) first. Then put the accompanying `check-linkage.py` beside its `verify.py` and `certificates.json` and run it. The independent replay recovered the 16 equality rows; these are saturations of this counting estimate, not realized graphs.
