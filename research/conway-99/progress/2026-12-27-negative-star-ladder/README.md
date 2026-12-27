# With a negative center, the closed-star support thresholds are 38, 40 and 42

Zhang, Yongxian.

In any SRG(99,14,1,2), let Y contain N[p] and support a charge-one signed-unit field s of squared norm 23, with six independent positive sites. If **s_p=−1**, then six, seven, or eight independent real −4 directions on Y force respectively
```
     dim≥6: |Y|≥38;     dim≥7: |Y|≥40;     dim≥8: |Y|≥42.
```
Each assertion is unconditional. These are one-site improvements specific to the negative center, not claims at every center. For arbitrary sign the corresponding established lower bounds are [37](https://github.com/mxym/math/commit/2c5ac1b856da18aaff2273a5cc8eb2b5f8d2d327), [39](https://github.com/mxym/math/commit/6c79fc5970f6da243663756f24ba915208c9873a), and [41](https://github.com/mxym/math/commit/130cafd29e46dd4aa4cafa97d8a4dd77ca56038a).

Pad to n=37,39,41 with k=6,7,8 respectively. In each instance use the same affine field q=(A−3I)1_Y−4·1 of charge 36−n, and d_p=(3I−A)e_p. Its signed products q·d_p=q·s=49−2(n−36) are known because both marked columns are supported. The integer-translate test of the [full closed-star model](https://github.com/mxym/math/commit/6c79fc5970f6da243663756f24ba915208c9873a), now fixing a=−1, gives e(Y)≤109,123,135 respectively. The nonneutral d_p contributes the extra dimension in the +3 complement in both spectral and length-four walk tests. Every edge below its cap and every T≥7 up to the coarse outward-rational spectral cap is covered. For each remaining (e,T) regenerate the permitted interval for degree-square sum and check the complete rooted 99-station signed degree system. No field uniqueness, involution, modular rank, or absent palette shell enters. All necessary graph and arithmetic rows are unchanged from the full closed-star model at its specified n.

The resulting exact systems are:
```
 n, k     edge cap    spectral pairs   rooted columns     minimum strict integer cost
 37,6       109              19              2238                        14
 39,7       123              15              1760                         3
 41,8       135               6               647                         3
```
All 40 prices have nonpositive dot product at every allowed column, correctly signed inequality multipliers and strictly positive integer right side. The included standard-library checker reproduces the entire windows.

**Selected E212 consequences.** On the single-anchor face let X be the 36 exceptional sites, C=N(p)∖X, F=f(C) the outside negatives of s=Δ_p, and Y=X∪C∪F. At r6,t=1 the [38-site theorem](https://github.com/mxym/math/commit/6c79fc5970f6da243663756f24ba915208c9873a) already proves F=C. Thus |Y|=37 and s is supported there: the first threshold excludes s_p=−1. The fixed case with s_p=0 or +1 is not excluded. At r6,t=2,s_p=−1, if F≠C then s−d_p supplies a seventh independent direction on Y, so |C∪F|≥4: the two distinct ordinary pairs must be disjoint. At r7 and a negative center, the same argument with eight directions gives |C∪F|≥6 whenever C≠F.

In fact the same application works at **every negative site x∈X**, not only p: replace C by N(x)∖X, keep the same F, and use the native d_x. Different ordinary footprints produce the extra independent neutral field because their difference is visibly nonzero outside X.

Run `python3 -I -B verify.py CLOSEDSTAR38_DIR SIXMODE_DIR`, with the same two upstream directories as the eight-mode closed-star proof. No optimizer is used for replay.
