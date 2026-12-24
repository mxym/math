# A Fano exchange between two actual 337 triangles on one frame must change all three secondary positives

Zhang, Yongxian

Fix one signed matched three-cube frame and a root q as in the [finite actual frame inventory](2026-12-24-337-common-slot-triangles-actual-frame-inventory.md). Each realization is a triple b_i=t+w_i whose own three genuine 337s share one good slot. Two such realizations may have **different** four-neighbor slots at q. If their centroids have half squared distance seven, all three secondary positives must change, and both secondary triples must be edgeless. In particular there is no radius-seven neighbor at the same (physical frame sign,q,X), and a realization with one secondary edge has no radius-seven neighbor even after varying X. This excludes a whole short exchange, not an individual 337 triangle or the whole graph.

Let Δ=t−t' be the common difference of the three corresponding source pairs. A norm-14 neutral is a real signed Fano. On the signed cube union U, Δ is exactly 1_X−1_X', supported in the positive cube shores. Write ε_i for whether the point changes on cube i. The sum of w_i−w_j on the *unsigned support* of this Fano is 2(ε_i−ε_j). But the [all-rank signed-mass theorem](https://github.com/mxym/math/commit/1678e956f042a4fe8ccd210bef0ba7e4f192006c) bounds its absolute value by one for an actual 016. Thus all ε_i agree. If all change, X and X' occupy respectively the two independent Fano shores, proving the edgeless assertion. It remains to rule out all unchanged.

**The actual prism in the unchanged case.** Use the [same-positive Fano lift](https://github.com/mxym/math/commit/4b98843e3a16ccb6428fc7a6937bb5b8f9689d1d). The two intrinsically associated 22-cocliques are one Fano shore plus the fifteen-set W of blind points, and the other shore plus the same W. Choose their order so f_i=b_i+1_C=b_i'+1_C'. All three f_i are true 121s, each with 16 independent negatives and five positives whose unique edge joins one of q,x_i to an added positive. Both cocliques avoid q and all three x_i. The entire cube union is outside the Fano support. Every point outside that support and W sees **one in each Fano shore and three in W**; W is independent. See the [Fano neighborhood identity](https://github.com/mxym/math/commit/1678e956f042a4fe8ccd210bef0ba7e4f192006c).

Use P_i and C_i for the two shores of cube i (C_i is not the coclique C), P=∪P_i, X={x_1,x_2,x_3}. Put B=W∩U=C∩U; B is independent and avoids X. Write a_i=|B∩P_i|, b_i^*=|B∩C_i|, a=Σa_i. Let N be the 25 common *exterior* negatives of the first triangle, N0 its 18 entries shared with the second; N is N0 plus a full Fano shore. Partition N0 into I=N0∩W and J=N0 outside W, and write K=W outside U∪I. There is no q in W in this case. Every vertex of K is a common added positive of the three 121s.

The 337 indexed i has exactly ten cube negatives V_i=C_i ∪ ((P minus P_i) minus X). Its 337-negative set loses exactly 19 points on passing to f_i. Of these, seven lie on the Fano shore, |I| lie on W outside U, and v_i=|B∩V_i|=a−a_i+b_i^* lie in U. Thus v_i=v constant, a_i−b_i^*=ℓ constant, and
```
 v=a−ℓ,    |I|=12−v,    |J|=6+v,    |K|=3−a+2ℓ .
```

**The two possible shapes of B.** The three sign-preserving cross matchings induce a two-regular graph on the twelve sites of P. Its 6+e edges avoiding X, with e the number internal to X, all meet B∩P: the two sites of each such edge are negative for the 337 of the third cube and cannot both stay negative in its independent 121. Thus 2a≥6+e. If ℓ≤0 the nonnegative size of K forces a=3, ℓ=0, e=0 and K empty. This is impossible: q misses all U, and every B-neighbor of x_i belongs to V_i (it is in C_i or is an unselected matched positive-shore point in another cube). Neither q nor x_i could meet any added positive of f_i.

If ℓ≥1, b_i^*>0 would force a_i≥2; no site of C_i avoids two points of P_i because this cube is K4,4 minus a matching. Thus B is entirely in P, a=3ℓ≤6 (an independent set in a two-regular graph on twelve points). At ℓ=1, a=3 covers all 6+e edges only if e=0 and B has no neighbor in X. At ℓ=2, a=6, so the complement of B in P is also independent and e=0; every x_i then meets two sites of B. We next rule out both cases.

**The common negative side fixes its shadow inventory.** J is negative in all three f_i and is independent. Every cube vertex outside B∪X is negative in at least one of those f_i, so no member of J can meet it. Thus J meets the cubes only in B∪X, all lying in P. By the [ordinary cube shadow](https://github.com/mxym/math/commit/8e615505ef386c1183023387f31f865aee34a131), each y∈J is either in L0 (misses every cube, Z(y)=0) or in E+ (one positive contact on each cube, Z(y)=1).

Let j=d_K(q). The common 121 positive edge gives j∈{0,1} and d_K(x_i)=1−j for each i, as neither root can contact an added positive on U. The root is Fano-visible, has ten N-neighbors in the 337 slot, and meets one of them on the Fano shore. Of its three W-neighbors, 3−j lie in I and none in B; hence precisely 6+j of its neighbors lie in J.

For y∈J put d=[y∼q], b=d_B(y), z=Z(y). Since all its positive-cube contacts are in B∪X, the genuine cube equation d_N=d+6+4t+Z−d_P+d_X, with t(y)=−1, reads d_N=d+2+z−b. Exactly one of these N-neighbors is a Fano site, and none belongs to J. The three blind contacts of y therefore give
```
 d_I(y)=1+d+z−b,     d_K(y)=2−d−z .
```
The induced edge count e(N)=22+e=22 was proved in the cube shadow note. Deleting the independent Fano shore removes exactly |J| edges (one for each visible J, none on blind I); the remaining edges run between I and J. Thus Σ_J d_I=22−|J|. Since B is in the positive cube shores and avoids X, Σ_J d_B=Σ_B d_N=a+Σ_B d_X: a B-neighbor in N cannot belong to its own coclique C. This last quantity is 3 at ℓ=1 and 12 at ℓ=2. Summing the displayed equation gives

| ℓ | size of J | J in E+ | J in L0 | size of K |
|---|---:|---:|---:|---:|
| 1 | 8 | 3−j | 5+j | 2 |
| 2 | 10 | 8−j | 2+j | 1 |

**Ruling out ℓ=1.** With c=|L0| and q∈L0 outside J, c≥6+j. But q sees 6+j members of J, at least 3+2j of them in L0. At any L0 point y the ordinary unmarked local equation is
```
 2 d_L0(y)+d_L1(y)+d_E+(y) = 4+d_L3(y).
```
Here L1 is the union of the three one-cube classes and |L3|=7−c. To see the equation directly, the E+ and E− degrees at y agree by AZ=3Z, and there are no cube contacts. For U the 24 cube sites the degree and A²1_U rows are d0+d1+d2+d3+2s=14 and 2d1+4d2+6d3+6s=48, with s the common E degrees. Elimination gives the display. Thus at q, 2 d_L0≤11−c≤5, contradiction.

**Ruling out ℓ=2.** Write K={h}. For J∩L0 the equation d_K=2−[y∼q] requires every one of these 2+j points to be a common neighbor of q,h. If j=1 the adjacent pair has just one common neighbor. Thus j=0, q∦h, and the two J∩L0 sites exhaust their common neighbors. All three x_i are neighbors of h. Among eight J∩E+, exactly four are adjacent to q (which sees six of J). The other four are adjacent to h by d_K=1−[y∼q]. Hence h sees precisely six members of J and no other N (it is blind and in C). All three of its positive cube contacts are x_1,x_2,x_3, since it meets at most one per cube. At h the genuine N row has t=0, d=0 and d_P=d_X=3; therefore 6=d_N=6+Z(h). It follows that h is balanced, meeting all three cubes on both signs: h∈L3. Yet every L3 vertex has at most two E+ neighbors, whereas h has the four just found. Indeed it misses all L2 and L3 by independence of the three 016 height-two sets, has six cube contacts, and d_L1=6−3d_E+ by the degree and A²1_U rows ([derivation](https://github.com/mxym/math/commit/60159c37d5be717ec09c9ed949fdb64734df884b)). This last contradiction completes the exchange exclusion.

**Actual all-slot prices.** On every fixed (frame sign,q,X), set k=0 in the two gate inequalities and the final finite spherical price of the [prior complete checker](https://github.com/mxym/math/commit/25855e5a5449b64ff3b59edb84ee64b0866b9bcf). Specifically replace the one line `for k in (0,1):` by `for k in (0,):` and replace the expected result table by the four rows below. All 232×64 shapes, exact projections and other hypotheses remain the same. A fresh standard-library-only run gives:

| scope | fixed X, e0 / e1 | full frame sign and q, e0 / e1 | joint |
|---|---|---|---:|
| all Q together | 77 / 5 | 548 / 84 | 620 |
| all Q together, no actual 018 | 56 / 4 | 364 / 74 | 436 |
| fixed Q | 70 / 3 | 376 / 64 | 424 |
| fixed Q, no actual 018 | 13 / 2 | 132 / 48 | 180 |

Thus over actual common-slot triangles, rank-free, T0+T1≤(14·620/6) N016 and T1≤196 N016, and 3T0+4T1 still uses the same E8+E8adj price. These figures do not bound every r8 edge and do not establish the full rank-38 target.
