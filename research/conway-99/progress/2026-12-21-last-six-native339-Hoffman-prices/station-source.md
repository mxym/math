# A disjoint native norm-42 stock from nonstation 123s

Zhang, Yongxian

Work on the rank-38 last-six face, with no condition on the negative-triangle count of any 337. Let \(T=C123-99\) be the number of actual nonstation native unit123s, and \(E\) their positive-edge total. The native unit123s in this count have either zero or one positive edge, by [the native unit028 inventory and its unit123 inverse](../2026-12-21-last-six-native28-unit/README.md); their negative edge count is \(1+e(P)\), by the affine row equations. In particular exactly \(E\) have a positive edge. We count **both signs** of native neutral norm-42 vectors.

**Claim.** There are at least \(132T-106E\) additional such vectors that are disjoint from each of the following three previously used physical stocks: (1) all \(f+d_u-d_v\) with \(f\) a native **unit**028, \(u\in N_f,v\in P_f\), \(uv\) a nonedge; (2) the \(2310H\) Hoffman vectors; and (3) all vectors with a coordinate of absolute value at least three.

## Construction, inverse, and disjointness

For an actual native unit123 \(h\), choose two distinct isolated positive sites \(x,i\); they are nonadjacent. Put \(f=d_x-h\). This is native neutral of norm \(23+23-2(7+2)=28\), has its sole double at \(x\) with value \(+2\), and is unit elsewhere because \(x\) has no \(h\)-positive neighbor. The positive-single shore \(P(f)\) is exactly the \(h\)-negative sites missing \(x\), so has size \(17-6=11\). The site \(i\) has \(f(i)=-1\).

Choose \(j\in P(f)\) isolated in \(P(f)\) and missing \(i\). Thus \(j\) misses both \(x\) and \(i\). Set
\[
y=f+d_i-d_j = d_x+d_i-d_j-h.
\]
This is neutral native, of norm \(28+42-28=42\). Its two positive doubles are exactly \(x,i\): both pivots give the stated values at \(x,i,j\), and every other new positive double would require an \(f\)-positive neighbor of \(j\), contrary to isolation. No coordinate of \(y\) has magnitude above two. Any negative double other than \(j\) was a negative single of \(f\) adjacent to \(i\). Since \(i\) is isolated in \(P(h)\), the only such old negative single of \(f\) is an \(h\)-zero neighbor of \(x\) (inspect \(f=d_x-h\)); thus every such negative double is a common neighbor of \(x,i\). In particular \(j\) is the **unique** negative double missing both positive doubles, and \(y\) recovers \(j\), the unordered pair \(\{x,i\}\), and \(h=d_x+d_i-d_j-y\). There are at most two original flags per \(y\), from the two possible orders of \(x,i\).

A true 028 inverse in stock (1) would have to select one positive double and one negative double as its nonadjacent pivots. If it selects \(j\), the unselected positive double misses \(j\), so it cannot be lowered to a single in the inverse. If it selects another negative double, the unselected \(j\) misses either selected positive double, so it cannot become a single. Thus no true inverse exists. For stock (2), the two positive doubles of \(y\) are nonadjacent; in the opposite sign case, if \(y\) has two negative doubles, one is \(j\) and the other misses \(j\) because it was created at a site adjacent to \(i\) **and missing \(j\)**. If there are three negative doubles they cannot be the Hoffman class either, in which each sign has at most two doubles. The single-double Hoffman stock has no opposite-sign doubles at all. This proves disjointness from both orientations of stock (2). The magnitude bound proves disjointness from (3).

The constructed \(y\)'s are also disjoint from their own negatives. Otherwise \(y\) would have two negative doubles, namely \(j\) and another adjacent to both \(x,i\). Neither \(x\) nor \(i\) then misses both negative doubles, while any sign-reversed construction requires one positive double of \(y\) to miss both. Hence we can multiply the oriented forward stock by two, canceling the maximum multiplicity of two from the order of \(x,i\).

## Lower bound for the flags

Write \(e=e(P(h))\). An isolated \(h\)-positive vertex \(i\) sees six \(h\)-negative vertices. For the ordered isolated pair \(x,i\), let \(c_{xi}\) count the common \(h\)-negative neighbors. At most \(6-c_{xi}\) of \(P(f)\) see \(i\). Its induced graph is a subgraph of the \(h\)-negative graph, with at most \(1+e\) edges. Therefore at least \(11-2(1+e)-(6-c_{xi})\) candidates \(j\) are good.

* If \(e=0\), all six positives are isolated, giving \(30\cdot3\) plus \(\sum_{x\ne i}c_{xi}\). On the 17 negative sites the positive-neighbor sum is 36. From \(\binom{k}{2}\ge2k-3\), the unordered pair sum is at least \(2\cdot36-3\cdot17=21\), so there are at least 132 flags per field.
* If \(e=1\), use the four isolated positives, giving \(12\cdot1\) plus \(\sum_{x\ne i}c_{xi}\) over these four. Their total incidence to the negative shore is 24. From \(\binom{k}{2}\ge k-1\) the unordered pair sum is at least \(24-17=7\), giving at least 26 flags per field.

The total is \(132(T-E)+26E=132T-106E\). The signs and inverse bound proved above establish the claim. As a disjoint-inventory inequality, this can strengthen the total old nonedge/Hoffman/magnitude-three price to
\[
C042\ge140I-6R_{\rm unit}+2310H+8316+284T-106E
\]
when combined with the general old-stock estimate and the exact magnitude-three count \(8316+152T\). Here \(I\) is the true oriented native 028 count and \(R_{\rm unit}\) its positive-edge total; replacing \(R_{\rm unit}\) by the raw positive-single edge count is safe but weaker. No separate contribution from any other three-double stock is included.

