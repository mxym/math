# Eight minus-four directions with a closed star and signed 123 require at least 41 sites

Zhang, Yongxian.

In any SRG(99,14,1,2), suppose Y contains an entire closed neighborhood N[p] and supports a signed-unit charge-one field s with six independent positive sites and seventeen negative sites. If Y also supports eight independent real −4 modes, its size is **at least 41**. This extends the [seven-mode ≥39 result](https://github.com/mxym/math/commit/6c79fc5970f6da243663756f24ba915208c9873a) to one more mode; the last contradiction is an elementary degree count, not an LP.

Pad to n=40. As in that theorem, d_p, supported on Y and of nonzero charge, increases the complementary +3 dimension from 54−40+8 to 23. For m=n−36=4 use q=(A−3I)1_Y−4·1 of charge −m. With a=s_p, both q·s and q·d_p are 49−2m, q_p=7 and ||q||²=2n²−67n+1584−14e_Y. For every integer z=q+B s+C d_p+j·1 in the same finite translation box, ||z||²≥z_p²+|Σz−z_p|. This gives edge caps 128,134,137 according as a=−1,0,1. At least seven triangles meet p. The exact two-sided graph spectrum and degree-walk inequalities with eight genuine −4 directions and 23 complementary +3 directions leave a single possibility: a=1, e(Y)=137, T(Y)=7, and Σ_Y d_Y²=2012. No palette has been used.

Let H=Y∖{p}, U=N(p) and R=Y∖N[p]. The 99−n exterior vertices have exactly two common neighbors with p, both in U. Consequently Σ_(x∈U) d_H(x)=14·13−2(99−n), and hence Σ_(x∈R) d_H(x)=2(e(Y)−14)−(14·13−2(99−n))=2e(Y)−2n−12. Each R vertex has H-degree ≤7 plus its number of H-triangles, by the local matching. Therefore
```
 2e(Y)−2n−12 ≤ 7(n−15)+3(T(Y)−7).
```
At the only surviving tuple this demands 182≤175. Contradiction.

**Selected E212 application.** In the true single-anchor seven-mode sector let X be the 36 exceptional sites, C=N(p)∖X and F=f(C) the ordinary negatives of s. If C≠F, take Y=X∪C∪F. This set contains N[p] and supports s. Since the neutral s−d_p is nonzero on the symmetric difference C△F, it contributes an eighth direction independent of the seven supported on X. Hence |C∪F|≥5. In particular at t=3, distinct ordinary triples C,F can intersect in at most one site. This does not address equal triples or exclude the whole t=3 branch.

Reproduce with `python3 -I -B verify.py CLOSEDSTAR38_DIR SIXMODE_DIR` where the first is the published seven-mode package linked above and the second is `2026-12-26-all-minus4-six-at-least33`. The standard-library proof uses exact arithmetic.
