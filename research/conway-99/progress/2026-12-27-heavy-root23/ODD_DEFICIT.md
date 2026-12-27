# An odd global deficiency rules out 142 ordinary 016s

Zhang, Yongxian. In the fourth rank-38 entry with true 125 and no true 018, 026, 228 or 230, let D count the ordinary unoriented 016 fields and k_p count those supported at p. The [23-per-vertex theorem](https://github.com/mxym/math/commit/b29075935da79a84f3aacc87da271a3d259842cd) gives k_p≤23. Then **D≤141**, not 142. This excludes one more integer layer, not the full support.

Write t_p=23−k_p. The indicator of the 16 support sites of any ordinary 016 has even neighbor sum at every vertex: four at any support site, and an equal number of positive and negative neighbors at every exterior site. Thus A k is even. The ambient degree is 14, so A t is even as well. Let S be the odd entries of t. They are a nonempty set of odd size s, since Σt=99·23−16D is odd. Let c_x=|N(x)∩S|. Every c_x is even and hence c_x≤c_x(c_x−1). Counting ordered neighbor pairs using the graph parameters gives

    14s=Σc_x≤Σc_x(c_x−1)=2s(s−1)−2e(S).

Consequently s≥8, and in fact s≥9 by parity. Since t is nonnegative, Σt≥s≥9. It follows that D≤floor((2277−9)/16)=141. At D=142 the total deficit would be only five.

The same inequality can be used whenever a uniform odd root bound b is established for any collection of such even-neighbor supports on this graph: 16D≤99b−9. It does not require any deficiency assignment to be independently realizable.