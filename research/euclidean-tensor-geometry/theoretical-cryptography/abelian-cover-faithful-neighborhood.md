# The faithful neighborhood radius of random Abelian graph covers

Fix a finite connected undirected graph \(G\), with loops and parallel edges allowed and each edge distinguished. Give each edge one orientation and allow both directions in walks. This note studies the law of a supplied random graph cover, not a decoding algorithm or a property of any deployed code.

## 1. Model and conclusions

The group of integral graph flows is \(H=H_1(G,\mathbb Z)\): an element records signed net traversals of edges, with zero divergence at every vertex. Fix a spanning tree, so the chord coordinates give an integral basis \(H\cong\mathbb Z^b\), where \(b=|E|-|V|+1\). Let \(\widetilde G_{\rm ab}\) be the maximal Abelian cover with deck group \(H\). Fix a base vertex \(v\) and one lift \(o_v\).

For a prime \(p\) and \(1\le s<b\), choose \(A:\mathbb F_p^b\twoheadrightarrow\mathbb F_p^s\) uniformly among surjections, and put
\[
             \Lambda_A=\{z\in H:A(z\bmod p)=0\}.
\]
The finite random cover is \(\widetilde G_{\rm ab}/\Lambda_A\). For \(s=1\) this is a random cyclic \(p\)-lift conditional on connectedness. More generally independent uniform edge voltages in \(\mathbb F_p^s\), conditioned on connectedness, give this distribution: along the tree a change of section makes the tree voltages zero, and after fixing the tree voltages the chord voltages are still independent uniforms. The lift is connected exactly when these vectors span \(\mathbb F_p^s\).

Write
\[
 \|z\|_G=\sum_{e\in E}|z_e|,\qquad B_G=\{z\in H\otimes\mathbb R:\|z\|_G\le1\},
 \qquad \mathcal V_G=\operatorname{vol}(B_G),
\]
where \(z_e\) are the oriented edge coefficients of the flow and volume is in integral chord coordinates. \(B_G\) is a full-dimensional centrally symmetric polytope. Let \(d_v(z)=d_{\widetilde G_{\rm ab}}(o_v,z o_v)\) and \(J_v(A)=\min_{z\in\Lambda_A\setminus\{0\}} d_v(z)\).

The following three results distinguish exact finite neighborhoods, the critical scale, and the smaller failure probabilities.

1. **Exact finite geometry.** For any integral flow \(z\), let \(\tau_v(\operatorname{supp}z)\) be the fewest edges outside the support needed so that the support together with these edges and \(v\) is connected. Then
   \[
                  d_v(z)=\|z\|_G+2\tau_v(\operatorname{supp}z).            \tag{1}
   \]
   In particular \(0\le d_v(z)-\|z\|_G\le2(|V|-1)\). The canonical projection identifies the two rooted, edge-distinguished **induced** radius-\(r\) neighborhoods if and only if \(J_v(A)>2r+1\). The \(+1\) is for an extra edge between two boundary vertices; one-to-one on vertices alone only requires \(J_v(A)>2r\).
2. **Critical distribution.** With \(b,s,G\) fixed, \(p\to\infty\) through primes, \(J_v(A)/p^{s/b}\) converges to the shortest norm \(\lambda_1^G(L)=\min_{0\ne z\in L}\|z\|_G\) of a Haar-random unimodular lattice \(L\) in \(H\otimes\mathbb R\). This limiting law has no atoms and the convergence is joint over all base roots, with the same random variable at every root. Thus for \(r/p^{s/b}\to c>0\),
   \[
 \Pr(\text{radius }r\text{ is not faithful})
          \longrightarrow \Pr\{\lambda_1^G(L)\le 2c\}.                    \tag{2}
   \]
3. **Sharp subcritical probability.** If \(r\to\infty\) with \(r=o(p^{s/b})\), then
   \[
 \Pr(\text{radius }r\text{ is not faithful})
              \sim \frac{\mathcal V_G(2r)^b}{2\zeta(b)p^s}.              \tag{3}
   \]
   This holds also for \(s>b/2\), where primitive directions can coincide modulo \(p\) at depths already larger than \(\sqrt p\).

