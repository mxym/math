# Three universal integer shelves in the whole fourth/no-125 face

Zhang, Yongxian. Unroll the [three exact prices](https://github.com/mxym/math/commit/6779453fbcda0c8363e0ed53a2c1b996e4595ed2) before specializing any original inventory. Unlike a slice-by-slice LP transfer, the verifier drops **all** case-specific equations and inequalities, moves their affine expressions to the explicit right-hand side, and checks each identity in all 221 coordinates. No D, L, N, U or E is preassigned; g need not be 2772. This includes N=0 if desired. Retain the original rank-38 fourth/no-125 hypothesis common to the old H0 rows. Use the definitions D=G016/2, L=G014/2, N=native true 123, U=all true 123, E=count of native positive edges, g=G121, C=C028/2 the *raw* native unoriented 028 count. Set
```
u=U−N−16;  d=D−386;  l=L−8;  n=N−4;  t=2772−g;
w=49896 a1913+16632 a2837−264N−20J
```
where J is the native 123 negative-edge/positive-cap count of the physical W ledger. Unlike an unconditional inequality with a forgotten domain, w is retained as an **ordinary signed coordinate**: if E=0 it is nonnegative by [the physical triple proof](https://github.com/mxym/math/commit/c6ca0d0a42486b6b6e3f6b90a7de33b283b58be8); when E>0 use its actual value or a proven lower bound. The symbols u,d,l,n can all be negative. Then

| left | constant | u | w | d | E | l | n | t |
|--|--|--|--|--|--|--|--|--|
|g ≥|573601/207|82/207|637/14904|−1694/207|15533/7452|−700/207|22045/276|0|
|C ≥|40809/112|193/2744|17/8064|−197/392|3361/4032|191/196|165155/21952|355/5488|
|−C ≥|−196725/539|1345/7546|137/5544|−227/49|1315/2772|−1669/539|642875/15092|4247/7546|

All coefficients in a row multiply their named quantities and are added. The previous per-cell proof needed only a noninteger raw C, not an assumption that g was saturated. In the N4 high-D interval E=0, so w≥0 and g an even integer ≤2772. Combining these three inequalities and the [actual native/Fano stock](https://github.com/mxym/math/commit/8160929862ea9620b24093c2a871d794f6d3e4a3) gives precisely 11 possible integer triples (U,g,C) for D386,L9, 21 for D386,L10, and **four** for D387,L4: (4,2772,359), (4,2772,360), (5,2772,359), (6,2772,359). Here each number is a survivor count under these particular necessary tests, never existence. The full enumeration is in the checker. D386,L9 requires at least 20 total native/Fano payments, L10 at least 24, from the independently proved per-mark prices whether or not one is illuminated. D387,L4 uses just U≥4.

Replay: `python3 -I verify.py D386_L8_PARENT NO024 FOURTH_STRONG H0 NINE_PARENT SIX_LAYER`. The first directory is the published three-certificate parent; the remaining five arguments are identical to its replay. This standard-library check includes the original source hashes, all 221 coordinates, the signed-row domains, and all integer ranges.