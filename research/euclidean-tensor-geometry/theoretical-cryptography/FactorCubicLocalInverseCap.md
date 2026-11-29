# A cubic signed graph realizes the local bulk-edge inverse obstruction

Let \(b=2\sqrt2\). There is an explicit infinite family of finite simple connected **bipartite cubic graphs with edge signs \(\pm1\)**, signed adjacency \(H\), and two marked vertices \(o,v\) in the same graph, with a parameter \(R\to\infty\), such that

* their signed rooted balls out to radius \(\lfloor R/2\rfloor-1\) are isomorphic to the corresponding all-positive cubic tree ball;
* \(bI-H\) is positive definite with least eigenvalue \(\Theta(R^{-3})\), and the spectral mass of the largest eigenvalue of \(H\) at \(o\) is \(\Theta(R^{-3})\);
* the two inverse diagonal entries at the **same** shift \(b\) differ by a positive absolute constant for all sufficiently large \(R\).

For a graph of order \(N\) here, \(R=\Theta(\log N)\). The whole spectrum lies in \([-b+\lambda,b-\lambda]\) for the same gap \(\lambda=\Theta(R^{-3})\) by bipartiteness. Thus [the earlier moment-only obstruction](FactorUniformHighGirthInverse.md), at the constant-error transition scale, can occur on actual uniformly weighted cubic signed adjacency matrices, with identical local rooted information and even the same finite matrix. This does **not** realize the graph family under a growing *global* girth promise: the caps below have four-cycles, intentionally placed outside the two rooted balls. Nor is this a computational lower bound for a general algorithm given a full graph or succinct circuit description, or a separation involving \(\mathsf P\) or \(\mathsf{BQP}\).

## 1. Two cubic trees and signed paired tunnels

For an integer \(L\ge1\), choose \(R\) as specified in Section 3. Take copies \(A,B\) of the depth-\(R\) rooted cubic tree: the root has three children, other internal vertices have two, and all leaves are at depth \(R\). Pair the leaves into sibling pairs within each copy. Corresponding sibling pairs in the two copies will be called a pair of tunnel units. All original tree edges have sign \(+1\).

In each tunnel unit, view its two leaves as level \(0\), and add two vertices at each level \(1,\ldots,L\). Connect adjacent levels by a positive matching: in copy \(A\) join equal member indices, and in copy \(B\) join opposite member indices. For each level \(j\ge1\) add a side vertex \(w\), joined to the two member vertices at that level with respective signs \(+1,-1\). For corresponding units in the two copies, make a positive matching between their side vertices of equal level. Also add a positive matching between the two units' level-zero vertices using equal member indices; at level \(L\) add a positive matching between the two units' level-\(L\) vertices using opposite member indices.

All vertices have degree three: level zero has a tree parent, one longitudinal neighbor, one horizontal cross-copy neighbor; interior tunnel members have two longitudinal neighbors and one side neighbor; terminal members instead have one longitudinal, one side and one cross-copy neighbor. Side vertices have two member neighbors and one cross-copy side neighbor. The graph is simple, connected, and bipartite. To see bipartiteness, color the two tree roots oppositely, alternate along tree and tunnel levels, and color each side vertex oppositely to its local members. Every cross-copy matching is between opposite colors. The signs do not enter the coloring. The terminal cross-matching and the two side vertices give a length-four cycle, so the global girth is exactly four.

There is an orthogonal splitting into member-symmetric and member-antisymmetric sectors. For every two-member level, use normalized vectors \((1,1)/\sqrt2\) and \((1,-1)/\sqrt2\). Former tree internal vertices lie in the symmetric sector, since each parent has equal input to its two leaf children. The longitudinal matchings act as \(+1\) on symmetric modes and as \(+1\) in copy \(A\), \(-1\) in copy \(B\) on antisymmetric modes. Side links act only on the antisymmetric modes, with coefficient \(\sqrt2\). At the level-zero and terminal cross-copy matchings the symmetric mode always has cross coefficient \(+1\); the antisymmetric mode has, respectively, \(+1\) and \(-1\).

Thus the symmetric sector has two identical-copy trees, with equal branches each extended by a path of length \(L\). Split it further into copy-even and copy-odd sectors \(\sigma=+1,-1\). In either sector the normalized sibling mode has a diagonal entry \(\sigma\) at level zero of its tunnel, and the last tunnel vertex also has diagonal \(\sigma\); all longitudinal path bonds equal \(1\). A former parent has bond \(\sqrt2\) to its collapsed symmetric leaf pair. All these statements are identities in a unitary decomposition; the physical graph had no loops and had only \(\pm1\) edges.

