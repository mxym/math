# Four-high Y4: a two-unit neighborhood defect

Zhang, Yongxian

Work on the same conditional face and with the sets defined in [four-high native 339 injection](https://github.com/mxym/math/commit/3be66094), with K=4. Write I={p} ∪ S_1 ∪ ... ∪ S_4, where S_i is the three-point set missed by C_i. For the 62 intermediate X sites record their memberships in the four C's: X_0 (none; size 20), X_i (only C_i; nine per group) and X_ij (two specified memberships; one for each of six pairs). The exterior O has 24 sites and belongs to none of the four C's. I is independent.

Put d(v)=|N(v)∩I|. The field f=1_I−1_O of charge one gives Af=−4f−2, hence on I there are exactly six O-neighbors and eight X-neighbors. For p all eight X-neighbors lie in X_0 by independence of the four C's. For v∈S_i only X_0 or X_i are possible among its X-neighbors. It has exactly four neighbors in C_i, all in X_i. It therefore sees four X_0 as well. The X_ij points have no neighbors in I. Double-counting gives:

|cell|size|sum d|convex minimum of sum binom(d,2)|
|---|---:|---:|---:|
|O|24|78|90|
|X_0|20|56|52|
|each X_i|9|12|3|

All distinct I pairs have exactly two common neighbors, so the actual sum is 2 binom(13,2)=156, versus 90+52+4·3=154. More exactly, with b=3 on O, 2 on X_0, 1 on X_i, summing (d−b)(d−b−1)/2 gives 2. This nonnegative integer equals zero precisely at d=b,b+1; distinct exceptional sites each contribute one (at d=b−1 or b+2), since the next possible contribution is three. Thus there are **exactly two exceptional sites**. In particular e(O)=15 by d_O(v)=d(v)−2 on O, with O-degrees 1/2 except possible 0/3. A degree zero or three uses one of the two exceptions.

### A marked native 339 refines the exceptions

Let a(v) count membership in the four C's; put D=3I_99−A and
\[
s=3{\mathbf{1}}-2a+D{\mathbf{1}}_I+D e_p .
\]
This has charge 3: the constant 3 vector contributes −27, −2a contributes 16, D1_I contributes 13, and D e_p contributes one. At p its value is 1; on the other I sites it is zero, on each X_ij it is −1; on X_i it is 1−d. On X_0 and O it is 3−d−[v∼p]. Norm 39 can be checked with D²=7D+2J: with b_0=3·1−2a+D1_I, ||b_0||²=36, b_0(p)=−2, and b_0·D e_p=7(−2)+2·2=−10, whence ||s||²=36−20+23=39. To check the first norm directly: ||a||²=4·22+2·6·8=184, D1_I has norm 21·13+2·13²=611, 1·a=88, 1·D1_I=−143, a·D1_I=7·40−4·4·13=72. Thus 891+736+611−1056−858−288=36.

Consequently Σ s(v)(s(v)+1)=39−33=6. Because s(p)=1, no +2 or entries ≤−3 are possible. If s has a −2, then As=−4s−6 requires neighbor sum two there. The defect budget permits at most two positive sites if there is a −2; there must be exactly two positive sites and exactly one −2, adjacent to both, in particular to p. All far sites therefore have s≥−1. It follows that:

* No O site has d=5 (if far, s=−2; if near, s=−3).
* No X_i site has d=3 (all X_i are far from p).
* If an X_0 site has d=1, it must be near p (otherwise s=2).
* Among near O points with d=4 and near X_0 points with d=4 combined, at most one exists (each has s=−2).

These statements constrain the physical K=4 case. They do not exclude K=4 or all Y4.