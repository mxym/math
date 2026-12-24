# Native 028 box supply pays the actual internal-edge inventory

Zhang, Yongxian. Assume rank 38 and no 016 or 026. A unit original 028 axis $h$ has 14 stations of each sign, with the same number $e$ of internal edges in both shores. The previous general cap was 15 decompositions $h=x+y$ into true 018s. If $e=0$ it drops to **12**; if $e=5$ it drops to **13**. No absence of 337 is used.

## The station field from ownership

Write $S=\operatorname{supp}h$. On $S$ mark each site with $a_v=+1$ if it belongs to $x$ and $a_v=-1$ if it belongs to $y$. Set $a=0$ elsewhere. There are 14 of either sign: each summand has 18 sites, including the four private sites where $x=-y$. On those private sites write $\sigma=\sum x_v$ and let $\ell$ count their induced edges. The two sign classes of private $x$ form a bipartition since the shores of each 018 are independent. Put $D=3I-A$ (the graph station matrix). The integer vectors
\[
u_\pm=(Da\pm h)/2
\quad\hbox{are native neutral fields, with}\quad
\{\|u_+\|^2,\|u_-\|^2\}=\{70+14(e-\ell)\pm7\sigma\}.
\]
Indeed $a\equiv h\bmod2$ and $Ah=-4h$; consequently $Da\equiv h\bmod2$. Both fields have zero sum and $(A+4I)Da=0$ since $\sum a=0$. Both are native: twice either vector is native and the residue group has exponent seven.

Here are the integer products used. The total number of opposite-shore edges in $S$ is $56+2e$, the total number of all edges in $S$ is $56+4e$, and all $2e$ same-shore edges cross the ownership cut. At a singleton $v$ of same-shore degree $d_v$, write $c_v$ for its number of opposite-shore neighbors of opposite *ownership*. Its summand needs four opposite neighbors. Exactly $4+d_v-c_v$ of them lie in $S$, so $c_v-d_v$ lie in the private set. At a private station of internal degree $d$, there are $k=4-d$ neighbors of each $h$ sign. The total edges from $S$ to the private set equal $2(16-2\ell)$. Since $\sum d_v=4e$, there are $16-2\ell+2e$ opposite-shore cut edges and $16-2\ell+4e$ total cut edges. Thus $a^TAa=48-8e+8\ell$. Also $a\cdot h=-2\sigma$ by the zero sum of $x-y$. Finally $D^2=7D+2J$ and $Dh=7h$, proving the pair of norms.

At $e=0$ a private $K_{2,2}$ gives $\ell=4,\sigma=0$ and two original norm-14 fields, impossible since $C_{014}=0$. A private three-edge star gives $\ell=3,|\sigma|=2$ and an original norm-14 field, also impossible. The three-edge path is not excluded by this argument.

## Exact integer price and stock conversion

Use the [private-site moments](https://github.com/mxym/math/commit/2b989bcb62b507a1c90108153c503f7aaece8c42). Across the 71 zeros of $h$, the heights $k$ have $\sum k=140-4e$ and $\sum\binom{k}{2}=98-9e-V$, where $V$ is the total number of same-shore wedges. The [original-028 shore-shape theorem](../2026-12-21-last-six-native28-edge/README.md) gives $e\le5$, only isolated sites, edges and three-site paths on each shore, and $0\le V\le2\lfloor e/2\rfloor$. Different splits have disjoint four-site private sets, with heights $4-d$. Enumerate the bipartite four-site graphs and signs, remove patterns giving native cost 14 by the ownership lift, and add the two moments for the private and remaining stations. The short independent exhaustive check gives these caps for $e=0,\ldots,5$: $(12,15,15,15,15,13)$. Each cap is an upper bound, not a claim that its endpoint occurs. The edge-five improvement uses the wedge cap together with the old private accounting.

Let $I$ denote the number of **unoriented** native unit 028 axes, and $U$ the sum of $e$ over these axes. For the native box count from unit axes alone we obtain
\[
T_{0,\mathrm{unit}}\le\min(105I,\ 66I+39U,\ 213I-27U).
\]
This is the concave envelope of the valid box caps $66,105,105,105,105,78$; equivalently the number at $e=0$ is at least $I-U$, and that at $e=5$ at least $U-4I$. With the earlier definitions $J=C_{123}-99$, $E=693\,\mathrm{atom770}$, $R=693\,\mathrm{atom486}$, the old exact station accounting gives
\[
I=C_{028}/2-6J+E,\qquad (R-26J+6E)/2\le U\le R/2.
\]
Consequently an all-native-box upper bound in original coordinates is
\[
 T_0\le28(6J-2E)+36E+
 \min\left(105I,\ 66I+\tfrac{39}{2}R,\ 213I-\tfrac{27}{2}(R-26J+6E)\right).
\]
Use it on the same $T_0$ as the [two axial energy prices](https://github.com/mxym/math/commit/9eb84701ce5a0a7a3fd6a5c73997fb08d7b1612a); nonnative boxes require separate payment. If $J=R=0$, for example, all native axes fall under the 66-box rate instead of 105. Large intermediate-edge stock and nonnative boxes remain possible; this is not a contradiction on the entire rank.