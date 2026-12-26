# Two whole-rank 38 prices with no absent families

Zhang, Yongxian

Write D=G016/2 and L24=G024/2 for unoriented inventories and M=G026/2+G337=T026+4G121+G337. Then on the entire rank-38 cone of physical candidates,

    M+300D+1000L24 ≥ 11614,
    M+120D+2000L24 ≥ 11625.

The first improves the previous 11610 at identical coefficients. The second is a different global tradeoff. Neither excludes an entire primary branch. Both use the native Hoffman/339 inequality in [the preceding exact price](https://github.com/mxym/math/commit/9576853f8925f7dbff7505f3ec96993de83ea7c1): U+delta≥3J−12 and its physical m8 version inside the unique native 042 count. All remaining inequalities and equations are from the same original 221-coordinate cone. Both checks forbid use of absence equations no16 and No24; neither assumes anything about true 026, 121, or 337 presence. The rational lower bounds before taking ceilings are:
    
    33999698649328370306207145370526585867064068/2927606359300906745543520366506718609697
    34033048408533385226064751267150640127241988/2927606359300906745543520366506718609697

Run python verify.py source.zip base.py receipt.json with the exact same pinned source.zip and base.py as the linked parent price. Both standard-library tests verify the 97 or 79 exact rows, all signs and all 221 coordinates, without an LP solver.

