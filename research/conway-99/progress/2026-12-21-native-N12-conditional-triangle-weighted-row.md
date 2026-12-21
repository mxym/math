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

