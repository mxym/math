# Exact 016–024 physical incidence tariff for high-contact partner receipts

Zhang, Yongxian

Use the physical through-edge receipts of the [partner-pair inverse theorem](https://github.com/mxym/math/commit/65519bb93cde18a62120be17e147db15e19b06b7). Here F is the actual cost-26 unit field obtained from a cost-one product, H is the actual unit field of cost s=28,26,24,22 at the other center, and both are oriented for (+,−) on their common edge pq. Write C+,C− for their common positive and negative sites, T=|C+|+|C−|=(s+2)/2. Their difference L is a genuine independent-shore 024 of the two orthogonal centers. Let E denote the number of actual edges between C+,C− (including pq), and eF,eH the actual numbers of edges inside one shore of each field (equal on the two shores). Let P denote the 16-vertex support of this actual ordinary through source f and W the 24-vertex support of L. For x outside P, let t_f(x) be its common number of neighbors in each of the two f-shores, and put k_i=|{x in W outside P: t_f(x)=i}| for i=0,2. Then
```
  2(E−eF−eH) = 3T−8−k₂+k₀.
```
Consequently every such common crossing must contain eF+eH plus at least **15, 13, 12, 10** real edges at s=28,26,24,22, respectively. This strengthens the [older 11/9/8/6 screen](https://github.com/mxym/math/commit/8c4a0563fdfdbe7e1344b2914815bac3d7cc0b38) and can filter the same four partner stocks. It is not an exclusion of the remaining graph candidates. It asserts a necessary incidence property of pairs actually used as receipts, not of all algebraic field pairs.

### One companion

For L-zero x write h(x)=|N(x)∩L+|=|N(x)∩L−|. By the older common-shore identity,
```
  2(E−eF−eH) = sum over C+ union C− of (4−h(x)).
```
Let t be the number of common sites on the 24 wing tips, g the number of common sites outside the 39 named vertices. On the roots h=3, common tips h=1, the cap is never common, darks cannot be common; outside all named vertices both fields equal −f. Therefore T=2+t+g. The support P consists of both roots, six tips (the other three ordinary neighbors at each root), and eight other points. The cap has no ordinary sign because it neighbors two opposite ordinary signs and both shores are independent. Exactly g of the eight are exterior, and d=8−g are dark. Write u for the number of the six occupied tips in W. Then |P∩W|=u+d. Count ordered physical adjacencies (x,y) with x in P and y in W; pairs belonging to both sets are counted in both directions as necessary.

- From P: the roots give 12; a tip in W sees four opposite-shore L sites, while an L-zero tip sees exactly two W sites; the d occupied dark points each see four. Each exterior ordinary point sees 2h(x). The total is
  `12 + 4u + 2(6−u) + 4d + 2 sum_ext h(x)`.
- From W: its u+d ordinary support points each see four P neighbors. Elsewhere a point sees 2 t_f(x), where t_f=0,1 or 2. Thus the total is
  `4(u+d)+2(24−u−d)+2(k₂−k₀)`.

Equating and using d=8−g gives sum_ext h(x)=4+g+k₂−k₀. Substitute into 2+3t+4g−sum_ext h for the total common deficit to obtain the displayed identity.

For completeness, every ordinary 016 has exactly eight exterior points with t_f=2 and eleven with t_f=0. Indeed 5t_f≤16 at any exterior x by applying (A²+A)1_{P+}=12·1_{P+}+16 and using the four positive neighbors of each negative neighbor; this gives only t_f≤3, so one also uses the physical ordinary nucleus: the [113-mask classification](https://github.com/mxym/math/commit/fa23d04808c2b8d328ae8c8455d560633db9d71f) proves at most two. Alternatively, on each eight-point shore the residual positive-pair codegree graph is an eight-cycle with each edge of capacity one; three positive neighbors of one exterior point would require a triangle. Once t_f≤2, its sum over the 83 exterior points is 8·14−8·4=80 and its sum of binomial(t_f,2) is 2·binomial(8,2)−8·binomial(4,2)=8. Thus the three counts are (11,64,8). In particular k₂≤8 and k₀≥0. The four stated bounds are ceil((3T−16)/2).

### Two simultaneous companions in the zero-product channel

At j=0 both H₊,H₋ are genuine 028 at the same edge, by the [double unit theorem](https://github.com/mxym/math/commit/3e82d872c78357f37b036ee5c7073f58d86851de). Write E₊,E₋ for their separate common crossing counts with the same F, and W₊,W₋ for the two difference supports. On the 24 tips these supports are complementary: one is used by z−w and the other by z+w. They both contain all twelve darks, and neither contains any other point. Define G₂ to count the double-touch ordinary exterior points outside the 39 named sites, and B_d to count the ordinary blind points among the twelve darks. Then the **exact joint tariff** is
```
 E₊+E₋ = 2eF+e(H₊)+e(H₋)+31+G₂+B_d.
```
Indeed each root neighbors exactly two ordinary double-touch exterior points. For the positive root, count common neighbors with the seven other positive ordinary sites: 14 in total; 4·3=12 contributions from the four negative ordinary neighbors of the root, and each exterior double-touch neighbor contributes one further positive partner. The negative root is identical. Set c=1 if the cap is a double-touch point, otherwise zero. There are 4−2c double-touch tips across the two wings, and therefore 8−(4−2c)−c−G₂=4+c−G₂ double-touch darks. The two W's together count the tips once and the darks twice, giving k₂(W₊)+k₂(W₋)=12−2G₂. All wing tips outside P see a root in P and are not blind, so k₀(W₊)+k₀(W₋)=2B_d. Sum the two one-companion identities at T=15 and divide by two. The count is an incidence sum: an edge present in both crossings is counted twice, not treated as two distinct physical edges.

Run `python3 -IB verify.py` for independent checks of the ordinary cycle/moment inventory and both double counts over the full relaxed range of the integer parameters. The arguments above, rather than a sampling hypothesis, provide the coverage.

Independent maintainer-side arithmetic replay exited 0: 20776 one-companion parameter cases, 116 joint zero-channel cases and both ordinary defect cycles. All four lower screens 15/13/12/10 reproduced.