For \(b=1\) the connected cyclic prime lift has kernel \(pH\) deterministically, so the scale is \(p\) with a fixed normalized radius; for \(s=b\) the kernel is again \(pH\) deterministically. There is no Haar statement for these endpoints. If \(b=0\) the Abelian cover is just the original tree, and a cover built using tree voltages is a union of copies of it.

The graph conclusions also quantify **forward local-law transfer**. Assign independently sampled vertex and edge labels, with each label law depending only on its base type, and view a fixed rooted labeled induced ball. Its total variation distance between the random finite lift and the corresponding ball of \(\widetilde G_{\rm ab}\) with independent labels is exactly the failure probability in (2)–(3). In particular any given measurable local rule depending only on that labeled ball has output-law distance at most the same value. No assumption about such a rule's success or statistical meaning is needed.

## 2. The exact flow length and the radius discrepancy

For given \(z\), form the directed multigraph in which edge \(e\) appears \(|z_e|\) times in the sign orientation of \(z_e\). Its degrees balance. Each nonempty weak component has an Euler tour (a balanced weakly connected finite directed multigraph is strongly connected on its nonempty support). Choose the smallest connecting edge set in the definition of \(\tau_v\), adding each chosen edge once in **each** direction. The result is balanced and connected to \(v\). Its Euler tour represents \(z\) and has length \(\|z\|_G+2\tau_v\). Conversely any closed walk at \(v\) representing \(z\) must use each edge with \(|z_e|\) net traversals. Each used edge outside the support contributes at least two traversals and the used outside edges connect the support components to \(v\). Counting them gives the matching lower bound. A spanning tree in \(G\) supplies the \(|V|-1\) upper bound on the number of extra edges. For \(z=0\), take the empty walk. The proof also works with positive edge lengths if \(\tau_v\) is a minimum total connecting length, but induced balls below use unit edge lengths.

Projection to the finite cover maps the infinite ball onto the finite ball, since any rooted finite-cover walk lifts to \(\widetilde G_{\rm ab}\). Two different vertices in the infinite ball with the same image differ by a nonzero \(z\in\Lambda_A\). Joining their two paths to the root gives \(d_v(z)\le2r\). Conversely if a shortest path from \(o_v\) to \(z o_v\) has length at most \(2r\), a middle vertex is within distance \(r\) of both ends. It and its translate by \(-z\) are different vertices in the infinite ball with the same image.

If the vertices inject, a finite-cover oriented edge inside the ball not induced from the infinite ball would lift from one ball vertex to a nontrivial deck translate of another one. That yields a path from \(o_v\) to a nontrivial translate of length at most \(2r+1\), by concatenating the two root paths and this edge. In the converse direction if \(d_v(z)=2r+1\), use the two vertices on either side of the central edge of a shortest path and translate the latter back by \(-z\). Both are in the ball, and the central edge projects to an additional directed incidence, because lifting a specified base edge-direction from a specified vertex is unique. This proves the exact criterion, including loops and multiple edges. When the projection is not faithful the ball either has fewer vertices or, if it has the same vertices, has more oriented incidences. It cannot be isomorphic as a rooted induced graph. Therefore the random marked neighborhood has conditional law exactly equal to its infinite-cover counterpart on the faithful event, and has disjoint support from that law off it. This proves the stated TV equality.

Finally if \(b\ge2\), \(\widetilde G_{\rm ab}\) is not a tree: a nontrivial commutator of two distinct free fundamental-group generators lifts to a closed nontrivial reduced walk in it. Some fixed ball contains a cycle. In particular replacing the Abelian cover by the usual universal **tree** will not give the unrestricted local-law statement, regardless of how large \(p\) is.

## 3. The Hecke-scale profile and attribution

