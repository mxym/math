# The grouped 337 contribution to positive edges in raw 135

Zhang, Yongxian

Assume no true unit \(026\). All populations below are either literal graph-wide counts or literal counts of eligible fields in one fixed maximal extension where the absence applies. There is no negative-triangle or rank assumption. Use \(W135,W234,W121,B=W337\) for the respective raw shell populations; \(121\) and \(337\) are always unit. For \(E_{\rm raw}\) count unordered edges on positive *single* sites over the oriented raw \(135\) shell, and let \(T_0\) count negative triangles on the independent-positive unit \(234\)s as in the [previous positive-edge budget](2026-12-21-135-raw-positive-edge-budget.md).

**Result.** The old coefficient \(+5\) of \(B\) in that inequality can be replaced by \(-13\):
\[
 \boxed{\
 E_{\rm raw}\le
 6W135+2W234-440W121-13B-3T_0
      -2\sum_{b\text{ true }337}e(Z_p(b),Z_q(b)).
 }\tag{1}
\]
Here \(Z_p,Z_q\) are the four zeros adjacent to the two positive roots of \(b\). Dropping the last two terms gives a raw-chart inequality. The earlier normalization of the physical adjacency atom is unchanged: multiply the per-physical-edge \(135\) adjacent \((+1,+1)\) atom by 693; then use the same normalization factor \(344\) for all its nonisotropic shell counts at rank 38. No division by two is needed after multiplying by 693 unordered physical edges. In the stable 138 atlas this is \(693\cdot\mathrm{atom782}\), whose original index tuple is \((1,W,(1,35,1,1))\).

## Grouped calculation on one 337

Fix \(b\). Use \(H,X_p,X_q,F,Z_p,Z_q\) and the notation \(c,a_p,a_q,a=a_p+a_q\) of the [paired-wing slot count](2026-12-21-337-far-components-at-least-nine.md), so \(F\) is the 17-site far negative forest with \(c\) components and \(a_p=e(H,X_p)\), \(a_q=e(H,X_q)\). Write \(K^-=H\sqcup X_p\sqcup X_q\) for the 18 near *negatives* and \(K^+=H\sqcup Z_p\sqcup Z_q\) for the companion's ten positives. Only the elementary edge identities from that count are used:
\[
 e(X_p,X_q)=22-c,\quad e(Z_p,Z_q)=12-c+a,\quad
 e(K^+)=16-c,\qquad K^+=H\sqcup Z_p\sqcup Z_q .
\]
The last identity follows by adding \(e(H,Z_p)+e(H,Z_q)=4-a\) to the cross-zero edges. It is also the positive-edge count of the two-negative-double \(135\) companion \(b-d_p-d_q\).

Fix a root \(q\). The raw \(234\) field \(g=b-d_q\) has unique negative double \(q\) and exactly five positives, namely \(p\) and \(Z_q\). The mark \(p\) yields the \((m,n)=(2,0)\) companion just counted, while the four choices \(r\in Z_q\) produce the \((1,0)\) high group in the old budget, namely \(f_r=b-d_q-d_r\). These flags are uniquely reversible: read the sole negative double \(r\), add \(d_r\), then read the sole \(234\) negative double \(q\). The [raw double-profile classification](2026-12-20-conway-135-double-profile/README.md) shows that these, over both roots and all \(b\), are exactly the \(8B\) high \((1,0)\) lifts from the nonunit \(234\)s. This does not include the separate lifts from true \(234\).

Let \(X=F\sqcup X_p\), the 25 old negatives missing \(q\). Its 16 edges follow by subtracting from 45 the edges incident to the ten old negative neighbors of \(q\): their degrees sum to 32 and they induce three edges. Each \(r\in Z_q\) has seven old negative neighbors, one in the \(q\)-link (the unique common neighbor of \(q,r\)) and the other six in \(X\). Thus the negative singles of \(f_r\) are the 19 sites of \(X\setminus N(r)\) and \(q\), which is isolated among them. There are eleven positive singles and no positive doubles. The sole negative double \(r\) sees exactly one negative single, \(q\), and exactly seven positive singles. Indeed the equation at the negative double is \(Af_r(r)=6\), so \(d_{P(f_r)}(r)-1=6\).

