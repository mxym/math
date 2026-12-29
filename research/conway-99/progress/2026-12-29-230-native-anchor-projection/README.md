# Projecting away one actual maximum coclique cuts the odd-height five-splitting frame

Zhang, Yongxian.

In the second-entrance four-family case (026,337,125,230 at rank 38), fix a fivefold marked sum and any original-native Hoffman coclique C. Use the [height classification and three surviving populations](https://github.com/mxym/math/commit/6ffbb8fea15e4d6360b595adedca6cffc88e39c6). **When its sum has height w=9, C contains nine odd vertices (none with the central word), four positive private sites, and zero or one point of the common positive triple.** In particular for population 1, every original-native C must have height 2 or 16; this does not exclude that population altogether. The balanced special case of the projection below was used for genuine 026 in [the prior Hoffman/support proof](https://github.com/mxym/math/commit/bba04dc2370dd8ecef9ac4f74880f7aa26d0942c).

**Universal integral residual for a native anchor.** Write q for charge, s(f)=Σ_C f(v), and U=1−1_C. Put d_i=(3I−A)e_i and D_x=Σ x_i d_i. With x_i=f_i on C and zero off C, define
```
ℒ(f) = 3f − D_x − ((s(f)−3q_f)/7) U.
```
At a native C the coefficient is an integer by the height congruence. The field U has charge −7, as the all-ones field has charge −9 and −1_C has charge two. Thus ℒ(f) is integral, neutral, and vanishes on C. If v is external with four-point block B=N(v)∩C, its actual coordinate is
```
ℒ(f)_v = 3f_v + Σ_{u∈B} f_u − (s(f)−3q_f)/7.
```
Consequently its Gram pairing is positive semidefinite. Precisely, for any two actual fields f,g,
```
Q(f,g) = 9 f·g − 21 Σ_C f_i g_i
       + (3/7)(s(f)s(g) − 3q_f s(g) − 3q_g s(f) − 33q_f q_g).
```
To check this, let R=3f−D_x: it already vanishes on C, has charge 3q_f−s(f), and R·U=11(s(f)−3q_f). Since U²=77, centering the residual subtracts (11/7)(s(f)−3q_f)(s(g)−3q_g) from R_f·R_g. Expand the latter with d_i·d_j=21δ_ij+2 on the independent set C and f·d_i=7f_i+2q_f. This proves the displayed formula without any existence assumption about a block system. For real fields it is simply a positive Gram calculation; the native congruence gives the extra integrality.

**Two-dimensional obstruction at height nine.** Orient all five δ_i so s(δ_i)=7; set S=Σδ_i. Then S²=220, z²=76, z·S=0, s(z)=−9, s(S)=35. The radius-one description gives only the following three types, where o is the odd count, a₀ the central-word count in C, and p the total of its private sites.

|o|a₀|p|Σ_C S²|Σ_C zS|Q(S,S)|Q(z,S)|Q(z,z)|
|---:|---:|---:|---:|---:|---:|---:|---:|:---|
|7|2|5|115|−25|90|210|354−168t|
|9|0|4|97|−27|468|252|396−168t|
|9|1|3|109|−29|216|294|396−168t|

Indeed S is 5 at the central word, 3 at every occupied arm, 2 at each selected private, and zero at all other anchor vertices. Write t=|T∩C|; Σ_C z²=4t+4b+o, b=(9+2t−o)/2. The earlier elementary height bound gives t=0,1,2. The first row already has determinant ≤354·90−210²=−12,240. The last has determinant ≤396·216−294²=−900. The middle row at t=2 has determinant 60·468−252²=−35,424. Covariance therefore leaves exactly the stated necessary types. The first sign population admits no nine-odd radius-one mask, and could not take height 23 either.

Run `python3 -IB verify.py` for the exact table, all 3×3 determinants, and a check directly from the 99-site norms and anchor counts. No assertion is made that a remaining type extends to a graph.
