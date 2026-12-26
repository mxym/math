# Joint dark-field Fano tariffs exclude all N=4,D=382

**Zhang, Yongxian.** Both rank-38 fourth-entry no-125 supports. The [previous result](https://github.com/mxym/math/commit/a1e06ec9123e123e69899fc72998154b18687313) removed all smaller D at N=4. D=382 is now impossible as well. This does not exclude N=4 cases with larger D.

Write L for the number of unoriented actual Fanos, U=G123−99−7G014 for all true 123s, E for the number of positive-shore edges on native 123s, and N=4. Every independent-shore completely dark native Y obeys the [physical tariff](https://github.com/mxym/math/commit/c80ed22f26d59c6873e2dae3a09c1e9e505ef9af)

    1000000D +874992L −744792 p(Y) ≤390861061,

where p(Y)=L−L0(Y) counts its nonorthogonal partners. If k different such Y are known to exist, then the [global injective inventory](https://github.com/mxym/math/commit/dc5d5ffc7ad870fc47740a6914092a47ff81185d) gives sum of their p(Y)≤U−N. Hence throughout that case the following physical row is nonnegative:

    k(390861061−1000000D−874992L)+744792(U−N) ≥ 0.

At D=382 the [original positive-edge census](https://github.com/mxym/math/commit/18e9cff4702fad8ad8757bf7e8978686ab204884) permits only E=0,2. At E=0 all four positive shores are independent and [at most one Y is illuminated](https://github.com/mxym/math/commit/beaeef356f99a4137536b75961f1d0dc33c16527), so k=3. At E=2 the [820 locked-edge / 802 nearly-locked-edge theorem](https://github.com/mxym/math/commit/473d2150919a215e6980b12914cbe82b7b7351bf) assures k=2: the positive-edge pair cannot both be dark at D=382, so the sole possible lit field is already in that pair; the remaining two are independent and dark.

Set W=49896a1913+16632a2837, with the [raw atlas interpretation and normalization](https://github.com/mxym/math/commit/c6ca0d0a42486b6b6e3f6b90a7de33b283b58be8). At E=0 one has W≥264N+20J, where J counts negative edges with a positive cap. At E=2 use the [general physical inequality](https://github.com/mxym/math/commit/cec19605963b92fbc6abfbe9f6e7237a877e1806) W≥264N−119E. But direct nonnegative certificates on the original 221-coordinate system (using the physical joint row displayed above) give

* E=0: 264N+20J−W ≥ 345719472066/2893793483 >0.
* E=2: 264N−119E−W ≥ 329213909230/9996227059 >0.

Each contradicts its corresponding inequality. Neither certificate assumes 228 absent or any fixed Fano count. Run with the pinned original inputs as in the preceding result:

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py
