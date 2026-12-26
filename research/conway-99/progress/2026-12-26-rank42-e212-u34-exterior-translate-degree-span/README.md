# An exterior degree-span test for actual station translates

Zhang, Yongxian.

Suppose we are on the selected rank-42 determinant-49, no-Fano, N333=412, E=C=212, u=34, m=1, real rank(K)=7 sector. S is the set of 35 exceptional sites, O its 64-site complement, and q_i=|N(i)∩S|. Let e=e(S)=119−r, v=−(3I−A)1_S−4j. At e=117 with no triangle in S, **every** exterior q=7 point x has all q_i≥5 in S and is adjacent to every inner degree-five site. **Every** exterior q=6 point is adjacent to every inner degree-four site. These are simultaneous statements about the very same 35 sites. At e=118 with one triangle, the only possible exception to the analogous signed-unit conclusion at an exterior six requires both inner extremes five and eight; the true exceptional column must occupy one of the extremes as specified below.

### A general test

Let d_i=(3I−A)e_i be the native charge-one station of squared norm 23. The [exterior-tail theorem](https://github.com/mxym/math/commit/e857ca4a8fd09195b099cef4b08621b3a46e94d9) gives Kv=0, v_i=q_i−7 in S or q_i−4 in O, ||v||²=23+14r, and K_i≠0 at every i in S. There is exactly one additional charge-one field s of square 23, carried at the unique site p∈S. It is signed-unit and not in ker K. All other minimum fields are the native d_i. For y∈O, the actual native involution f has Δ_{f(y)}=d_y and maps O to itself. By symmetry s_{f(y)}=Δ_{p,f(y)}=−A_{py}. In particular
```
sum_O d_i = q_i−14          for i∈S,
sum_O d_i = q_i−11          for i∈O,
sum_O s   = q_p−14,         sum_O v = 2r−4.
```
The last identity is the exact cut degree 490−2e minus 4·64. For each ordinary x put h=7+r−q_x and w=v−d_x. Then w is an integral neutral (−4)-mode in ker K, ||w||²=14h and sum_O w=r+h.

Every |w_i|≤h. Indeed w·d_i=7w_i and charge one requires squared norm at least 23 on this face (the minimum-shell classification above). More explicitly, the scalar lower congruence gives 23 for the native-translate class: ||d_i−sign(w_i)w||²=23+14(h−|w_i|); even a possible value 9 is impossible by the coordinate sum −11. At |w_i|=h the translate attains exactly 23. Thus w=±(d_i−z), where z is a native station d_j or the unique extra s. For z=s, i must belong to S since Ks≠0; the exterior sum gives |q_i−q_p|=r+h. For z=d_j, Kd_i=Kd_j (as Kd_i=7K_i and Kw=0), so i,j are both in S or both in O. Their degree difference has absolute value r+h, and moreover h=3 or 4 since a nonzero native difference has square 42 or 56.

This excludes saturation whenever the required degree differences cannot occur. It uses unweighted integer station counts on O, not a hypothetical graph automorphism extending f to S.

### 117 edges, triangle-free

All inner q are 4..7, all exterior q are 2..7. For exterior q=7, h=2, r+h=4. Native differences cannot explain square 28; the required inner difference four also cannot occur. Consequently **w is signed-unit everywhere**, not merely on the exterior. At any i∈S this gives q_i−7+A_ix≥−1, proving q_i≥5 and every degree five adjacent. For exterior q=6, h=3, r+h=5. No exterior seven can coexist with a six, by the cited exterior-tail theorem. Neither the inner 4..7 nor outer 2..6 contains a difference five, so **|w_i|≤2 everywhere**. Therefore every inner four is adjacent to every such x. In particular if there are at least two outer sixes, there can be at most two inner fours; if there are at least three inner fours, there is at most one outer six. The former is immediate from μ=2 (the sixes are nonadjacent); neither consequence assumes anything about d_p.

### 118 edges, one triangle

Here all inner q are 5..8, all exterior q are 2..6. An exterior six x has h=2 and r+h=3, so a saturation |w_i|=2 requires w=±(d_i−s), with the real p and i occupying the inner extremes 5,8. There is at most one witness i: for another j, equality with the same sign gives d_i=d_j, and equality with the opposite sign gives d_i+d_j=2s, impossible since distinct stations have squared sum 36 or 50, not 92. The two possibilities are:
* w=s−d_i, q_i=5, q_p=8, i not adjacent x. At ordinary sites y≠x the identities s_y=q_y−4+A_xy−A_iy and s_y∈{0,−1} force i adjacent to every outside five and to every outside four neighboring x. It is nonadjacent to every outside two. At most two of those outside fours can neighbor x (i and x are nonadjacent and already both neighbor them).
* w=d_i−s, q_i=8, q_p=5, i adjacent x. Here s_y=4−q_y−A_xy−A_iy at ordinary y≠x. Every outside two neighbors x by the prior theorem and must therefore neighbor i as well. Since i~x has one common neighbor, there is at most one outside two.

If neither exception can occur, w is signed-unit throughout; every inner five then neighbors x, and no inner eight neighbors x. The exceptions are only necessary forms. This does not exclude either complete edge/triangle layer or the whole N412 face.

Run `python3 -I -B verify.py` for the integer endpoint and signed-incidence checks.