The entire antisymmetric sector is a direct sum of identical paired-tunnel blocks: no such mode reaches a main tree's parent. A marked main-tree internal vertex in copy \(A\) has squared norm \(1/2\) in each copy-even and copy-odd sector, with the same location in each reduced tree, and has zero projection on the antisymmetric sector.

## 2. The antisymmetric sectors are uniformly below the required edge

In one such block write \(P\) for the unit-weight path adjacency on the \(L+1\) longitudinal indices \(0,\ldots,L\). On the two copies let \(Z=\operatorname{diag}(1,-1)\) and let \(X\) interchange \(A,B\). The member block has longitudinal part \(Z\otimes P\), cross matching \(+X\) at index zero and \(-X\) at index \(L\). The side block is \(X\) at every side level \(1,\ldots,L\), connected by \(\sqrt2\) to the corresponding member subspace, with no side vertex at zero. In the Schur complement of \(bI-H\), eliminating the side block subtracts
\[
        2(bI-X)^{-1}=\alpha I+\beta X,\qquad
        \alpha=\frac{4\sqrt2}{7},\quad \beta=\frac27
\]
at those levels. At zero the present \(+X\) is bounded above by \(\alpha I+\beta X\), since \(\alpha>1-\beta\). Thus the member effective matrix at \(b\) is bounded above by
\[
     T+\big(-X\big)\otimes|L\rangle\langle L|,\qquad
     T=\alpha I+Z\otimes P+\beta X\otimes I.
\]
Write \(s=b-\alpha=10\sqrt2/7=\sqrt{4+\beta^2}\). The two non-scalar terms in \(T\) anticommute, so \(A_0=bI-T\) is positive definite with least eigenvalue
\(s-\sqrt{\|P\|^2+\beta^2}=\Omega((L+2)^{-2})\), using \(\|P\|=2\cos(\pi/(L+2))\).

For the terminal addition it suffices to keep the positive projector onto \(u=|X=-1\rangle\otimes|L\rangle\), discarding the negative part. Since
\[
 A_0^{-1}=(sI+Z\otimes P+\beta X\otimes I)
                         \big(I\otimes(4I-P^2)^{-1}\big),
\]
one has
\[
  \langle u,A_0^{-1}u\rangle
    =(s-\beta)\langle L|(4I-P^2)^{-1}|L\rangle
    \le (s-\beta)/2=\frac{5\sqrt2-1}{7}<1.
\]
The inequality uses \((4I-P^2)^{-1}=\frac14[(2I-P)^{-1}+(2I+P)^{-1}]\); the two endpoint inverse entries there agree by switching path parity, and equal \((L+1)/(L+2)<1\) by the path continued fraction. Therefore \(A_0-uu^*\succeq(1-(5\sqrt2-1)/7)A_0\) by the rank-one Cauchy–Schwarz bound. The antisymmetric Schur gap at \(b\) is \(\Omega((L+2)^{-2})\). At real \(z\) in a fixed neighborhood just below \(b\), the derivative in \(z\) of the member Schur block is bounded in operator norm by \(1+2/(z-1)^2=O(1)\). Taking \(z=b-c/(L+2)^2\) with a small absolute \(c>0\) keeps both the side block and its Schur complement positive. This proves an \(\Omega((L+2)^{-2})\) upper-edge gap for every antisymmetric block.

## 3. Tune the copy-even Perron eigenvalue from below

In a copy sector \(\sigma\), eliminate the attached \(L\)-vertex path at a spectral parameter \(z\) near \(b\). Its adjacency \(C_L^\sigma\) has unit path bonds and a terminal diagonal entry \(\sigma\). It has norm at most two by row sums. At the former leaf pair the effective scalar is
\[
       q_\sigma(z)=\sigma+\langle 1|(zI-C_L^\sigma)^{-1}|1\rangle .
\]
In particular each leaf pair has the same scalar. The top eigenvalue of the copy-even sector is radial: the block is a connected nonnegative matrix, whose Perron vector is invariant under every automorphism of its rooted tree with identical attached paths. The top of the odd sector is at most the top of the even sector, since the two differ only by reducing the two endpoint diagonals of each tunnel. In fact the top of the odd sector is strictly lower: the even top is simple with every entry of its eigenvector positive, and equality in the variational PSD comparison would force an even top vector to vanish at all changed endpoints.

