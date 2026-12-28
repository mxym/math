# A reversible nonedge-positive 036 switch on every genuine 230

Zhang, Yongxian

Let w be any actual positive-charge 230 and P its four positive sites. For a nonedge ab within P put t equal to the number of its two ends that lie on an induced positive edge of P, and z equal to the number of zero common neighbors of a,b. Then t+z<=2. If equality holds there is an **exactly reversible** switch on marked 230s that carries both negative double sites of Q=d_a+d_b-w back to a new positive pair. In particular:

* If P has an edge (one or two), no zero site can see three positives.
* In an edgeless P, if a nonedge positive pair has two zero common neighbors, each of those zeros sees exactly the chosen two positives. A zero meeting three or four positives therefore accounts for the only common zero on each positive pair it meets.
* With one positive edge, a nonedge joining one of its ends to an isolated positive has at most one common zero. A common zero here reciprocates to another **one-edge** 230 with a marked mixed pair and one common zero.
* If there are two positive edges, no joint zero exists for a cross-edge positive pair.

No root/decomposition or rank hypothesis is used. These are local restrictions for the actual *entire* V population, not an estimate of the number of graph solutions.

Use the established fact that P is a matching and every positive edge cap is negative, from [the isolated stock](isolated_stock.md). The norm of the station sum D_ab is 50 for a nonedge, so Q=D_ab-w is neutral of square 50+30-44=36. At a,b its coordinates are +2. Off them Q(x)=-|N(x)∩{a,b}|-w(x), so no other positive double occurs. A negative double occurs (i) at each other positive neighbor of a or b, or (ii) at each common zero. The first case consists exactly of their distinct positive partners, and a positive station cannot see both. A negative station never contributes. Thus there are no entries outside 0,±1,±2 and the negative doubles are precisely these t+z sites.

Let u,v be any two negative doubles. If adjacent then D_uv+Q has charge two and cost 36+36−56=16<22, impossible. Otherwise w'=D_uv+Q has charge two and cost 50+36−56=30, hence is a genuine 230; its values at u,v are +1. Apply the preceding description to w' and its marked nonedge uv: D_uv−w'=−Q has **exactly two** positive doubles. Consequently no third negative double of Q exists. When two do exist, this defines an involution on the marked objects: the negative doubles of −Q are exactly a,b, giving back w.

Whenever such a switch occurs, any old positive x not in {a,b,u,v} must avoid **all four** named switch sites: w'(x)=-1-|N(x)∩{a,b,u,v}| is unit. For an edgeless P with z=2 this applies to both remaining positives. In the presence of one edge, no common zero sees both endpoints of any internal edge. A hypothetical zero seeing three positives must therefore see an endpoint a of that edge and an isolated positive b. Its chosen pair has t=1, so it has just one common zero z, and the other double is the positive partner v of a. The fourth positive x is not in the switch; the avoidance rule forces it to miss z, a contradiction. For two edges, any three positives already contain an edge. Alternatively on each cross pair t=2 by itself forbids a common zero.

In the mixed case just discussed, w' has positives v,z,b with b~z; v~z would make z the zero cap of the old edge av, so v misses z. The old endpoint a is a zero of w'. Reversing the same physical switch touches a as a zero double, and b as a positive double. Therefore the reversed pair also has t=1 and z=1; v is isolated, z is paired to b, and the fourth positive is isolated. This proves the one-edge-to-one-edge assertion. The proof does not assume w and w' have distinct signed field values when only marked reversibility is required.

Reproduce the norms and the unconditioned local coordinate implications with `python3 -IB switch036_check.py`.
