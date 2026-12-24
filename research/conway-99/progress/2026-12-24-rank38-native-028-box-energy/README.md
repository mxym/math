# Native mixed boxes: two split-energy prices paid from the same 123 inventory

Zhang, Yongxian. Assume rank 38 and $G_{016}=G_{026}=0$; 337 need not be absent. Use the [mixed-box convention](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73). Write $T_0$ for **unoriented** boxes with native norm-28 axis, $E_8,E_6$ for actual unordered source-pair edges of angles 8,6 respectively (unordered splits over unoriented 020/024 axes). Write $D$ for the sum, over those same $T_0$ boxes, of the number of doubled stations of their 028 axes. Then
\[
2T_0\le5 E_8+2D,\qquad 2T_0\le3 E_6+D.
\]
In particular $D=0$ improves the former simplex-only factors 13 and 6 to 5 and 3. Both rows use **the same** $D$; it is not two independent stocks. Set $J=C_{123}-99$ and $E=693\,\mathrm{atom770}$. We have
\[
D\le168J+16E,\qquad T_0\le \tfrac{105}{2}C_{028}-462J+85E .
\]
These apply to all the boxes in the mixed price, not just selected single-host representatives. They do not assert an exclusion.

### Joint split energy

Fix an oriented representative of one actual 020 axis $r$. For each unordered decomposition into true 018s use a half-difference $u_i$, so the pair is $r/2\pm u_i$. Then $u_i^2=13$. For distinct decompositions all $5\pm u_i\cdot u_j$ are 018 pair products, and $\lvert u_i\cdot u_j\rvert\in\{1,2,3,4\}$ by the missing two shells and the unrestricted absolute bound ten. Group the decompositions by the projective direction of $u_i$ in the original residue space and orient them to a common vector inside each class (their norm is nonzero mod seven). Then $u_i\cdot u_j\equiv13\pmod7$ forces $u_i\cdot u_j=-1$. Each pair produces a native $h_{ij}=u_i-u_j$ of norm 28 and the actual unit 024 $u_i+u_j$, i.e. one mixed box. Conversely every native box over $r$ arises exactly once in this way: the difference of the two residual vectors vanishes mod seven up to the chosen decomposition signs. The same unordered two axes cannot generate an extra box.

Outside the twenty singleton sites of $r$, each $u_i$ has exactly eight nonzero signed units; at the twenty sites it has values $\pm1/2$. In a cluster of $k$ decompositions, a zero site of $r$ has at most two occurrences among the $u_i$, and if there are two they have opposite signs: every $u_i+u_j$ is unit. Thus each double occurrence is exactly one doubled coordinate of *one* $h_{ij}$; write $D_c$ for the total. The contribution of these zero sites to $\|\sum u_i\|^2$ is $8k-2D_c$, while the singleton sites contribute at least 5 if $k$ is odd. Since the Gram gives $\|\sum u_i\|^2=k(14-k)$, we get $2D_c\ge k(k-6)+5\,\mathbf1_{k\text{ odd}}$. Sum using $k(k-6)=2\binom{k}{2}-5k$, retaining singleton decomposition classes on the right.

Apply this to a true 024 axis instead. Now $u_i^2=12$, other 018 products are $6\pm u_i\cdot u_j$, and $u_i\cdot u_j\in\{0,\pm2,\pm3\}$. The same residue class forces $-2$. Then $u_i-u_j$ is the native 028, $u_i+u_j$ is a unit 020. There are six private stations per decomposition and 24 singletons of the base axis. Hence $2D_c\ge2k(k-4)+6\mathbf1_{k\text{ odd}}$ since the Gram sum is $k(14-2k)$. These two computations sum the identical actual $D$, once via the unique 020 and once via the unique 024 axis of each box.

### Native double-site inventory and split caps

Use the already public [native unit-stock identity and its edge normalization](../2026-12-21-last-six-native28-unit/README.md). Its station translation is independent of the six-family hypothesis used there for the *numerical* optimization. For completeness let $H_j$ be the number of native unoriented 028 axes with $j$ doubles. There is at most one double per sign. For $h(p)=2$, $b=d_p-h$ is a nonstation native charge-one 123 with six positive and 17 negative units. Each positive $p$ of each such $b$ gives exactly one $h$. A negative double occurs precisely at a positive neighbor $q$ of $p$ in $b$, hence the two doubles are adjacent. At most one positive-positive edge occurs in $b$. The proven normalizations are
\[
H_0=C_{028}/2-6J+E,\quad H_1=6J-2E,\quad H_2=E,\quad 0\le E\le J.
\]
We do not recount these identities as new.

In a *splittable* single-double native $h$ oriented with its positive double at $p$, the positive singleton set is the subset of the 17 negative vertices of $b$ not adjacent to $p$, and likewise for a double-double $h$. The entire negative shore of $b$ has $1+e(b)\le2$ edges, by $(A+4I)b=-2\mathbf1$. Thus there are at most two internal edges $e$ on the positive-single shore of $h$. A double station is in both 018 summands, so it has no same-sign neighbors and none of its zero neighbors is a possible private station of any split. Each such neighbor has positive/negative weighted height at least two. For $j=1$ the positive double has eight opposite singleton neighbors and six zero neighbors. For $j=2$ it sees the opposite double and six opposite singletons: each double therefore has seven zero neighbors, with at most one in common because the two doubles are adjacent.

Apply the [disjoint private-graph moment test](https://github.com/mxym/math/commit/2b989bcb62b507a1c90108153c503f7aaece8c42) with $e\le2$ and at least 6 or 13 unused zero stations of height at least two, respectively. The included exact exhaustion gives at most **8 one-double splits and 9 two-double splits**, improving the unrestricted 9 and 11. It uses only relaxed nonprivate height histograms, not a uniform sampling or a finite cap on real graph candidates. The old unit cap 15 still applies. An $h$ with $n$ splits produces at most $\binom n2$ mixed boxes; this gives $D\le28H_1+72H_2$ and $T_0\le105H_0+28H_1+36H_2$, exactly the stated formulas. For sharper computation preserve the positive-shore edge type per axis and the odd-class penalties in the energy rows.

Use the bounds together with the existing global mixed-box demand; for example the demand is on $p_0T_0+p_1T_1-cE_8$ rather than $T_0$ alone. Large unit-axis stock and nonnative boxes are not excluded by the present result.