For a raw \(135\) of this type equate cross edges \(P(f_r)\) to its negative singles. The positive row gives \(66+2e_P-2\cdot7\) of them; the negative-single row gives \(40+2e_N+2\cdot1\). Thus \(e_N-e_P=5\), and
\[
 e_P(f_r)=e(X\setminus N(r))-5. \tag{2}
\]

For an edge \(x y\) in \(X\), its number of survivals in \(X\setminus N(r)\) as \(r\) ranges over \(Z_q\) is
\[
 4-d_{Z_q}(x)-d_{Z_q}(y)+[\text{the cap of }xy\text{ lies in }Z_q]
 =d_{H\sqcup X_q}(x)+d_{H\sqcup X_q}(y)+[\text{cap in }Z_q],
\]
since both endpoints miss \(q\) and hence have exactly two old common neighbors with \(q\). Let \(T_q\) count the edges of \(X\) with cap in \(Z_q\). In each \(r\)-link remove the pair consisting of \(q\) and its negative mate. The remaining six negatives in \(X\) and six zeros are matched, so at most three all-negative pairs occur there (and their number also equals the all-zero triangle count through \(r\)). Thus \(T_q\le12\).

Write \(W_X=\sum_{x\in X}\binom{d_X(x)}2\). The identity \(d_{H\sqcup X_q}(x)=2+\mathbf1_{X_p}(x)-d_X(x)\) uses the old negative row, and \(\sum_{x\in X_p}d_X(x)=24-e(X_p,X_q)-a_p=2+c-a_p\). Summing (2) therefore gives
\[
 \sum_{r\in Z_q}e_P(f_r)=14+c-a_p-2W_X+T_q.
\]
As \(\sum_X d_X=32\) and \(|X|=25\), \(W_X\ge7\) from \(\binom d2\ge d-1\). Thus the four lifts around \(q\) contribute at most \(c-a_p+T_q\).

There is a joint cap substantially better than \(T_q+T_p\le24\):

* Edges inside \(X_p\) have cap \(p\), so none can enter \(T_q\). The symmetric statement holds for \(X_q\) and \(T_p\).
* An edge inside \(F\) has just one physical cap; since \(Z_p,Z_q\) are disjoint, it cannot enter both counts. These edges therefore supply at most \(17-c\) in total.
* An \(F\)–\(X_p\) edge capped by \(r\in Z_q\) uses the edge from its private endpoint \(x\in X_p\) to \(r\). Every such \(xr\) is used at most once, since the third vertex of its triangle is unique. There are \(e(X_p,Z_q)=c-6-a_p\) such available edges: summing the two common neighbors with \(q\) over the eight \(X_p\) sites leaves \(16-(22-c)-a_p\). The symmetric contribution is at most \(c-6-a_q\).

Thus \(T_q+T_p\le5+c-a\). Including the \(20\) companion only once, the joint \(337\) contribution is at most
\[
 (16-c)+(c-a_p)+(c-a_q)+(5+c-a)=21+2(c-a)=45-2e(Z_p,Z_q).
\]
Previously this part used the separate bounds \(8\cdot7+7=63\).

## The raw scalar inequality

With \(S\) the unit \(234\) population and \(U135\) the unit \(135\) population, keep all the other terms of the [previous budget](2026-12-21-135-raw-positive-edge-budget.md):
\[
 E_{\rm raw}\le6U135+38S-48W121+45B-3T_0-2\sum_b e(Z_p,Z_q).
\]
In particular the term \(38S\) is for the **unit** \(234\) lifts only; the \(45B\) term above already includes the \(8B\) lifts from nonunit \(234\) and their companion cell. The independent-positive unit (234) triangle subtraction is unchanged. The raw double-profile census gives \(U135=W135-60W121-6S-9B\) and \(S=W234-16W121-2B\). Substitution gives (1). In particular the improvement covers \(\theta=0\) but does not by itself assert an exclusion from these inventories.

