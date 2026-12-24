# The entire 48-host face is impossible in the selected no-Fano rank-42 palette

Zhang, Yongxian

**Theorem.** Work on the selected rank-42 no-Fano terminal palette `{026−,125+,230+}`, in the determinant-49 extension used by the [all-inventory ledger](https://github.com/mxym/math/commit/70c0343d99b6a8e58b1194e9c23911ccdc17c4bc). Suppose that its native 222 stock is exactly 48 distinct Hoffman 22-cocliques. This is impossible, for **any** allowed 335 or 444 inventory, including the total-335 inventories 0, 4 and 8. There is no assumed quartet, short-field shape, distinguished host, or symmetry of the graph. The assertion is not about every rank-42 palette or every hypothetical Conway graph.

### 1. Count the same physical pairs from above

Let T count **unordered pairs of distinct native 22-cocliques meeting in eight vertices**. The other pairs meet in one. The [every-host high-degree theorem, first sentence](https://github.com/mxym/math/commit/4bd99283b1435211be021bfb77169379592b7d69) applies on this selected face: rank 42, no Fano, no 018/020/024, exactly 48 actual native hosts. For any of the 48 choices of the distinguished host, at most 34 others meet it in eight. The subsequent four-high-clique corollary in that theorem is **not** an assumption of the degree bound. Summing the degrees gives `T ≤ 48·34/2 = 816`. This T is not the number of incidences between 444s and 22-cocliques.

### 2. Count these pairs from below without a phase split

Use the notation in the all-inventory ledger. W counts raw native 123s, F=W−99 excludes the 99 vertex fields, Y is the 335 population divided by eight and t is the ordinary phase-averaged 444 stock. All are in the same normalizations as the ledger (in particular Y,t are not presumed to be integers). Positivity of the 333 and 450 stocks gives
`Y,t≥0, Y+t≤1, 99≤W≤617` (in fact W≤616). Let S be the centered host sum and V the centered genuine 123 sum. The ledger and the [universal two-residual gate](https://github.com/mxym/math/commit/d525f18d3401e5c171eb3e28a171fcb0d61385ca) give
```
D = ||S||² = 14T − 7952,
S·V ≥ 14 [ (16/3)(W−99) − R ],
R = 2W−684−6Y−6t−E ≥ 0,
T ≤ 617−Y+3t+E .
```
Here E counts the marked genuine 123 fields and R the residual native 339 inventory. These statements are uniform in Y,t; the two-residual gate is explicitly independent of M,Y,t. Consequently D≥0 implies T≥568, and
```
S·V / 14 ≥ (10/3)W+156+6Y+6t+E
          ≥ (10/3)W+T−461+7Y+3t
          ≥ (10/3)W+T−461 > 0 .
```

For transparency, only **one** fixed signed-centroid relation and a fixed rational multiplier are needed for the upper bound on this dot. In order 123,125,230,232,333,335,444 let n be the seven populations
```
[F, (W+Y+t−1)/2, (3W+Y+5t−288+275)/4,
 25−Y, (1−Y−t)/2, Y, t].
```
Let z be their entrywise quotients by [2,8,4,2,12,6,12]. Write X_i for the dot product of S with each of the corresponding centered slot sums, so X_0=S·V. The exact [point ledger and frame](https://github.com/mxym/math/commit/70c0343d99b6a8e58b1194e9c23911ccdc17c4bc) give
```
Σ b_i X_i = 0,  b = [−4,2,2,1,0,0,3],
Σ_{z_i>0} X_i²/z_i ≤ 14(W+t−3)D .
```
The second line is the nine-shell tight-frame energy bound, applying Cauchy to each population and dropping two nonnegative shell terms; a zero population has X_i=0. The centered sum of the 99 canonical 123 vertex fields is zero; they are subtracted in the genuine-123 frame as in the cited exact trace computation. This is a linear point identity, not an assumption that signed sectors have uniform physical population.

Taking coefficients e_0+(3/14)b instead of e_0 leaves X_0 unchanged. Weighted Cauchy now gives
```
 (S·V)² ≤ 14(W+t−3) D q*,
 q* = Σ z_i (δ_{i0} + 3 b_i/14)²,
 196 q* = 4 z0 +36 z1 +36 z2 +9 z3 +81 z6
        = 11W−117+(81/4)t ≤ 11W.
```
With W+t−3≤W, this and the preceding positive lower bound imply the necessary inequality
```
2744 ((10/3)W+T−461)² ≤ 11 W² (14T−7952).
```

### 3. Exact contradiction

Since T≥568>461, dividing by W² and using W≤617 weakens the inequality to
```
2744 (6170+3T−1383)² ≤ 99·617²(14T−7952).
```
At T=816 the two sides are respectively 143,635,297,400 and 130,853,468,592. The left-minus-right polynomial is decreasing over 568≤T≤847 (differentiate, or check its consecutive differences). It is still strictly positive even at 847. Thus the native ledger alone requires **T≥848**, whereas the 48 physical hosts require **T≤816**. Contradiction. The small standard-library checker verifies the affine trial-price identity and every integer in the indicated interval; it uses no LP solver, per-W table, phase enumeration, or previous quartet exclusions.


The seven-centroid row and nine-shell frame trace are explicitly verified in the [original all-inventory point script](https://github.com/mxym/math/commit/385ea0087), `checkrow(ss,co)` with `co=[-4,2,2,1,0,0,3]` and `ch=[(0,22,4),(0,28,1),(1,23,2),(1,25,8),(2,30,4),(2,32,2),(3,33,12),(3,35,6),(4,44,12)]`, on all 19 free coordinates. Independent root arithmetic replay checked the exact affine price and all integer T=568…847; both printed gaps match, exit 0. This supersedes the prior partial M48 inventory and quartet exclusions in the selected no-Fano face.