The regular tree orthonormal polynomials denote \(p_j(z)\) as in [the earlier moment estimate](FactorUniformHighGirthInverse.md). The radial chain has first bond \(\sqrt3\) and thereafter \(\sqrt2\), and \(p_0=1,\ p_j(b)=(j+3)/\sqrt6\) for \(j\ge1\). Write \(J_R\) for the radial \(R\)-site matrix on levels \(0,\ldots,R-1\), with no terminal change. Eliminate it from \(zI-H_{\rm even,radial}\) as well as the appended unit path. The final scalar Schur complement is
\[
 h_R(z)=q_{\rm crit}(R,z)-q_+(z),\qquad
 q_{\rm crit}(R,z)=z-2\langle R-1|(zI-J_R)^{-1}|R-1\rangle .
\]
In particular, using the recurrence or the inverse column identity,
\[
         q_{\rm crit}(R,b)=b-\sqrt2\,p_{R-1}(b)/p_R(b)
                      =\sqrt2\left(1+\frac1{R+3}\right)
                     \quad(R\ge2).
\]

The tunnel's copy-even entry at \(b\) is \(g_L=F^{L-1}(1/(b-1))\), where \(F(t)=1/(b-t)\). Its attractive fixed point \(g_*=\sqrt2-1\) is less than the initial \(g_1\); its other fixed point is \(g_*^{-1}\). The ratio \((t-g_*)/(t-g_*^{-1})\) is multiplied by \(g_*^2\) under \(F\). Hence
\[
       \delta_L=q_+(b)-\sqrt2=g_L-g_*>0,
       \qquad \delta_L=\Theta\big((\sqrt2-1)^{2L}\big).
\]
Take \(R+3=\lfloor\sqrt2/\delta_L\rfloor-1\), put \(\nu=\sqrt2/\delta_L\), and let \(a=\nu-(R+3)\in[1,2)\). For sufficiently large \(L\) this gives the increasing-to-infinity scale \(R=\Theta(\delta_L^{-1})\). The critical mismatch is not an arbitrary approximation:
\[
           h_R(b)=\frac{\sqrt2}{R+3}-\delta_L
                   =\frac{\sqrt2\,a}{(R+3)(R+3+a)}
                   =\Theta(R^{-2})>0 .
\]

For real \(z\in[b-c_1/(R+1)^2,b]\), with small fixed \(c_1>0\), the Chebyshev expression of the referenced polynomials gives \(p_j(z)=\Theta(j+1)>0\) uniformly for \(0\le j\le R\). Indeed set \(z=b\cos\theta\), so \((R+1)\theta<1/2\) for sufficiently small \(c_1\). The ratio \(\sin((j+1)\theta)/\sin\theta\) is between \(5(j+1)/6\) and \(j+1\), and the term subtracted in the expression for \(p_j\) is at most \((j-1)/2\) for \(j\ge2\). The leading minors of \(zI-J_R\) are therefore positive. Also the vector \(\sqrt2(zI-J_R)^{-1}e_{R-1}\) has coordinates \(p_j(z)/p_R(z)\), by the recurrence. Consequently
\[
  \frac{\partial}{\partial z}q_{\rm crit}(R,z)
      =1+\sum_{j<R}\left(\frac{p_j(z)}{p_R(z)}\right)^2
      =\Theta(R).
\]
The derivative of \(q_+(z)\) is negative with absolute value at most \((z-2)^{-2}=O(1)\). Thus the unique root of \(h_R(z)\) near \(b\) is \(z_R=b-\Theta(R^{-3})\), by the displayed mismatch and the derivative bounds. In that interval the other Schur blocks are positive, so at this root the radial top is \(z_R\). It is the copy-even top and, by Section 2 and \(L=\Theta(\log R)\), the whole graph's top. Bipartiteness makes the lower edge \(-z_R\).

With unnormalized root value one, the Perron radial eigenvector has core shell coefficients \(p_j(z_R)\), whose squared sum is \(\Theta(R^3)\). Its squared norm on the radial unit tunnel extension is at most \(p_R(z_R)^2/(z_R-2)^2=O(R^2)\), by its resolvent equation. Therefore the spectral mass at the actual copy-\(A\) root is \(\Theta(R^{-3})\), including the copy factor \(1/2\). The gap and the local mass have the same order.

## 4. Same rooted tree ball, different inverse diagonals

Choose \(o\) as the root of copy \(A\) and \(v\) anywhere in its main tree at depth \(j=\lfloor R/2\rfloor\). Every vertex within distance \(j-1\) of either mark is in the ordinary cubic tree with no added edge visible. Thus the signed rooted balls agree, as do the corresponding diagonal walk moments of lengths up to \(2j-1\).

