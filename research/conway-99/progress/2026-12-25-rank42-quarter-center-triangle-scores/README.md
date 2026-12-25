# The quarter-coverage field and the actual triangle frame

Zhang, Yongxian

This is a necessary-condition theorem, not an exclusion of the rank or of the 412 endpoint. Throughout use the rank-42 determinant-49 face with selected support in {026,228,230}, its previously proved raw absences, and the separate assumptions G335=G444=0. Write N=G333=412. A mark is an actual equitable 33-set T, so A1_T=6·1−4·1_T for the adjacency matrix of SRG(99,14,1,2). Part 1 holds for **both** minimum stocks (M,S)=(0,1),(1,0). The remainder assumes (M,S)=(1,0), and C is its unique true Hoffman coclique of size 22. The graph is not assumed to exist.

## 1. The quarter-center cannot be a binary 33-set

Write n_p for the number of T containing p. The [fourfold station theorem](https://github.com/mxym/math/commit/70c553e406f1aab7019c9c1766b3397bea71b05c) proves that n_p is divisible by four at **every** p. The actual integral station field
```
 f=34·1−n/4,      sum(f)=−33,      Af=−4f−6·1
```
has squared norm **39 modulo 14**, and at least 39. In particular an arrangement giving coverage 136 or 140 at every point is impossible.

Here are the details of the congruence. Use the [eight actual signed sectors](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb). When the two indicated higher stocks are zero, the counts are constant on the two orbits of the order-four plane rotation, each containing an antipodal pair together with its quarter-turn. Equivalently the one-dimensional signed deviation changes sign under an eighth turn and is fixed after a half turn (this is the direction in the source verifier). Thus each residue c and −c have the same count and Σ_T c_T=0 in F7². By the [distance/sector identity](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd), |T∩U| ≡ 4+3c_T·c_U modulo 7; this holds also for T=U, because c_T²=5 and 33≡4+3·5. Summing **all ordered pairs including the diagonal** gives Σ_p n_p² ≡4N². Now
```
 ||f||² =99·34²−17·33N + (Σ_p n_p²)/16 ≡4 (mod 7).
```
Its parity is the parity of Σf, odd, while Σf²≥−Σf=33. This proves the stated progression 39,53,67,… without assuming the new integral field lies in a particular extension of a Euclidean lattice.

In the unique-C case put J=# {T : |T∩C|=12}; all other intersections are five. Then Σ_C f=233−7J/4. If ||f||²=39, one has Σ f(f+1)=6: at most three positive units' worth of positive mass, and the sum on 22 coordinates is at least −25 (the total excess of magnitudes beyond one on the negative coordinates is at most three, attained arithmetically with three entries −2). Thus −25≤233−7J/4≤3. The [known divisibility](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-24-rank42-sole-hoffman-412) leaves only J=132,136,140,144. If f is the station sum D_F for a true triangle F, J is specifically 140−4|C∩F|. If f=d_x−1_C for x∈C, J=144 (Σ_C f=−19).

## 2. A reflection changes high and low according to its actual triangle

Write D_F=Σ_{v∈F}(3e_v−1_{N(v)}) for a graph triangle F; its values are +1 on F, −1 on the 36 immediate exterior neighbors L, zero on the 60 remote points R. For T containing F, the [triangle reflection](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-24-rank42-333-triangle-reflection) is a genuine distinct mark T', with
```
 1_T+1_T' = 1+D_F = 2·1_F+1_R.
```
Put u=|C∩F|=0 or 1. Each vertex outside C has four neighbors in C, and every point in L sees precisely one point of F. Of the 4(3−u) incidences from F to C, 2u stay inside F. Therefore |C∩L|=12−6u, |C∩R|=10+5u, and the two C overlaps sum to 10+7u. Call overlaps 5 and 12 **low and high**, respectively. At a triangle disjoint from C, every reflection is low↔low. At a triangle meeting C, every reflection is high↔low, with equal numbers of the two through that triangle. In particular no high mark contains a triangle disjoint from C.

There is a useful physical implication for every true double fiber of the [22-dimensional projection](https://github.com/mxym/math/commit/2b9842535483ab258c0b82d396d3ba8e3baf09fe). Its two marks are high and intersect in 19 points D. They cannot share any triangle F: reflecting both in F would give two distinct low marks with the same projection, since their differences merely reverse; low fibers are singletons. At overlap 19 the [common-cycle theorem](https://github.com/mxym/math/commit/84ae95df1f2434d7fe2a0ece84136174943a9ad2) permits only common triangles and forbids common paths on ten or more vertices. As the marks themselves are disjoint unions of cycles, the graph induced on D is a **linear forest with components of at most nine vertices**.

In a double fiber write T=P∪D, T'=Q∪D with |P|=|Q|=14 and each shore inducing e edges. The 33 edges of T comprise e on P, 28−2e between P and D, hence 5+e on D; there are 14−e forest components. Every triangle component in either mark uses an edge internal to P, Q, or D. No actual edge can be used twice because each graph edge has exactly one triangle and no triangle is shared. Consequently
```
 τ(T)+τ(T') ≤ (5+e)+2e = 5+3e.
```
In particular for independent shores the two high marks together have at most five triangle components.

## 3. An integral tight frame for all 231 physical triangles

We use the triangle portion of the [previously established 308-direction Hoffman frame](https://github.com/mxym/math/commit/2e89b77bed9ef0f02262ee49d9d0bbd517bb3a2a), including its no-repetitions-up-to-sign theorem. The new use here is its exact 412-stock quarter-center and reflection-score identities, not the existence of the frame. Let O be the 77 exterior points, B the 22×77 C-to-O incidence, K exterior adjacency, and W the 22-dimensional neutral −4 space vanishing on C. Extend vectors on W by zero on C; let P denote orthogonal projection. The [known exterior projector](https://github.com/mxym/math/commit/b56040dc051a2decbd07f7be84c9ea39f953eb56) is 21 P=9I−3K−BᵀB+J on O. For each triangle F set w_F=P1_{F∩O}; the cited frame theorem proves these are distinct up to sign.

All have squared norm **2/7**. Indeed if u=1 its two exterior points are adjacent and their four-blocks share exactly their unique common neighbor, the anchor in C. Thus ||B1_{F∩O}||²=10. If u=0 the three blocks are pairwise disjoint (each edge's unique common neighbor is already the third exterior point), giving 12. Substituting exterior size 2 or 3 and ordered internal edge counts 2 or 6 in the projector yields 21||w_F||²=6 in both cases.

Every vertex lies on seven triangles and every edge on one. The 99×231 triangle incidence matrix Z therefore satisfies ZZᵀ=7I+A. Consequently Σ_F w_F=0 and Σ_F w_F w_Fᵀ=3I_W. Its integral Gram matrix G_{EF}=21⟨w_E,w_F⟩ has diagonal 6, rank 22, and **G²=63G**. Explicitly, if b_F=B1_{F∩O} and s_F=|F∩O|, then
```
 G_{EF}=9|(E∩F)∩O| −3·1_{E∩O}ᵀ K1_{F∩O} − b_E·b_F + s_E s_F.
```
For any individual mark T let S=C∩T and k=(|S|−12)/7 equal 0 for high and −1 for low. Its integer triangular score vector is
```
 b_F(T)=3 |F∩O∩T| + Σ_{y∈F∩O}|N(y)∩S| −(3+k)s_F
       =3⟨w_F,1_{T∩O}⟩.
```
The equality is the known exterior projection formula for the literal 333. The exact energy Σ_F b_F(T)² is **216 high and 342 low**: tightness multiplies ||P1_{T∩O}||²=8 or 38/3 by 27. This score determines the exterior projection completely since the frame spans W. The switch along a triangle F has the graph-wide identity
```
 b_E(T)+b_E(T')=G_{EF}      for every triangle E.
```
Indeed P D_F=7 w_F by symmetry of 3I−A and its action by 7 on W. In particular the score on a contained triangle is 2 for a high, 4 for a low through a C point, 3 for a low through an all-exterior triangle. (Every exterior point internal to such a triangle has both its T-neighbors already there.)

Finally the total score vector of the 412 marks satisfies Σ_T b_E(T)=−12⟨w_E,f⟩. If f=D_F this is exactly **−4G_{EF} at each of the 231 triangles**, with sum of squares 6048. If f=d_x−1_C for a point x∈C it is zero at each triangle. These conditional signatures and the forest obstruction can be enforced simultaneously; they do not establish the existence or impossibility of an endpoint.

Run `python3 -I -B verify.py` (standard library). The checker verifies modular arithmetic, sector pairing, the incidence/trace, degree and energy arithmetic and the two endpoint signatures. The conditional graph arguments above are analytic, not finite sampling of putative 99-graphs.

