# A native signed-triangle price for the positive edges of neutral 028

Zhang, Yongxian

The setting is the terminal rank-38 six-type support \(\{016,020,125,127,226,337\}\). In particular there is no original-native 014, by the published six-type reduction. A native field is an actual field in the original zero residue class, not an arbitrary field made eligible in some extension. No restriction on the negative triangles of the 337 fields is needed.

Write \(d_z=3e_z-Ae_z\), \(D_X=\sum_{z\in X}d_z\), and let charge \(a\) mean that \(Af=-4f-2a\mathbf1\). Use
\[
d_x^2=23,\quad d_x\cdot d_y=2-7[x\sim y],\quad f\cdot d_x=7f(x)+2a.
\]
Let \(T=C_{123}-99\) count the true nonstation native 123s, \(E\) their positive-edge incidence, and \(R=693\,a_{486}\) the raw native 028 positive-single edge count. Neutral orientations are both counted; edges in each oriented field are unordered. Let \(R_u\) restrict \(R\) to true signed-unit fields. Let \(J_0,J_1\) be the true native 339s with independent positive triple and with exactly one positive edge, respectively, and \(Q_0\) the native raw 339s with one negative double and two nonadjacent positive singles. Use the [prior edge census](../2026-12-21-last-six-native28-edge/README.md) for the bound \(R-R_u\le26T-6E\).

Let \(P_0\) count the whole positive \(P_3\) components of true native 028 whose path reflection lands in \(J_0\), each component counted once (not twice for its two edges). This is an actual transport flag count. For a true native 028 \(f\), a positive \(P_3\) with physical vertex set \(X\) reflects to \(D_X-f\); the earlier [positive-edge transport](../2026-12-21-native028-positive-edge-high-shell-transport/README.md) proves that both edge caps are negative, and the output is in \(J_0\) or \(Q_0\).

Define \(K\) to count native raw 236 fields with a marked physical edge whose two endpoints have value \(+1\) and whose unique triangle cap has value \(-1\). This is a three-station flag, not total raw or true 236 stock. In the canonical 138-axis atlas,
\[
 K=693\,a_{3660},\quad
 a_{3660}=\bigl(\mathrm{T3},C,\operatorname{canon}(2,36;+1,+1,-1)\bigr)
 =(\mathrm{T3},C,[-7,91,0,2,2]).
\]
There are \(1386\) ordered physical triangles indexed by the position of the ordered positive-endpoint pair and its unique cap, and each unordered positive edge flag has two endpoint orders. This is the literal native sector and has no \(344\) scaling.

**Claim.** One has
\[
 R \le K+26T-6E+6J_0-P_0+2J_1+4Q_0.
\]
With the additional explicit disjoint rebate below, the coefficient of \(E\) can be replaced by \(-9\).

**Proof.** A true oriented native 028 \(f\) with a negative-capped positive edge \(xy\) gives
\[
 g=D_{\{x,y\}}-f.
\]
The cost is \(36+28-2(7+7)=36\), the charge is two, the marked endpoints stay \(+1\), and the cap has value \(-2-(-1)=-1\). Thus the flag goes into \(K\), independently of whether \(g\) is unit. The same marked edge reverses it. In particular, this one injection already counts the two edges of every whole positive \(P_3\); they must not be added on top of \(K\).

The only remaining flags are the isolated positive edges of zero cap (positive triangles do not occur in true 028, and the two caps of a whole positive \(P_3\) are negative). For an edge \(xy\) with zero cap \(z\), the reverse-target field is \(h=D_{\{x,y,z\}}-f\) of charge three and cost 39. It has an isolated positive \(z\) and two zero neighbors \(x,y\), both private among the positive vertices of \(h\): a second positive neighbor of either zero would become \(-2\) in the unit inverse. For a fixed \(h\) and positive \(z\), these two incidences are never reused by another zero-cap edge flag, since the link of \(z\) is a matching. In \(J_0\) there are twelve positive–zero incidences. A productive \(P_3\) marked on the same \(h\) uses both shared incidences of its center, which sees exactly two positives in \(h\) (a third becomes \(-2\) in the inverse). The center determines the two positive endpoints, so no shared incidence is used by another path. Therefore the isolated zero-cap count over \(J_0\) is at most \(6J_0-P_0\). A \(J_1\) has just one isolated positive and its four zero neighbors pay at most two such edges. A \(Q_0\) has two isolated positive singles and each has five zero neighbors (its nine negative neighbors include the negative double), paying at most four such edges total. Literal triangles, Hoffman lifts, and false positive-edge 339s cannot provide the indicated isolated center, as in the cited transport. Hence \(R_u\le K+6J_0-P_0+2J_1+4Q_0\). Add the raw edge correction.

