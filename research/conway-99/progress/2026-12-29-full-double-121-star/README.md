# A common vertex with fourteen doubly occupied, two-direction 121 edges

Zhang, Yongxian

Take the first rank-38 entrance with genuine 018 and without genuine 026 or 127. Suppose **no edge carrying two centered 121 directions is on three distinct active clean-226 squares**. This is a conditional counting theorem, not a proof of that assumption, of a fourteen-edge configuration, or of nonexistence.

Then there is a single vertex whose fourteen incident edges **all** carry two centered 121 directions and **all** lie on exactly two active squares. Thus there are exactly fourteen distinct active squares through that vertex, and their two near ends form a simple 2-regular graph on its fourteen neighbors avoiding the seven mate edges.

Let m0,m1,d count edges with zero, one, two centered directions, respectively. Put b=m0+m1 and g=2m1+4d (charge-positive genuine 121s). Let S=G226/2 count actual active squares, not individual diagonal 226s, and let s_e count distinct active squares through physical edge e. Use the [original rank-38 incidence price](../2026-12-29-no127-121-active-squares/README.md): every square has four different edges, s_e<=8 at any edge, and g+S>=3094. Set t=g+S-3094, B=sum over non-double edges of (8-s_e), C=sum over vertices of max(0,number of non-double incident edges minus one). All are nonnegative integers.

The number of full two-direction stars is exactly U=99-2b+C. On double edges the total deficit T=sum(2-s_e) is nonnegative by hypothesis. Sum all square flags by edges, and put x=1386-g/2=b+m0. Then
~~~
S=322+2x+t
T=2(693-b) - [4S-8b+B] =98-2b-8m0-4t-B.
~~~
In particular b+4m0+2t<=49, x<=49, d>=644, g>=2674, S<=420. At any full two-direction star the local deficit is even: each square through that vertex contributes exactly two incidences. Each such star not saturated therefore costs at least two units of local deficit. Across all full stars the summed deficit is at most 2T, since each double edge has just two endpoints. The number of saturated stars is at least
~~~
U-T = 1+C+8m0+4t+B >= 1.
~~~
This is valid regardless of which of the two remaining supports contains a genuine 228.

For a saturated star at p, an active square p-i-v-j contains two nonadjacent neighbors i,j of p. The only possible v is their unique common neighbor other than p. Thus two distinct squares give distinct unordered nonmate pairs and the required auxiliary graph is simple. Its degree at i is precisely s_(p,i)=2. Its fourteen edges are physical squares, not 28 distinct squares and not any purported complementary-edge labels. Each of the fourteen ordinary edges at p itself admits the already published [active two-square H39 necessary domain](https://github.com/mxym/math/commit/42bb8fdb1894eebc6601aa08b8ba849603091472) in whichever orientation puts p at the distinguished endpoint. Failure at just one endpoint of a fixed H39 does not rule out a saturated star at the other. No particular cycle partition, behavior on its mate edges, or impossibility of such a star is asserted.

Recheck the exact count using `python3 -IB verify.py`. The finite program is only a check of the displayed identities and integer corollaries.
