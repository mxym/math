# A Hoffman–triangle weighted row for actual N12 flags

Zhang, Yongxian

In an SRG(99,14,1,2) with no genuine 026, let \(b\) be a genuine 337 with roots \(p,q\) and let \(C\) be any actual Hoffman 22-coclique containing twelve of its negatives and neither positive. Put \(f=b+1_C\), a unit135, and write \(e_i=d_{P(f)}(i)\) for the positive degree of \(i\in\{p,q\}\). These two degrees are at most two by the [135 positive-path theorem](2026-12-21-135-positive-paths-337.md). Let \(\theta\) count the negative triangles of \(b\). Then the number of triangles of \(b\) with two negatives and one zero that meet \(C\) is at least
\[
 24+\#\{i\in\{p,q\}:e_i=0\}-2\theta.
\]
The geometry uses neither rank nor original-native eligibility.

Indeed the twelve old negative sites in \(C\) are independent, and each has \(2+d_P(v)\) negative neighbors. Their incident negative edges are therefore distinct and number \(24+(4-e_p)+(4-e_q)=32-e_p-e_q\), because an outside point has four \(C\)-neighbors and the other \(C\)-neighbors at the roots are exactly the newly positive leaves. At old root \(i\), no zero–zero axis is possible under no026, so its ten negative and four zero neighbors give exactly three matched negative–negative edges. Among these, at most \(\min(3,4-e_i)\) meet the old negative sites in \(C\). Subtracting positive caps therefore leaves at least \(24+\#\{i:e_i=0\}\) edges. A negative cap can use at most two of these edges in each old negative triangle (at most one corner lies in \(C\)). Each remaining edge has a zero cap and gives a distinct wanted triangle. No other use of \(\theta\) is made.

## True joint-angle normalization

For an original-native \(C\), put \(s=(-b(C)-4a)/7\) on an arbitrary charge-\(a\) field \(b\). For an actual triangle \(T\) put \(r=b(T)\). There are exactly 154 triangles that meet \(C\) and 77 that miss: each of its 22 sites lies on seven, and they are independent. In every fixed \((a,t,s)\) shell, each field has
\[
 \sum_{T:T\cap C\ne\varnothing} r=-56a-21s,\qquad
 \sum_{T:T\cap C=\varnothing} r=-21a+21s.
\]
The first identity follows because \(7b(v)+(A b)_v=3b(v)-2a\) counts these sums at each \(v\in C\); the second subtracts from \(7\sum b=-77a\).

Under no026 the seven-color 337 census gives the exact whole population of \(r=-3,-2,-1,0\) over the 231 physical triangles, for each specified 337:
\[
 (\theta,\ 39-3\theta,\ 153+3\theta,\ 39-\theta).
\]
Thus for each fixed \(C\)-angle, the **averaged** joint-angle counts on \(T\cap C\ne\varnothing\) and \(T\cap C=\varnothing\) must be weighted by 154 and 77 respectively when imposing these histogram identities. No independence of the two angles or pointwise equivalence of the triangles is assumed.

In particular if \(M_C\) denotes the actual \(s=0\) N12 count, then on the last-six face the additional necessary joint row is
\[
 154\,\overline{G337}_{\,|T\cap C|=1}(s=0,r=-2)
 \ \ge\ 24M_C-2\Theta_{C,0},
\quad \Theta_{C,0}=\sum_{b:\,s=0}\theta(b).
\]
One may retain the nonnegative extra number of isolated-root flags of the associated unit135s. When all negative 337 shores are triangle-free the correction is zero. This is a geometric row on actual flags, not a bound from a numerical feasibility test.

## Exact prism sectors when the extra native339 stock is empty

In an induced \(3\times3\) rook grid \(Q\), every vertex has four neighbors within \(Q\). Counting pair/common-neighbor incidences for its nine vertices gives \(2\binom92-18=54\) possible witnesses, all used by the nine internal vertices' \(9\binom42=54\) witnesses. No outside point sees two grid sites. As there are exactly ninety boundary edges, each of the ninety outside sites sees exactly one. An actual Hoffman coclique \(C\) therefore meets every grid in exactly two points: if \(m=|Q\cap C|\), counting the \(Q\)-to-\(C\) contacts from the two sides gives \(4(9-m)=4m+22-m\), and hence \(m=2\). The two sites lie in distinct rows and columns.

If \(L=C339-231-22C222=0\), each prism closes to its unique grid by the [native prism map](2026-12-21-theta0-L0-pnz-raw040-86B.md). Write \(s\) for the fixed \(C\)-angle of a native339 and \(r=b(T)\) for the fixed triangle \(T\). A native339 with \(r=-3\) is necessarily a literal \(D_U\) of a disjoint triangle \(U\) forming a prism with \(T\): the Hoffman-positive-double template gives \(r\ge-2\), while for literals disjointness gives \(r=-e(U,T)\) and a one-point intersection gives \(r=-1\). Also its \(C\)-angle is \(s=-|C\cap U|\). Hence the joint \(r=-3\) sector with \(C\cap T=\varnothing,s=0\) is empty. In each grid there are exactly four **ordered** face pairs in each of the other three \((|C\cap T|,s)\) sectors \((0,-1),(1,-1),(1,0)\): in each of the row and column partitions, two triangles hit \(C\) and one misses it. Since a prism has a unique closing grid, the resulting exact averaged shell constraints for each fixed actual \(C\) are
\[
 77\,\overline{C339}_{\,|C\cap T|=0}(s=-1,r=-3)
 =154\,\overline{C339}_{\,|C\cap T|=1}(s=-1,r=-3)
 =154\,\overline{C339}_{\,|C\cap T|=1}(s=0,r=-3)
 =4G_{\rm grid},
\]
where \(G_{\rm grid}\) counts physical induced grids, not marked prisms. The two-root angle interpretation uses original-native \(C\); the grid intersection statement itself does not require rank or native eligibility.