**Optional three-per-edge rebate.** A true native 123 \(h\) with positive edge \(xy\) has negative cap \(z\). Indeed no positive triangle is possible; if \(z\) were zero, \(D_{\{x,y\}}-h\) would be raw native 123 with a negative double at \(z\), excluded by the original 123 classification. Each of \(x,y\) has seven negative neighbors, and their sole shared negative is \(z\); four of the seventeen negatives therefore miss both. Any negative neighbor of \(z\) misses both endpoints: the unique common neighbor of \(x,z\) is \(y\), and conversely. The negative graph of \(h\) has two edges and no path of length two. Indeed a middle negative on such a path would see four positives and each leaf three. The unique cap quota on each leaf edge forces each leaf to see both positives outside the middle's four; the two leaves would then share these two positives and the middle, contradicting the common-neighbor limit. Thus at most one of the four candidate pivots neighbors \(z\). For each of the remaining at least three pivots \(p\), \(g=h+d_p\) lies in \(K\) on the edge \(xy\). The pivot is its unique positive double, so these flags are injective in \((h,xy,p)\). Their edge reflection \(D_{\{x,y\}}-g\) has value \(-2\) at \(p\), disjoint from all true native 028 source flags above. This gives the strengthening \(-9E\).

This is an integer geometry constraint suitable for the independent coordinate replays. By itself it is not an exclusion of the six-type face. In particular the always-valid inequality with \(-6E\) should not be specialized to \(P_0=3J_0\) without a separate argument or a constraint imposing that equality in the particular case.


## A direct-atlas zero-incidence price

Define \(S\) to count native raw339s with a marked physical induced path, whose two nonadjacent endpoints are positive singles and whose center is zero. Thus
\[
 S=8316\,a_{2837},\qquad
 a_{2837}=(\mathrm{T2},C,\operatorname{canon}(3,39;+1,0,+1))
         =(\mathrm{T2},C,[-6,72,2,1,2]).
\]
There are \(99(\binom{14}{2}-7)=8316\) unoriented physical paths counted by their center. The atlas counts the two endpoint orders equally.

In a \(J_0\) field let \(n_j\) count zeros seeing exactly \(j\) positives. Write \(A=\sum_{J_0}n_3\), \(B=\sum_{J_0}n_2\), and let \(M\) count positive pairs of \(J_0\) for which both common neighbors are zero. Write \(S_1,S_Q\) for the contribution to \(S\) from \(J_1,Q_0\). Literal triangles, one-positive-double fields and false fields with two adjacent positives do not contribute. Consequently
\[
S=B+3A+S_1+S_Q.
\]
The true \(J_1\) positive edge always has a negative cap: subtracting its two endpoint stations gives native 123, and a zero cap would give a positive double there, excluded by absence of native 014. Thus any shared zero in \(J_1\) sees its isolated positive and exactly one endpoint of the edge. An isolated-edge zero-cap inverse uses two private zero incidences, so the total isolated-edge zero-cap payment \(I_0\) obeys
\[
 I_0\le 6J_0-B-\tfrac32 A+2J_1-\tfrac12 S_1+4Q_0-2S_Q.
\]
For \(J_0\), this just removes the \(2n_2+3n_3\) shared incidences from twelve. In \(J_1\) it removes \(S_1\) from the four zeros at the isolated positive. In \(Q_0\), let \(r\) be the unique negative double. It has no negative neighbors, since its neighbor sum equals two, exhausted by its two positive singles. In the link of each positive, the mate of \(r\) is therefore a private zero. If the two positives also have a common zero, it misses \(r\) (an edge between the two common neighbors would have two triangle caps) and is different from those two mates. At each positive at most three of its five zeros then remain available, paying at most one inverse, not two. This gives the claimed \(4Q_0-2S_Q\).

Here are three disjoint uses of the same nonnegative common-neighbor slots of true native123s:
* An \(A\)-flag is a positive independent triple \(P\) of \(h\in J_0\) and their common zero \(z\). Put \(X=P\cup\{z\}\), an induced three-leaf star. Then \(g=D_X-h\) is native charge one, cost \(74+39-2\cdot45=23\). Its leaves are still positive, and its center is zero with these exactly three positive neighbors. Every new positive outside \(X\) was an \(h\)-negative missing \(X\); thus the three marked positives are all isolated in \(g\). The flag is read back from \(g,z\) and spends the three slots of its three leaf pairs at the degree-three zero \(z\).
* An \(M\)-flag in \(h\in J_0\) gives an induced square \(X\) on its two marked positives and their two common zeros. The latter are nonadjacent, since an edge between them would have both positives as caps. The output \(g=D_X-h\) is native charge one, cost \(60+39-2\cdot38=23\). The old zeros are now isolated positives, while the old positives are common zeros with exactly two positive neighbors in \(g\); any new positive outside the square was an \(h\)-negative missing the square. The marked pair of new positives recovers their two common neighbors and the original \(h\). It spends two slots at degree-two zeros; none is of the preceding degree-three kind.
* An \(S_1\)-flag in \(h\in J_1\) writes its positive edge as \(xy\), its isolated positive as \(w\), and the marked zero as \(z\), adjacent to \(x,w\). It misses \(y\), since the cap of \(xy\) is negative. Now \(X=\{y,x,z,w\}\) induces \(P_4\), and \(g=D_X-h\) is native charge one, cost \(74+39-2\cdot45=23\). The ordered values on that path are \((+1,0,+1,+1)\), so \(zw\) is the sole positive edge in the true \(g\). This flag spends the slot at the common zero \(x\) of the unordered pair \(\{y,z\}\). One endpoint \(z\) belongs to the sole positive edge of \(g\), while \(y\) does not; this uniquely orders the pair, and the mate \(w\) on that sole edge and the marked common zero \(x\) recover the old path and field. There is no hidden choice of orientation, of edge, or of endpoint. These slots do not meet the first two families, which use pairs of isolated positives.

