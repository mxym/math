# Many occupied 121 triangles must simultaneously carry hundreds of actual 018s

Zhang, Yongxian

In the [rank-38 one-native-Hoffman region J=1](../2026-12-30-first-native-018-span42/) of the positive-018 / no-genuine-026 branch, **at least 57 distinct physical triangles** have all three edges occupied by reflected pairs of genuine 121s, **at least 61** genuine 018 lines crossing each edge, and **at least 246** such lines in their union on this triangle. At least 29 triangles satisfy the stronger per-edge threshold 66 at the same total 246. If there is no full triangle meeting the native C, then **at least 19 fully occupied exterior triangles** have per-edge load at least 86 and total at least 301; alternatively at least 21 satisfy per-edge 89 and total 291. These bounds need neither a Fano nor a choice regarding 228. No field can cross two edges of one triangle: both its shores are independent. Thus the three loads on any one triangle count different actual 018s; the *same* field is allowed to occur on more than one triangle. None of the four triangle populations are asserted disjoint.

**From the 018 frame to physical edges.** Let P be the orthogonal minus-four projector (3I−A+J/9)/7, and P_E its restriction removing the centered C direction, of norm squared 154/9. For the frame M=sum bbᵀ over the N unoriented genuine 018 lines on E, put T=18N, mu=T/43, Delta=M−mu P_E, W=||Delta||_F². For an edge xy, M_xy is exactly minus the actual 018 load, because same-sign contacts are impossible. P_E(x,y) is −9/77 on a C-exterior edge and −10/77 on an exterior-exterior edge. The ideal loads are therefore u=9mu/77 and v=10mu/77. Take d_xy=Delta_xy, ideal load minus actual load. The graph triangles partition the 693 edges; 154 meet C, 77 are exterior. A full triangle carries six true 121s, two per edge in the present region.

**Two all-graph, not sampled, errors.** In fact the following linear algebra works for any real symmetric trace-free Delta=P Delta P. At each x the neighborhood has 14 vertices paired into a perfect matching. The restriction of P to this neighborhood has eigenvalues 4/7 on pair contrasts, 2/7 on the sum-zero even subspace and 32/63 on constants. If s is the restriction to the neighborhood of the x-row of Delta, the full squared row norm is at least sᵀ(P_N)⁻¹s (minimum norm interpolation in the P-space). The largest eigenvalue already gives sum_edges d²≤2W/7.

Record the stronger separate square costs. Let X=sum_edges d_e² and Z=sum_triangles (sum_edges-in-triangle d_e)². Using the coefficient 63/32 for all even components and 7/4 for odd components yields
~~~
(231/64) X + (7/64) Z ≤ W.
~~~
Indeed each vertex of a triangle compares its two incident d values, and the three squared pair differences sum to three times the sum of squares minus the square of the sum; the three squared pair sums give the sum of squares plus the square of the sum. Alternatively use the precise even coefficient 7/2 except for constants. The mean of s equals −4 Delta_xx/14 because the x-row belongs to the minus-four space. This gives (35/8)X+(7/8)Z ≤ W+(7/4)sum_x Delta_xx². For the trace-zero diagonal vector t we have ||P diag(t)P||_F² = tᵀ(P∘P)t ≤ (12/49)||t||²: entrywise P∘P=(783I+63A+J)/3969, and the nonconstant graph eigenvalues are 3 and −4. Taking the inner product with Delta shows ||t||²≤(12/49)W. Hence
~~~
(49/16) X + (49/80) Z ≤ W.
~~~
The two tariffs apply to the same record of all physically occupied edges, not to independent draws.

**Full-triangle ledger.** The upstream 762-term [frame certificate](../2026-12-30-first-native-018-span42/) bounds W by the lesser of
~~~
2T²/(41·43)−672286,   T²/(42·43)−645307+2428 max(g−1078,0).
~~~
For the latter keep every term of its w42g proof *except* the multiplier of 1078−g, which the checker reads as a positive rational smaller than 2428; the resulting bound no longer needs the no-full-triangle condition. The four [earlier original inventory prices](https://github.com/mxym/math/commit/a83a8d3a6c41d2f5fd8667a341aa6804e29f4df3) restrict g against N. The g/2 occupied edges force at least g/2−462 fully occupied triangles, since the other ones have at most two occupied edges. In the no-full-through-C case they are all exterior, g≤1078 and 2044≤N≤2073.

For a tariff A X+B Z, a spoiled triangle with some load ≤a or total ≤b costs at least the smaller of
~~~
A(A+3B)/(A+2B) ·(minimum ideal edge load−a)²,
(A/3+B)·(ideal sum−b)².
~~~
The first is the exact one-coordinate minimization of the positive quadratic form over the other two coordinates. The second follows by Cauchy. All tested ideal values exceed these thresholds whenever the triangle type is used. The through-C triangle (ideal u,u,v) has lower or equal spoil cost than the exterior triangle (v,v,v), and at most 154 belong to that cheaper type. Spend the error budget pessimistically on the cheapest full triangles first and take the better of the two valid tariffs. This does not presume any uniform distribution of the 121 edges. Exact replay covers all 14,045 allowed integer (N,even g) pairs and 28,206 row tests. It uses no optimization software. Run python3 -IB verify.py; for a detached copy pass the upstream span42 certificate directory.
