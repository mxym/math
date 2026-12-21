# Native N12 images supply a disjoint raw040 stock

Zhang, Yongxian

Assume absence of genuine 026 and that every genuine 337 has triangle-free negative shore. Write \(B\) for the positive-charge 337 count and \(G040\) for the oriented raw neutral norm-40 count. Let \(F\) be the number of distinct genuine unit135s \(f=b+1_C\), with \(C\) an actual original-native Hoffman 22-coclique avoiding the positives of \(b\) and containing twelve of its negatives. This counts actual \(f\)'s, not flags \((C,b)\). If there are two inverse blocks, use either one in the geometric proof; the output uses only \(f\).

## The new vectors, and their two signs

Put \(d_x=(3I-A)e_x\). For each \(f\) and each of its twelve positive sites \(x\), take \(w=f-d_x\). By the station formula \(w\) is neutral of cost \(35+23-2(7+2)=40\). Its only negative double is \(x\), every neighbor of \(x\) has nonnegative value, and its positive doubles are exactly the \(f\)-positive neighbors of \(x\). Thus \(x\), and then \(f=w+d_x\), are recovered from the literal output. Write \(\mathcal W\) for the resulting \(12F\) distinct oriented vectors.

The positive shore of \(f\) consists of ten sites from \(C\) and the two original nonadjacent positive roots \(p,q\) of \(b\). The ten are independent, and no one of them sees both roots: a common neighbor of the roots is negative in \(b\), by no026. By the all-rank [135 positive-path theorem](2026-12-21-135-positive-paths-337.md) the positive degree is at most two. Thus the only nonisolated components are two possible stars, each an edge or a three-site path, centered at \(p,q\); in particular there is no positive four-path. Every positive edge has a negative cap in \(f\) even without the assumption on negative triangles: its cap in \(b\) must be negative since an original positive root cannot lie on a triangle with two zeros under no026; the cap cannot lie in \(C\), being adjacent to the edge's \(C\)-endpoint. The 135 negative shore is a subset of the 337 negative shore.

It follows that \(w\) has neither a negative-single nor a positive-single triangle. Its negative singles are a subset of the negative shore of \(f\). A positive single is either an old \(f\)-positive site missing \(x\) or an old \(f\)-zero neighbor of \(x\). A positive-single triangle cannot have two of these new sites: their edge would have unique cap \(x\), which is not a positive single. Nor can it have exactly one: the new site would be the zero cap of an old positive edge of \(f\). With no new site the positive triangle was already forbidden in \(f\).

If \(w=f-d_x\in-\mathcal W\), the reverse has a unique negative double, so \(w\) has exactly one positive double \(y\). This is the unique old positive neighbor of \(x\), and the reverse source is \(f'=d_x+d_y-f\). If \(y\) had another positive neighbor \(z\), that site would be at most \(-2\) in \(f'\), contradicting that the reverse source is unit. Thus \(xy\) is an isolated positive edge of \(f\). There are at most two such edges, and at most two choices of \(x\) per edge. Consequently
\[
 |\mathcal W\cup(-\mathcal W)|=24F-|\mathcal W\cap(-\mathcal W)|\ge20F .
\]
More precisely the loss is at most twice the sum, over \(f\), of its number of isolated positive edges. No injectivity between the two signs is assumed.

## Literal disjointness from the preceding 58B and 86B unions

Use the actual oriented vector families in the [58B census](2026-12-21-theta0-unused-prism-face-raw040-58B.md) (with no121) and the [86B census](2026-12-21-theta0-L0-pnz-raw040-86B.md) (with \(L=0\) instead). Neither sign of \(\mathcal W\) meets their triangle-flag groups, as proved above. It suffices to check \(\mathcal W\) against both signs of their companions and PNZ halos; their respective unions are sign-invariant.

* A forward companion marked at a near-zero site has two negative doubles. A forward companion marked at a common negative has its sole negative double adjacent to the two old roots, both negative singles. A forward halo has its sole negative double adjacent to the negative-single corner of the halo. All three patterns are incompatible with \(w\).
* For a reverse companion collision write \(w=-\bigl(g-d_z\bigr)\), where \(g=b-d_p-d_q\) is the ordinary 337 companion, its positive set is \(K\), and \(z\in K\). The coordinate \(x\) is a positive double of \(g-d_z\), so \(x\) is a \(K\)-neighbor of \(z\). Thus \(f=d_x+d_z-g\). For clarity, put \(j=d_{P_f}(x)\), the number of positive doubles in \(w\). If \(j=0\) there is no collision: every forward companion has a negative double. If \(j=1\), the old \(z\) must be one of the two common negatives since only they give just one negative double. The **exact inverse** in the [135 positive-path theorem](2026-12-21-135-positive-paths-337.md) then requires an isolated common-negative–near-zero \(K\)-edge and gives a positive three-path with a zero-capped edge. If \(j=2\), the old \(z\) is a near zero, and the same exact inverse gives either that common-negative–near-zero case or an isolated cross-deck edge with far-negative cap, which produces a whole positive four-path. (A same-deck edge cannot meet both old roots.) Both kinds of \(135\) contradict the conditions on an \(F\)-source.
* For a reverse halo collision write \(w=-(b-D_T)\) with old PNZ triangle \(T=\{p,z,n\}\) (respectively positive, zero, negative). The only possible positive double in the forward halo is the other old root \(q\), and occurs just when \(n\) is a common negative; see the [PNZ halo inventory](2026-12-21-337-040-pnz-halo-inventory.md). Thus \(x=q\) and \(f=D_T+d_q-b\). The sites \(z,n,q\) all have \(f\)-value \(+1\) (the zero \(z\) belongs exclusively to the deck of \(p\)), but the cap \(p\) of the edge \(zn\) has \(f\)-value zero because the old roots are nonadjacent. This also contradicts the \(F\)-source condition.

The [spread's additional \(6B_+\) vectors](2026-12-21-native-Hoffman-spread-positive-040-135.md) are true unit040s, and therefore disjoint from both new signs.

Thus on the graph-wide no026/no121, triangle-free branch,
\[
 G040\ge58B+20F .
\]
On the graph-wide \(L=C339-231-22C222=0\), no026, triangle-free branch (without needing no121),
\[
 G040\ge86B+20F ,
\]
and with an actual native Hoffman four-spread the old \(6B_+\) term still adds. These are genuine combined stock requirements, not exclusions. On the final rank-38 six-support face the [graph-wide 135-or-native339 alternative](2026-12-21-no-native-hoffman-global-extra-and-135/README.md) therefore yields the further necessary rows
\[
 G040+6400L\ge58B+211960,\qquad
 G040+8000L\ge\max(58B+243640,\ 60B+3086).
\]
The \(L=0\) specialization on that six-support face has \(H\in\{4,5,6\}\) and \(F\ge12602H/2\); hence \(G040\ge86B+126020H\) there. These last numerical prices do not suppose an actual four-spread.