For the actual root, average the two copy-sector inverse entries. Put \(T_R=\langle0|(bI-J_R)^{-1}|0\rangle=\sqrt2 R/(R+3)\), by the finite tree cavity recurrence. One-site block inversion at the last main shell gives
\[
                G_o^\sigma(b)=T_R+
                    \frac{1}{p_R(b)^2\big(q_{\rm crit}(R,b)-q_\sigma(b)\big)}.
\]
For \(\sigma=+\), the second term is \(6/[(R+3)^2h_R(b)]\), bounded above and below by positive absolute constants; its limit inferior is at least \(3/\sqrt2\). For \(\sigma=-\) the correction is \(O(R^{-2})\): the scalar \(q_-(b)=-1+g_L^-\) is bounded away from \(\sqrt2\), since \(g_L^-=F^{L-1}(1/(b+1))<g_*<1/2\). Therefore \(G_o(b)=(G_o^++G_o^-)/2\) exceeds \(\sqrt2\) by a fixed positive constant for large \(R\).

At an interior site one may after eliminating the tunnels work on the original full tree with the constant diagonal \(q_\sigma(b)\) on its original leaves (individual leaf-antisymmetric modes never couple to internal sites). Use dimensionless cavity variables equal to \(\sqrt2\) times the cavity inverse. For the even sector let \(x_\ell\) denote the downward cavity with \(\ell\) levels below its vertex before reaching the leaves. Then \(x_0=\sqrt2/(b-q_+(b))=1+1/(\nu-1)\) and \(x_{\ell+1}=1/(2-x_\ell)\), so
\[
                  x_\ell=1+\frac1{\nu-1-\ell}.
\]
For the cavity from a vertex of depth \(k\) toward one of its children, include the upward path and its other descendant subtree. At depth zero there are two other children. Writing this upward cavity as \(1+\gamma_k\) and \(A=\nu-R\in[4,5)\), its recurrence is
\[
     \gamma_0=1/(A-1),\qquad
     \gamma_k=\frac{\gamma_{k-1}+1/(A+k)}
                         {\,2-\gamma_{k-1}-1/(A+k)\,}\quad(k\ge1).
\]
For completeness, replacing \(A\) by \(4\) bounds the first four steps by \(4/11,35/97,171/508,469/1563\). For \(k\ge5\), induction gives \(0\le\gamma_k\le 3/(k+3)\): with \(s=k+4\ge9\), substitute \(\gamma_{k-1}\le3/(s-2)\) and \(1/(A+k)\le1/s\) in the monotone fraction. The resulting inequality is \(2s^2-18s+4\ge0\). Thus at \(v\) the upward and the two downward physical cavities are all \(1/\sqrt2+O(1/R)\).

In the odd sector the leaf variable has \(0<x_0<1\), so \(x_\ell=1-1/(t+\ell)\) for some \(t>1\). The root upward deficit from one is \(1/(t+R)\); at subsequent vertices it is at most the average of the previous deficit and the other child's downward deficit, from the fraction \(1/(1+(\text{two deficits})/2)\). All these deficits for the path to \(v\) are \(O(1/R)\). Hence the three cavities there again equal \(1/\sqrt2+O(1/R)\). In either sector the inverse entry at \(v\) is the inverse of \(b\) minus the sum of the three cavities, so \(G_v^\sigma(b)=\sqrt2+O(1/R)\). Averaging the sectors proves the claimed constant separation on one graph (e.g. difference at least \(1/2\) for sufficiently large \(L\)).

The two depth-\(R\) trees and \(3L\) added vertices per sibling pair per copy have order \(\Theta((L+1)2^R)\), so \(R=\Theta(\log N)\). If desired the signed adjacency is succinct: a vertex can be indexed by tree copy, depth and branch address, or by sibling address, level and member/side; its three neighbors and signs are obtained by direct address changes. The parameters \(L,R\) and the quadratic field floor are explicit. The statement nevertheless only excludes estimation from the indicated rooted information alone, not from a full succinct description.

## Relation to prior work

The radial polynomials, tree continued fractions and block inverse identities are standard and we use them as in [the earlier moment-only result](FactorUniformHighGirthInverse.md). [Ganguly–Srivastava](https://arxiv.org/abs/1803.08038) and [Alon–Ganguly–Srivastava](https://arxiv.org/abs/1908.03694) construct localized radial eigenvectors in high-girth regular graphs; [Alon–Wei](https://arxiv.org/abs/2304.01281) study possible limits of edge eigenvalues. The different feature here is a uniform-edge *signed* cubic cap with a tunable near-critical boundary, an explicit bound on all competing antisymmetric modes, and a constant local resolvent separation inside a single globally positive shifted matrix. Global high girth is specifically not preserved.


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_cubic_local_inverse_cap.py
~~~

The checker does arithmetic exactly in \(\mathbb Q(\sqrt2)\) for three calibrated radial models and eight antisymmetric block inequalities. Separately it constructs five physical cubic bipartite graphs (1,432 total vertices) and compares 182 marked signed walk moments to independent expansions of the two copy sectors. The asymptotic separation and gap use the analytic estimates above, not floating-point eigenvalues.
