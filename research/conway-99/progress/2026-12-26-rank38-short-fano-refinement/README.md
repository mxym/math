# Two old endpoint invoices and a ten-angle matching sharpen the three-short shelf

Zhang, Yongxian

Consider the whole rank-38 face missing signed-unit 020, 022, 024. True 337 and all nonunit 026 remain unrestricted. The [previous mixed harmonic chart](https://github.com/mxym/math/commit/9d2021b100d735b49c1f65220c5e3faba647e6af) now gives
```
172 <= L016 <= 373,   956 <= L018 <= 1349,   genuine L026 >= 24175.
```
The upper 373 is unchanged; the other four prices are new. In particular this is still only a *necessary* inventory for the face.

**At most one actual Fano.** The old [two endpoint systems](../2026-12-21-fano-endpoint-injections/README.md) give z1+z2<=G024: a Fano pair of absolute product 1 or 2 must produce a genuine 024 (by a different endpoint system in the angle-one case). Orthogonal Fano pairs were [excluded at all ranks](../2026-12-24-no-orthogonal-fano/README.md). Any remaining pair therefore has absolute product 4 and gives a genuine 020. Without both 020 and 024 there is at most one Fano, i.e. G014<=2, at any rank; this conclusion does not require the absence of 022.

**Matching.** At a real 018 with two different angle-ten neighbors, orient both products positive and take the two outgoing 016 differences. Their mutual product t is 1,2,3,4, and the endpoint product is 2+t, by the [full physical two-step theorem](https://github.com/mxym/math/commit/ce43134bea20dd02adcf3c0bbceb62cfd31c4f7b). The integral neutral midpoint y+z−x has norm 18+2t. The first three t force respectively a genuine 020,022,024, impossible here. For t=4, the endpoints have product 6 and their difference has cost 24, again necessarily unit. Thus the ten-angle graph is a matching, 2 a10<=L018. This proof does **not** declare a raw norm-26 direction unit.

**A further unconditional invoice (other supports).** Among all Fano pairs of absolute product 1 the [known physical differences](../2026-12-21-fano-endpoint-injections/README.md) are distinct genuine 026s with three internal matching edges per shore. NONE admits any split into two 018s, regardless of support. Indeed Fano×018 absolute product is at most 6: [the ordinary product eleven exclusion](https://github.com/mxym/math/commit/57fc760e941b324f8fe14cc5aa97a1f606a75ed3) rules out seven, since x−f would be an 018 with product eleven with x; eight is excluded by [the mixed terminal](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7); nine gives a second Fano of forbidden product five, and greater products violate the neutral minimum. A common s=26 split as pairs of costs 14 and 18 would have two mixed companions of total cost 2(14+18)−26=38, but each costs at least 20. Thus every angle-one Fano pair consumes a direction in the actual cost-26 bin (three edges, zero splits). In the same way a shared s=24 axis has two companions of total cost 40: both must be genuine 020, so with 020 absent no such sharing is possible either. This strengthens the conditional disjointness from the [three-color theorem](https://github.com/mxym/math/commit/2052ac02ed9dfb0cdaf939467b73c888d5bb965c); these new unconditional receipts are not needed for the four duals.

**Replay.** Keep the two previous packages intact; `parent/verify.py` means the pinned checker at 9d2021b, together with its own five 3sh-*.json prices. Use the original source.zip, base.py, and the native-016-contrast checker/atlas listed there:
```
python3 -IB verify.py source.zip base.py native-016-contrast/check.py parent/verify.py
```
Only the Python standard library is used. Every original/auxiliary coordinate is reconstructed and checked exactly, without any solver.
