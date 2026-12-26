# Rank 38 without 016: actual 026/337 stock and the low-T exclusion

Zhang, Yongxian

Let T count **actual signed-unit** neutral 026 lines, once modulo orientation, B count the positive-charge 337 fields, and g=G121. Then on the entire rank-38 face without 016, with no restriction on g, 018, native Hoffman sets or other families,
     
    B+14T ≥ 778,         B+10T ≥ 678.
     
If B=0 this can be sharpened to **T≥71**. Thus no graph on this face can have B=0 and at most 70 true 026s, even with plentiful nonunit cost-26 axes from 121. This promotes an actual low-inventory exclusion well beyond T=0. Neither B nor T need individually be positive when the other is large. In particular this note does not settle the full no016/no026 branch with B≥778, or the entire rank.

Use the [real-box ordered second moment](https://github.com/mxym/math/commit/8ef9ea4456ec64ec85026cc6dc58307775ab4a85) and [unit-side mixed-box inventory](https://github.com/mxym/math/commit/f65613ae3e2fe2bb9f951a00e4f21613e885e010). With 016 absent no pair is red. The one-double, two-double and unit axes have counts 3g,g,T, and capacities 2,12,22, respectively, by the one-double actual-pair, rank-free redfree12 and rank-38 unit red-free theorems. For census H_i(n) with i=s,d,u use every n from zero through its capacity. Exactly 3+13+23=39 physical population coordinates are appended to the original 221. Their first moment is E5=a[5] and their total second factorial moment is K=2Σ tr.count(26) V_(tr,j). The unit contribution alone gives E_u=Σ n H_u(n), K_u=Σ n(n−1)H_u(n).

A one-double axis with two splits pays exactly one mixed box on a real unit axis; hence X_s=H_s(2). On each two-double axis, deleting one split per unit mixed box leaves a good family of size at most ten. Consequently the minimum mandatory number of mixed two-double boxes is D⁺=Σ max(0,n−10) H_d(n). Since X_s,X_d are disjoint actual boxes, we have
     
    X_s+D⁺ ≤ V(20,26,26),    2(X_s+D⁺) ≤ K_u,    2D⁺ ≤ 5 E_u.
     
There is no double use of a second position in this first upper bound. The second upper bound counts an ordered pair on each unit axis and this is why it has the two. The last is the physical no-red edge-charge theorem. The other original rows are as in the [published original inputs](https://github.com/mxym/math/commit/8ef9ea4456ec64ec85026cc6dc58307775ab4a85), after **removing** both no-337 and true-026-absence equalities and the three restricted E5/second-moment prices. Neither raw026 absence nor g=0 is imposed anywhere. The B-absent equality is used only in the separate T-only receipt.

Replay, passing the previously pinned original source.zip and original generator (the exact hashes are embedded):
     
    python3 -I check.py source.zip base.py cert-14.json
    python3 -I check.py source.zip base.py cert-10.json
    python3 -I check.py source.zip base.py cert-0.json
     
The strict rational minima are respectively 777.860274…, 677.481481…, and 70.997074…. The zero in the last filename denotes minimization of T under B=0, not a missing T. The checker sums positive rational multiples of inequalities and signed multiples only of genuine equalities; it inspects all 260 coordinates. No rounding of a solver tolerance is used.

The independent capacity receipts are [single-double cap2 and pair trichotomy](https://github.com/mxym/math/commit/dafa2fca13c562132de8ba6d3eff8aa2d7109626) and [red-free two-double cap12](https://github.com/mxym/math/commit/37b17eb35fae4f44d8a474c65ac02deb833a3d78). Independent cold replay returned PASS on each of all three original-coordinate certificates: 181/167/136 weighted rows, 119/118/108 positive, all 260 columns exact. Exit code 0.
