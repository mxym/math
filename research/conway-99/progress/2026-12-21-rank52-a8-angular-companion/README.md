# An all-physical second-moment identity in every direction

Zhang, Yongxian

Use the [rank-52 A8 charge construction](../2026-12-21-rank52-a8-whole-charge-fricke/README.md) on the rank-38 six-family face, with all raw counts for the indicated positive charge, and oriented counts for charge zero. For a neutral vector d of squared norm 28 in the real minus-four eigenspace put
```
 Q_at(d) = sum over b in the physical raw charge-a cost-t shell of
            [ (b·d/7)^2 − (t−11a²/9)/77 ] .
```
There is no integrality condition on d for the moment identity itself. Every term is a physical shell, with no remaining native dual costs or unspecified centering factor. The sum of the following coefficient times Q_at(d) is identically zero:

| a | costs t, in order | signed coefficients in order |
|---|---|---|
| 0 | 14,16,20,22,28,30,32 | 119,−1290,−744,−246,−3,−24,−1 |
| 1 | 23,25,27,29,31 | 305,57,117,−49,−7 |
| 2 | 22,24,26,28,30,32,34,36 | −2920,39,−1636,611,188,125,−67,−11 |
| 3 | 33,35,37,39,41 | −393,468,−18,3,−21 |
| 4 | 44,46,48,50 | 379,64,−20,−23 |

For an original centered field x=b+(a/9)1, let m=||x||²=t−11a²/9; on a lattice pair let u be the squared norm of its A8 coordinate. Write
```
 H = (x·d/7)^2 − m/77,       J=(u−m/6) H.
```
The d-linear functional has squared length 4/7, hence H is harmonic in the 44-dimensional E. Since Δ_A8(uH)=16H and Δ_E(mH)=96H, J is harmonic in the 52-dimensional sum. Each H or J is even. Thus the two opposite charge-a cosets contribute twice the positive charge count for a>0, and charge-zero signs are already included exactly once. For dual rows use y in 7L*, the **unscaled** native pair: the homogeneity factors are 7^−1 and 7^−2 respectively.

In the normalized rank-52 recurrences of the preceding note, take the J row at i=16 (weight 30, reverse index 4), and add respectively −196/3, 22/3, 8/3 times the H rows at i=14,15,16 (weight 28, reverse indices 4,3,2). In these dual ranges only native-neutral fields occur, with u=0. The C056,C042,C028 coefficients of H cancel successively, and the zero vector contributes nothing. Multiply the result by 3/8. This gives every entry above, including its sign. In particular this is an identity of trace-free symmetric operators, rather than just a scalar equation: by homogeneity/polarization it holds in every direction. A full comparison of its span against any separate station-statistic atlas is not claimed. As a formal shell-statistic row it is not a linear combination of the earlier native-028 positive angular budget and scalar rows: it contains genuine pointwise charge-1 cost-31 and charge-2 cost-36 quadratic observations not present in those rows.

**A real 016–127 connection, beyond just naming shell variables.** Now d must be physical, neutral and native with d²=28. Since d is in 7K′* and d·D_i/7=d(i) is integral, all signed products (b·d)/7 on all nine physical charge cosets are integers. For an oriented genuine norm-16 field f let b_f=A1_{f+}−3·1_{f−}−1. The [global oriented injection](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127) shows that these are actual, pairwise different unit 127s. Moreover b_{−f}=b_f+f. For each 016 line with |f·d|=7 there is exactly one orientation giving +7, and the two associated 127 angular levels differ by one. They both lie in [−2,2], since translation by ±d of a 127 at absolute product at least 21 would give charge-one cost at most 27+28−42=13, strictly below 21. Exactly one of the two 127s therefore has |b·d|=7. Pairs from different 016 lines are disjoint by the injection. Thus X(8,1) is at most the number of actual unit positive-charge 127s at absolute product 7 with this d, itself at most the corresponding raw count. For each 016 line with product of magnitude 14 the two 127 levels differ by two, with sum of squares at least two instead of at least one. Hence the stronger simultaneous inequality on *uncentered* squared products is
```
 sum_{all positive-charge raw127 b} (b·d/7)^2 ≥ X(8,1) + 2 X(8,2).
```
It is physical and rank-free, and does not by itself force a 337 switch. In the Q-row itself the centering subtraction must not be dropped when this inequality is used.

Run `python3 verify.py` with the standard library only. It derives each of the three cancellation multipliers rather than inputting them, checks every remaining shell and denominator with rational arithmetic, and tests every visible two-cusp row on an independently enumerated rank-52 control with a genuine norm-28 mark (3,1) in an unglued binary determinant-seven plane. The angular functional there is p+q; the control includes its whole lower spectrum and is not assumed to have the Conway missing shells.
