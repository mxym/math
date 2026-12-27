# Clean double-half squares in both genuine-125, no-230 fourth supports

Zhang, Yongxian. In both fourth rank-38 supports with true 125 but without true 018, 026 or 230, let D count the physical unoriented ordinary 016s and U the physical positive-charge genuine 228s. There are at least **79 different physical squares with no full 016 and exactly one half-source on each of their two diagonals**. For U=0 the lower bound is 81; for large U the lower bound increases sharply. These are necessary configurations, not a contradiction.

## The bill for nonunique halves is shared, not counted twice

Use the definitions and the 2079-slot, 16 half records and 20 full records per field from the [no-228 square census](https://github.com/mxym/math/commit/efd514774e12647e3c0ee7e3e81d1b9197515e23). For a physical square write s for the full-source count and k,l for the numbers of half-sources on its two diagonals. Sum the local bill j=C(k,2)+C(l,2)+s(k+l) over all squares, obtaining J. At one diagonal the pairs counted by C(k,2)+sk share its two positive sites after orientation but cannot form a whole shared square. By the [square-only theorem](https://github.com/mxym/math/commit/1e813dcd2bd4c5ca5d7f6944e7f0b9f66c20cade) each is an exceptional K1s or K2. Each has a single aligned sign cell of size two and no opposed cell of size two. Hence its two sites specify its unique physical diagonal, and that diagonal its unique square; there is no repeat across the charges. The [joint invoice](https://github.com/mxym/math/commit/93aaccdd86bb0b1eb705932c91d7e4bb995c30e6) gives J≤K1s+K2≤U. On *both* supports s≤5, so Q, the number of distinct squares with s>0, satisfies Q≥4D.

Let T_any count s=0, min(k,l)>0, and T_clean count s=0, k=l=1. Let E0 count completely empty squares. The following two inequalities hold on each square:
```
k+l+[s>0]−1+[s=k=l=0] ≤ [s=0 and min(k,l)>0]+j,
k+l+[s>0]−1+[s=k=l=0] ≤ [s=0 and k=l=1]+2j.
```
If s>0 this follows from k+l≤s(k+l). If s=0, remove repeats on each nonempty diagonal at cost at most C(k,2)+C(l,2); losing the clean indicator when there was such a repeat costs at most that same amount again. The coefficient 2 is a bound on these two effects, not two independent 228 populations. Thus
```
T_any   ≥ 16D+Q−2079+E0−J  ≥20D−2079−U;
T_clean ≥ 16D+Q−2079+E0−2J ≥20D−2079−2U.
```

## Upper price from actual angular pairs

For each occupied two-half square select one pair of opposite halves (unique for T_clean). Their unique common corner on each diagonal determines the anchor edge. On a fixed anchor e, a fixed pair can supply at most two squares: each source has at most one singleton per wing, and the two choices of which source supplies the p-wing singleton give at most one label each. This observation does not assume other fields cannot repeat the label. A zero-pair with any common edge has two common edges. An angular-one pair K1 with one opposition has at most one common edge, while a K2 with two oppositions has at most three (at most two between the 2+1 agreement cells, and one between the opposition cells). An edge from an agreement site to an opposition site is impossible since some source puts them on the same shore. A product-two pair has at most one common edge. On both supports all four-product pairs share a full square, and their private corners give an injectively marked positive or negative edge on the shared difference 024, by the [no-228 upper price](https://github.com/mxym/math/commit/efd514774e12647e3c0ee7e3e81d1b9197515e23); that particular 024 argument does not require no-228. Therefore, with the same definitions of Z, K1e (one-opposition pairs with an edge), B2e, a(f,g) and e(P),
```
T_any ≤ 4Z+2K1e+2B2e+6K2+sum_{four-product f,g} min(2a(f,g),2e(f−g)).
```
This conservative upper bound is not asserted independently additive to any earlier 024/228 invoice.

## A lower price in the 221 original coordinates

Let
```
B = 47191771998979443581191013631658697246145092974035828063576328177248,
a = 5079397557057110918121084132864315923150201573675936841811602319242347/B,
b = 14748874990805204549966476154329572547068847619696922315490127918455/B .
```
The attached certificate gives D≥a+bU (a≈107.63311785, b≈0.312530646). It replays 82 positive rows and 53 signed equations. The raw 228 row that appeared as a signed equation in a no-228 optimization has a **positive** coefficient; it is explicitly moved to the physical right side bU on replay. U=0 is not imposed. Besides raw atoms and the same pinned cones as the earlier 228 proof, the only named positive rows are 121all, FanoCoc and rawedgebase, all valid on both supports.

The older [max-U certificate](https://github.com/mxym/math/commit/d0025f380a48ca4588ce92fcee54ee2ab9e19374) already retains q0(259−D) with q0>0. Writing its constant c0 gives D≥259−c0/q0+U/q0≈107.59736787+0.313021720U. Thus D≥108, and U≤161 given the published [D≤158](https://github.com/mxym/math/commit/de6175ed8bacb83e1eff13bb9d584960dfc4692d), already follow from the old price. Intersect the two supporting lines; do not add them. Over integer U=0…161, the new one removes three more integer pairs relative specifically to that old line: (U,D)=(14,112),(30,117),(46,122). This comparison does not assert that none of those pairs could be excluded by some other constraint.

With D at least the larger ceiling of those two lines, T_clean≥20D−2079−2U is at least 79 throughout U=0…161, reaching that relaxed minimum at U=1,D=108. When U=0 the lower bound is 81. Likewise T_any≥80 on the two supports. The checker only uses the graph parameters and rational or integer arithmetic.

**Replay.** Place `minD-price.b64` beside `minD.py`. Run `python3 -IB minD.py STOCK_LOADER.py input.zip small-shelf-verify.py six-type-replay.tar.gz fourth-angle-five-joint.b64 OLD-228-price.b64`. Use the same first five files as in the [228 cap](https://github.com/mxym/math/commit/d0025f380a48ca4588ce92fcee54ee2ab9e19374); the last input is that cap's original price.b64.