For a true 123 with \(e\in\{0,1\}\) positive edges, its negative shore has \(1+e\) edges and \(d_P(n)=2+d_N(n)\). Its fifteen positive pairs have total common-neighbor budget \(30-e\); negative vertices already consume at least \(21+4e\). There are therefore at most \(9-5e\) nonnegative slots. In particular the \(S_1\) incidence is **at most four per positive-edge 123, and zero per independent-positive 123**, not twice that number. Jointly,
\[
3A+2M+S_1\le 9T-5E .
\]
Combining with the earlier reflection and the stronger \(-9E\) rebate gives the new direct-atlas row with no hidden productive-path variable:
\[
\boxed{\;2R\le 2K-2S+12J_0+4J_1+8Q_0+61T-23E.\;}
\]
Indeed replace \(B\) from the formula for \(S\) and use
\(I_0\le 6J_0+2J_1+4Q_0-S+(3A+S_1)/2-S_Q\).

For a second joint row, keep \(M\) before the last slot simplification in the prior [strong native236 price](../2026-12-21-last-six-native339-Hoffman-prices/edge-prices.md). Namely, with \(G\) the genuine native236 stock,
\(R\le3G+9J_0+M+2J_1+6Q_0+26T-6E\) and
\(G=C_{236}-693-17T-3J_0-J_1-2Q_0\).
Adding to the present \(K\) price and now using the same joint budget once, rather than using separate full budgets on \(M,A,S_1\), gives
\[
\boxed{\;4R\le 2K-2S+6(C_{236}-693)+12J_0+2J_1+8Q_0+11T-35E.\;}
\]
These are physical necessary rows across the whole six-type face, independent of \(H=C_{222}\) and independent of the 337 triangle profiles. Any numerical improvements obtained after imposing them are separate optimization results.


## Sharper direct rebate from the same raw 236 count

The apparent losses \(3A/2\) and \(S_1/2\) in the direct-atlas row can be paid entirely within \(K\). This produces a more useful inequality without any hidden productive-path variable:
\[
\boxed{\; R\le K-S+6J_0+2J_1+4Q_0+26T-9E.\;}
\]

Indeed a triple-zero flag \(h\in J_0\), with zero \(z\) and three positive leaves, supplies six \(K\)-flags which do not arise from true 028. For distinct ordered leaves \(p,q\), use \(u=h-d_p\) and mark the edge \(zq\). Its endpoints are \(+1\) in \(u\). Its actual triangle cap \(t\) misses \(p\), since otherwise the edge \(tz\) would have two common neighbors \(p,q\); it also misses the third leaf by the same reasoning. The star's true native123 reflection, proved above, forces \(h(t)=-1\), since \(t\) touches exactly the two marks \(z,q\) in the star. So \(u(t)=-1\) and the flag is in \(K\). The inverse edge reflection is \(D_{\{p,z,q\}}-h\), whose value at the third positive leaf is \(-2\), and hence is not a true 028.

Likewise an \(S_1\) flag (the notation \(y-x-z-w\) above) supplies \(u=h-d_w\) with marked edge \(xz\). Its physical cap \(t\) misses \(w,y\), by the triangle quota on \(tz,tx\) respectively, and lies outside the marked path. The unit \(123=D_X-h\) from the marked \(P_4\) forces \(h(t)=-1\). This gives a \(K\)-flag whose inverse \(D_{\{w,x,z\}}-h\) has value \(-2\) at \(y\). In each flag of both constructions, \(u\) has exactly one negative double and no positive double, the pivot is its negative double, and exactly one endpoint of the marked edge sees the pivot. This distinguishes the zero center of the old path and recovers all markings. The recovered 339 distinguishes \(J_0\) from \(J_1\), so the two rebate stocks are disjoint. They also miss the positive-double three-per-edge rebate, which has the other double sign. Thus subtract at least \(6A+S_1\) from \(K\) used for true 028. Combining this with the previous zero-incidence bound makes the remaining \(A,S_1,S_Q\) coefficients all nonpositive.

