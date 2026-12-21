# A third-moment cap for the entire unit anticomplete angle box

Zhang, Yongxian

On the rank-38 last-six support of the [actual native 339 low-angle partner proof](2026-12-21-native339-low-angle-partners.md), fix a true unit original-native \(339\) field \(h\) and two actual anticomplete positive pairs \(A,B\) of its low-angle partners. The entire oriented box (the source with positive pair \(A\) in each pair) has size at most **16 for nonliteral \(h\)** and **15 for literal \(h\)**. There is no restriction to a single signed source residue. On the all-\(\theta=0\) branch literal \(h\) has no low-angle partners, as before.

Let \(Z\) be the 60 zeros of \(h\). For every source take the sign vector \(\sigma_i\) there, positive on the source's negative sites. The proof just cited shows that all distances are \(20,28,32\) on the last-six face and all pairs at distance at least 28 form a matching. Consequently their Gram matrix is
\[
 40 I+20J-16 A_{28}-24 A_{32},
\]
where the two adjacency matrices mark the two high-distance types. After subtracting \(20J\), it is a direct sum of one- or two-dimensional blocks, each with minimum eigenvalue at least 16. Thus the sign vectors are linearly independent. Their differences are supported on \(Z\) and killed by \(A_Z+4I\), so if the box has size \(k\) then
\[
 k-1\le \dim \ker(A_Z+4I).
\]

Write \(e=e(P_h)\), so \(e=0,1\) for nonliteral \(h\) and \(e=3\) for literal \(h\). Put \(M=A_Z+4I\), which is positive semidefinite. The \(h\)-row on \(Z\) gives \(\sum_Z d_Z=456+8e\). Hence
\[
 \operatorname{tr}M=240,\qquad
 \operatorname{tr}M^2=1416+8e,\qquad
 \operatorname{tr}M^3=9312+96e+6t_3(Z)\ge9312+96e.
\]
The whole graph's adjacency spectrum is \(14^1,3^{54},(-4)^{44}\). By interlacing after deleting 39 sites, positions 2 through 16 of \(A_Z\)'s spectrum are all 3. Thus \(M\) has fifteen designated eigenvalues 7 as well as its largest eigenvalue \(\lambda\), where the constant-vector Rayleigh quotient gives \(\lambda\ge(696+8e)/60>7\). All other eigenvalues are at most 7.

For nonliteral \(h\), suppose the other positive eigenvalues are at most \(r=28\) in number; pad their list with zeroes to length \(r\). Their mean and squared deviation sum are
\[
 \mu=(135-\lambda)/r,\qquad
 V=681+8e-\lambda^2-r\mu^2\ge0.
\]
Since each such eigenvalue \(x\le7\),
\[
 \sum x^3\le r\mu^3+(2\mu+7)V
\]
by expanding about the mean and using \((x-\mu)^3\le(7-\mu)(x-\mu)^2\). On the other hand their cubic sum is at least \(4167+96e-\lambda^3\).

The resulting necessary difference
\[
 F(\lambda)=4167+96e-\lambda^3-r\mu^3-(2\mu+7)V
\]
would have to be nonpositive. The following entirely rational bounds contradict it:
\[
\begin{array}{c|c|c|c|c}
e&r&L&V(L)&F(L)\\\hline
0&28&59/5&-8/25&17984/125\\
1&28&37/3&-32/63&53792/1323\\
\end{array}
\]
Indeed \(V\) decreases in this region, so \(\lambda<L\). Furthermore 
\[
 F'(\lambda)=(\lambda-\mu)(14-3\lambda+\mu)+2V/r<0
\]
through the appropriate interval from the Rayleigh lower bound to \(L\): here \(\lambda\ge58/5\), \(\mu\le 23/5\), \(r\ge27\), and \(V\le705\), making the first term at most \(-7(81/5)\) and the second at most \(1410/27\). Therefore \(F(\lambda)>F(L)>0\), impossible. Including the fifteen designated eigenvalues and the Perron eigenvalue gives \(\operatorname{rank}M\ge45\) for nonliteral \(h\), and hence a box of size at most 16.


For a literal \(h=D_T\), its zero set \(Z\) is the 60 sites missing the triangle \(T\), and the induced graph there is 8-regular, so \(\lambda=12\) exactly. There are 36 sites in the three 12-vertex wings of \(T\). Each wing site meets one vertex in each of the other two wings, by the two common neighbors it has with each other corner of \(T\). Thus there are 36 cross-wing edges. A near triangle among these wings uses different wings and gives a prism with \(T\); let \(P\le12\) count them. Each of the other \(36-3P\) cross-wing edges has a far cap (the unique same-wing edge at a near site is already capped on \(T\)). Thus there are \(36-3P\) triangles with two near and one far vertex. Each far vertex has six near neighbors, giving 360 near–far edges in all; counting them by their triangles gives \(144+3P\) triangles with one near and two far vertices. The 240 far–far edges then give \(t_3(Z)=32-P\ge20\).

If the remaining spectrum after the fifteen 7's and Perron had rank at most 29, take \(r=29\), \(\mu=123/29\), \(V=1140/29\). The same cubic bound would require
\[
 4455+120-12^3-29\mu^3-(2\mu+7)V\le0,
\]
whereas the left hand side is \(21600/841>0\). Thus the literal case has rank at least 46 and box size at most 15.
