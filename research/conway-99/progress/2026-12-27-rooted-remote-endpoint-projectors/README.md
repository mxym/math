# Exact rooted compression to the remote endpoint pairs

Zhang, Yongxian.

In an SRG(99,14,1,2), fix p. Its fourteen neighbors U form seven matched pairs, with involution matrix M. Each of the 84 other vertices is indexed bijectively by its unordered pair of endpoints in U: the ends are not mates; conversely each pair of nonmate ends has precisely p and one other common vertex. For a set S of these remote vertices let K denote its 14 by |S| endpoint incidence, B its induced adjacency, J the all-ones matrix of appropriate size. Consider Y={p}∪U∪S and X=Y∖C, where C is any subset of the fourteen ends (possibly empty). Write k_i for row i of K. Define
```
G = 60 I + 15 B - 4 K^t K + K^t M K - 2 J,
H = 24 I -  8 B - 3 K^t K - K^t M K + 2 J.
L_i^- = 1 + 4k_i - k_{mate(i)},   L_i^+ = -1 + 3k_i + k_{mate(i)}.
```
The dimensions of the true global −4 and +3 eigenspaces supported on X are **exactly**
```
 |S| - rank_R [G ; (L_i^-)_{i in C}],     |S| - rank_R [H ; (L_i^+)_{i in C}].
```
The extra rows enforce the actual missing local stations, not merely an ordinary spectrum of Y. This includes all single-anchor E212 sectors with |S|=21+t and C the t ordinary p-neighbors. It is a necessary rank test on physical (K,B), not an assertion that any candidates realize the resulting graph or that a new physical case has been fully excluded.

**Elimination.** Write the remote values as v, zero on all remaining remote nodes. For eigenvalue −4 the p and U equations give x_p=(sum v)/3 and x_i=−L_i^-v/15. For +3 they give x_p=−(sum v)/4 and x_i=L_i^+v/8. These follow by solving the seven matching pairs and summing; no eigenvector supported only on N[p] is lost. In both cases all coordinates sum to zero. The remaining equations on S are Gv=0 and Hv=0 respectively. Conversely these equations really extend by zero: for the full adjacency A, (A+4I)^2=28I+7A+2J and (A−3I)^2=21I−7A+2J. The induced equations yield x^tAx=λ||x||², so the full defect has squared norm zero in each case. Vanishing on C is then just the stated stacked row constraint.

**Exact ambient projections.** Let the full remote adjacency be T. The endpoint identities are KK^t=11I−M+J, TK^t=2J−K^t(I+M), and T²+T=12I+2J−K^tK. Both full-size G and H vanish on col(K^t) by substitution. On that 14-space the spectrum of T is 12 (once), 0 (seven mate differences), −2 (six centered mate sums). On ker K its modes are 3 and −4 by the quadratic, with multiplicities 40,30 from trace zero. Thus on the 84 remotes, G=105 P_3 and H=56 P_{−4} for the two residual orthogonal projectors. The displayed small matrices are principal sections of these genuine projectors. In particular G,H are positive semidefinite, their upper eigenvalue endpoints are 105,56, and the full sum G/105+H/56 is the projector onto ker K.

**A directly usable integer cost.** Put l=|S|, b=e(S), ξ_i=# selected remotes on i, and B2=sum ξ_i². If G plus all missing rows has rank ≤d=l−k>0, then
```
 ceil(2500 l²/d) ≤ tr(G²)
   ≤ 2498 l + 330 b + 8 binom(l,2) + 35 B2 − 3 P2,
 P2 = sum over the seven mate-pairs (ξ_i+ξ_mate(i))².
```
Indeed tr G=50l. For distinct remote symbols e,f write t for common ends (0 or 1) and j for incidences to mate ends (0,1,2). The off-diagonal entry is 15 B_ef−2−4t+j. Its constant part squared is 4+32t−3j+2[j=2]−8tj. Over all unordered pairs sum t=(B2−2l)/2, sum j=(P2−B2)/2, and the number with j=2 is at most l/2 (the all-mate partner is unique). On remote edges sum j≤l: for either end i of e, exactly one full remote neighbor of e contains mate(i), by TK^t. Dropping the nonpositive overlap-edge and tj terms gives the inequality. Exact ranges from the previous signed-spectral work can be intersected with this cost; by itself the coarse cost did not eliminate the remaining fixed-singleton rank-six macro intervals.

The missing rows can price much more than this trace bound. For any row combination w of their span, put a=||w||². The rank of G+z w^t w is ≤d for every real z. Applying (tr M)²≤d tr(M²) to all z and taking the quadratic discriminant gives
```
 (a tr G − d wGw^t)² ≤ (d−1) a² (d tr(G²) − (tr G)²).
```
No float or eigenvalue fitting is used. Run `python3 -I -B verify.py` for the finite exact arithmetic checks of the paired projector identities, rational solves and pair-cost formula.