The kernel of \(A\) is a uniform codimension-\(s\) subspace of \(\mathbb F_p^b\) (every such kernel has \(|\operatorname{GL}_s(\mathbb F_p)|\) choices of surjection with that kernel). Its preimage in \(\mathbb Z^b\) is therefore the uniform Hecke neighbor of type \((p,s)\). Strömbergsson–Venkatesh, [Small solutions to linear congruences and Hecke equidistribution](https://www.impan.pl/shop/en/publication/transaction/download/product/83230), §3.1 and Lemmas 4–5, compare
\[
 \Pr\{(p^{-s/b}\Lambda_A)\cap (t B_G)=\{0\}\}
             \ \text{ with }\ \
 \Pr\{L\cap(t B_G)=\{0\}\}.
\]
This is precisely the homogeneous, *full-rank* finite-field kernel model of their §3, with exactly one lattice point in the body, including the origin. For each fixed \(t>0\) the boundary of \(tB_G\) has a neighborhood of volume \(O_G(\delta)\) at thickness \(\delta\), so it satisfies their smooth-set hypothesis. Therefore the comparison tends to equality as \(p\to\infty\). We use the additive probability estimate of their Lemma 5; no uniform-in-shape result is being assumed.

For Haar-random \(L\) there is zero probability that a nonzero vector lies on the boundary of any fixed closed norm ball, by the Siegel mean value formula (or the zero-boundary case of their Lemma 4 argument). The norm \(\lambda_1^G(L)\) is almost surely positive for each lattice. Thus the limiting distribution has no atoms. Equation (1) implies
\[
 p^{-s/b}J_v(A)-
  \lambda_1^G(p^{-s/b}\Lambda_A)
       \in [0,\,2(|V|-1)p^{-s/b}]
\]
at every root, which proves the joint conclusion and (2). The critical law is inherited from this existing lattice theorem; the substantive extra assertion here is the **exact graph reduction**, its finite-radius correction, and the small-radius estimates below. For the one-vertex bouquet \(B_G\) is the ordinary weighted crosspolytope; Marklof–Strömbergsson, [Diameters of random circulant graphs](https://arxiv.org/abs/1103.3152), §5.3, already derive shortest homologically nontrivial cycles from that lattice norm in their ensemble with varying denominators. The present statements keep an arbitrary fixed base graph, all roots, induced graph balls and prime fixed-index families.

## 4. The small-radius regime, including large deck rank

For integer \(r\ge0\), define
\[
 \mathcal S_r=\{\text{primitive }z\in H:\ d_v(z)\le2r+1\}/\{\pm1\},
             \qquad M_r=|\mathcal S_r|.
\]
An integral vector is called primitive if its coordinates have greatest common divisor 1. In particular all chord coordinates of eligible flows are \(O(r+1)\), with no dependence on \(p\). If \(2r+1<p\), no relevant nonzero vector is zero modulo \(p\), because each chord coordinate has absolute value at most the flow norm. Also any nonprimitive relevant \(z=jz_0\) has \(0<j<p\) and \(d_v(z_0)\le d_v(z)\) by (1), so the event is unchanged if only primitive representatives are kept. A relevant representative gives a projective line in \(\mathbb F_p^b\). Identifying directions that agree modulo \(p\), write \(M'_r\) for the number of distinct such lines.

We give a bound for the overcount \(M_r-M'_r\) that does not require \(r\ll\sqrt p\). Put \(T=2r+1<p\), so all relevant coordinate words are in \([-T,T]^b\). Suppose \(z,w\) are distinct primitive representatives, not proportional over \(\mathbb Q\), but satisfy \(w\equiv\lambda z\pmod p\). Then the \(b\) pairs \((z_i,w_i)\) lie in
\[
 \Gamma_\lambda=\{(x,y)\in\mathbb Z^2:y\equiv\lambda x\pmod p\},
\]
a planar index-\(p\) lattice. Two of these pairs are independent over \(\mathbb Q\), by rank two of the two-column integer matrix. Thus there are independent \(u,v\in\Gamma_\lambda\cap[-T,T]^2\). Points of a **fixed coset** of \(\langle u,v\rangle_\mathbb Z\) inside the box have disjoint translated fundamental parallelograms of area \(|\det(u,v)|\) inside \([-3T,3T]^2\). Summing the resulting \(36T^2/|\det(u,v)|\) count over the \(|\det(u,v)|/p\) cosets shows \(|\Gamma_\lambda\cap[-T,T]^2|\le36 T^2/p\). So for each scalar \(\lambda\) that can create a collision there are at most \((36T^2/p)^b\) choices for the integer pair \((z,w)\), even before restricting to flows and primitive representatives. Summing over at most \(p\) scalars gives
\[
                     0\le M_r-M'_r\ll_G (r+1)^{2b}/p^{\,b-1}.             \tag{4}
\]
This is the needed correction when the easy determinant-size argument for \(T=o(\sqrt p)\) is no longer available.

A uniform codimension-\(s\) subspace contains one fixed line with probability
\(P_1=(p^{b-s}-1)/(p^b-1)=p^{-s}(1+O(p^{-1}))\). It contains two distinct lines with probability at most \(O_b(p^{-2s})\), by choosing their independent representatives sequentially, or with probability zero when \(b-s=1\). Bonferroni and (4), using \(s\le b-1\), give the uniform estimate
\[
       \Pr(\text{failure})=P_1 M_r
                     +O_G\big((r+1)^{2b}p^{-2s}\big).                    \tag{5}
\]
For every fixed \(r\) the leading coefficient is thus exactly the number \(M_r\), with no appeal to the limiting Hecke shape.

Counting all integer points in dilates of \(B_G\) by unit cubes gives \(\mathcal V_G T^b+O_G((T+1)^{b-1})\). Möbius inversion for primitivity gives \(\mathcal V_G T^b/\zeta(b)+O_G((T+1)^{b-1}\log(2+T))\); at \(b=2\) the logarithm absorbs the harmonic sum, and in all fixed \(b\ge2\) the displayed bound suffices. By (1) the allowed flow word length differs from the norm cutoff by at most a fixed additive amount. Taking half the primitive count for sign pairs therefore gives
\[
 M_r=\frac{\mathcal V_G(2r)^b}{2\zeta(b)}
                       +O_G((r+1)^{b-1}\log(2+r)).
\]
Substitution in (5) proves (3). It also shows, by taking \(r\sim (t/2)p^{s/b}\) for fixed \(t>0\) and then letting \(t\downarrow0\), that the small-tail expansion of the limiting law is
\[
 \Pr\{\lambda_1^G(L)\le t\}=
               \frac{\mathcal V_G t^b}{2\zeta(b)}+O_G(t^{2b}).
\]
In particular the critical law is not a point mass.

There is also an exact finite-radius expression: for a set \(I\) of the projected lines above let \(d_I\) be its span dimension over \(\mathbb F_p\). The probability that the kernel contains every line of \(I\) is
\[
 \frac{{b-d_I\brack b-s-d_I}_p}{{b\brack b-s}_p},
\]
with zero numerator for \(d_I>b-s\). Inclusion–exclusion over the nonempty line subsets gives the exact failure probability. At fixed \(G,r\) for all sufficiently large \(p\), these ranks equal the rational ranks of the representative integer directions, since the finitely many nonzero minors stay nonzero modulo \(p\). If instead the rows of \(A\) are unconditioned independent uniforms, the intersection probability is \(p^{-s d_I}\); the faithful event is then the ordinary direction-arrangement characteristic polynomial evaluated at \(p^s\), divided by \(p^{sb}\).

## 5. Examples and finite verification

* For a bouquet of \(b\) cycles of lengths \(L_i\), rooted at the common vertex, the surcharge in (1) is zero and \(\|z\|_G=\sum_i L_i |z_i|\), giving \(\mathcal V_G=2^b/(b!\prod_i L_i)\).
* For three internally disjoint paths of lengths \(a,b',c\) between two vertices, the flow norm in two chord coordinates, up to a unimodular coordinate choice, is \(a|z_1|+b'|z_2|+c|z_1+z_2|\), and a terminal root has zero surcharge. The six cones cut out by \(z_1,z_2,z_1+z_2\) give the unit hexagon area
  \[
      \mathcal V_G=\frac{2(a+b'+c)}{(a+b')(a+c)(b'+c)}.
  \]
  For disjoint cyclic supports separated by a bridge, (1) instead requires paying the bridge length in both directions when connecting them to the root.
* Dehghan–Banihashemi, [On the Tanner Graph Cycle Distribution of Random LDPC, Random Protograph-Based LDPC, and Random Quasi-Cyclic LDPC Code Ensembles](https://arxiv.org/abs/1701.02379), §IV, study expected counts of short cycles and the inevitable zero-permutation walks of cyclic lifts. The result above predicts the entire canonically faithful neighborhood depth rather than cycle counts; inevitable cycles already in \(\widetilde G_{\rm ab}\) are not counted as failures. No estimate of decoding error or security of a particular code follows.
* The sibling checker independently computes graph distances in the integral and finite Abelian covers of three small labeled graphs; it verifies the exact rooted Steiner and \(2r+1\) criteria, including loops and parallel edges. It separately verifies the finite Grassmannian intersection terms against full-rank matrix enumeration. It does not approximate the asymptotic Haar law.
