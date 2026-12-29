# Four monitored families: tightening the 020/024 window

Zhang, Yongxian.

Assume rank 38 with exactly the monitored families 018,020,024,026. Write N and T for the numbers of unoriented true 018 and 026 axes. Then **T ≥ 23,346 and N ≤ 5,376**. Combining the [six four-family windows](https://github.com/mxym/math/commit/4cab7a78154452f59eefc4d11a3075e85b13a310), any four-family graph in the entrance with both 018 and 026 must satisfy **1,840 ≤ N ≤ 5,376 and 23,346 ≤ T ≤ 72,568**. This is not a nonexistence claim.

On a fixed true 026 axis let e be its same-shore edge count on one shore, n the number of splits into real 018s, and m the number of V pairs. The other possible type Y has companion norms 22 and 24; V has 20 and 26. There are no 016 or 121 to require non-unit refunds. There is no 337, so the matched cap-opposition table in the [physical 026 proof](https://github.com/mxym/math/commit/0513bea4851cc2166a6c53cabdeeef9cde60c591) gives n ≤ 9,8,8,6,1 for e=0,1,2,3,4 respectively. At the first three maxima, m is at least 24,4,13 respectively. The [pure-type bounds](https://github.com/mxym/math/commit/5dfbb54aa4a57282919a97cad5e52a5ab64c0276) are six for Y and eight for V: deleting one split per V pair leaves a pure-Y set, hence m ≥ n−6; nine splits cannot be pure V.

The verifier tests all 313 remaining integer triples (e,n,m), a relaxation of what a graph can realize. On each, the following coefficient vectors pair nonnegatively with (1,e,n,choose(n,2),m):

    (144,-36,268,-83,18), (12,-3,7,-3,8), (112,-28,35,-15,14).

Summing the local tuple over owners gives exactly (T,E026,a5,Y+2V,2V). Y and V here count actual boxes: a Y box has one 026 owner, a V box has two, and the latter contributes a V pair at each. The two price files give nonnegative combinations in all 221 original coordinates; the bounds above use final integer rounding only once. Lower/upper inputs and the six-window table are as in the linked earlier proof. From a checkout run `python3 -IB verify.py`; explicit dependency order is `atlas.zip base.py stock.py upper-envelope/verify.py replay.tar.gz flags.py`. Only the Python standard library is required.
