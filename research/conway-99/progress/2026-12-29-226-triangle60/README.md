# The sixty actual binary bits behind the one-cap triangle projector

Zhang, Yongxian

Use the [physical 39-site triangle decomposition](https://github.com/mxym/math/commit/593a645dac239788f167b5df69b8fb3149ff93cd) in an actual SRG(99,14,1,2), in any rank and with any support. Fix the ordered zero/positive triangle flags (z,p), with negative mate d, for a family of c1 genuine 226s. There are three wings A,B,C of twelve, their cubic graph Γ, and sixty other vertices. Let t denote the number of connected components of Γ, and L=3I−Γ. The three selected positive/negative wing means and the actual P3-cap signs are those in the cited proof.

Index the sixty true far sites by v. Form their 36×60 incidence Y in the wings: y_v is a column of exactly two tips in each wing. The unordered pair on *any* wing labels the far site bijectively among that wing's sixty nonmate pairs. Thus these are three labellings of the same set, not three independently generated far populations. Let u_v=y_v−(1/6)1, a 36-vector. Write V for the space of wing vectors whose sum on each of the three wings is zero. Every u_v is orthogonal to ker L by the component incidence formula (exactly d_K/2 neighbors in each component K with d_K tips per wing).

**Far Gram and binary projections.** Projecting the wing-wing block of Adj²=12I−Adj+2J to V gives
~~~
 YYᵀ → 12I−Γ−Γ² = L(4I+Γ) on V .
~~~
The pole-wing block products vanish on V, and Γ preserves it. More explicitly the matrix of centered columns Σu_v u_vᵀ equals that operator on V and zero on V-perp: the column centering is exactly the projection onto V.

For each mother i let x_i be its wing values minus their three means, as before. Its remaining sixty coordinates are −g_i(v), where g_i is a **binary weight-ten indicator**. Indeed of the 24 negatives, one is a pole and thirteen are on the wings (5+7+1). The wing equation, using the pole signs and the three means, is
~~~
 Y(g_i−1/6) = (4I+Γ)x_i .
~~~
In detail Yg_i on one wing equals 4+4b_i+Γb_i+its pole sign. Every wing has total incidence 20 with the ten negatives, by the two-label rule, and the centered part gives the equation above. The orthogonal projection of g_i onto the span of the constant and the centered incidence rows is therefore, at v,
~~~
 a_iv = 1/6 + u_vᵀ L^+ x_i .
~~~
The centered Gram calculation verifies the normal equations; L^+ is zero on each component constant. Only the actual set of sixty columns is used. If different fields are present, apply the same projection to every one of them. Let R be the previous exact residual Gram, R_ij=101/6−s_ij−7x_iᵀL^+x_j. Then
~~~
 Σ_v (g_i(v)−a_iv)(g_j(v)−a_jv) = R_ij ,
 Σ_(v:g_i(v)=1) a_iv = 10−R_ii .
~~~
Indeed the far residual is the negative of the centered field residual remaining after the 39 station projections, extended by zeros on the deck. Alternatively its Gram follows directly: the far projected product is 5/3+7x_iᵀL^+x_j−x_iᵀx_j using YYᵀ; the far product equals the total 26−s_ij minus the two pole contributions and the raw wing product. In particular the displayed scalar equality is the least-squares identity g_i·a_i=||a_i||², not a relaxation.

**The pointwise remaining projection.** Let E denote real −4 projection on all 99 sites; K=63E=27I+J−9Adj. In its range remove the span of the 39 projected station vectors. The remaining space U has dimension 7+t and is supported on the sixty far coordinates, since a −4 vector orthogonal to E e_j has coordinate zero at j. Its projection diagonal at a far profile y is exactly
~~~
 d_y = ||proj_U e_v||² = 37/84 − uᵀL^+u/7 ,
 Σ_v d_y = 7+t .
~~~
In fact K_vv=28. The pole coordinates of K_(deck,v) are (1,1,1), so their Schur contribution is 1/4 via (36I−8J)^−1. The wing contrast entries of the same column are −9u, with Gram 9L there. Subtract (1/4+9uᵀL^+u) and divide by 63. Summing gives the projection trace. As an independent trace check, dim V=33 and tr(Γ|V)=−3; hence Σ_v u_vᵀL^+u_v=129−7(t−1)=136−7t, giving the same sum.

At a site with proposed signed occupancy bits η_i=g_i(v), set h_i=η_i−a_iv. The *same actual* projection applies to all fields, giving the real positive-semidefinite Gram
~~~
 [R  h]     rank ≤ 7+t .
 [hᵀ d_y]
~~~
The unscaled columns here are the projected far binary vectors and proj_U e_v, not independent choices of residual sign. Thus 0≤d_y≤1, h lies in range R, and hᵀR^+h≤d_y. If rank R=7+t, equality is mandatory at **every** one of the sixty labels. At any one mother |η_i−a_iv|²≤R_ii d_y. For any real positive-semidefinite W, every admissible far table also satisfies Σ_v min_h hᵀWh≤tr(WR), minimizing only over the permitted occupancy vectors at that profile. Distinct sites' bits are not freely interchangeable: each i has weight ten, the same sixty columns meet all three pair-label bijections, and their complete pair incidences are fixed by Adj².

There is a simple exact geometric filter on each profile's bit list. The six wing neighbors induce a matching and isolated sites since every vertex neighborhood is a union of seven edges. If g_i(v)=1, the only possible positive neighbor of the far site is the second positive q_i (the pole p is not adjacent). A negative 226 site has equal positive and negative degrees. Consequently a far negative seeing no q_i cannot touch **any** negative wing tip; a far negative seeing q_i can touch **at most one**. This is only necessary; it does not discard restrictions on other far neighbors. Also exactly five of a mother's ten far negatives see q_i: its eight negative neighbors include q_i's negative A mate, B_(q_i),C_(q_i) in the wing deck, and the other five lie in the far set.

In particular, for any rational threshold l,
~~~
 Σ_v max(0,a_iv−l)·[profile permits η_i=1] ≥ 10−R_ii−10l .
~~~
This follows by summing only on the ten true negatives on the left before bounding by positive parts. This is a per-mother linear price on *actual* simultaneous far profiles (once near states are fixed); it does not alone exclude twelve occupied slots. There is no assumption of no true 123 or of spectral rank 38.

Run `python3 -IB verify.py`. It independently constructs two 39-site templates with connected and two-component fringes, checks exact rational Schur and binary-prediction formulae on their entire collections of locally admissible far labels, including both signs at an example near profile. These are arithmetic templates, not claimed 99-vertex completions. The theorem itself above is independent of the examples.
