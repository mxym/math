# Sharp illumination bounds for parallelotope prismatoids and convex bodies with box sections

Write \(I(K)\) for the minimum number of directions illuminating a full-dimensional compact convex body \(K\subset\mathbb R^d\); a direction \(u\) illuminates \(x\) when \(x+\tau u\in\operatorname{int}K\) for some \(\tau>0\). By the usual illumination/covering equivalence, the same number suffices to cover \(K\) by translates of one smaller positive homothet. Put \(m=d-1\ge1\).

**Parallelotope prismatoids.** Let \(K=\operatorname{conv}((B,0)\cup(T,1))\), where the two bases \(B,T\subset\mathbb R^m\) are full-dimensional parallelotopes, of independent shape and orientation. If the bases are translates, then \(I(K)=2^d\). Otherwise
\[
                      I(K)\ \le\ 3\cdot2^{d-2}.
\]
For \(m\ge2\), if neither base lies in a translate of the other, the stronger bound is \(I(K)\le2^{d-1}\). Both nonprismatic bounds are sharp over their respective families; for the latter one can require equal base volumes. In particular in dimension four the two sharp class bounds are **12** and **8**.

**Box sections beyond prismatoids.** Let \(K\) instead have, after a common affine change of coordinates, horizontal sections
\[
 K_t=\prod_{i=1}^m[-f_i(t),f_i(t)],\qquad 0\le t\le1,
\]
where the \(f_i\) are positive continuous concave functions, and \(K=\{(x,t):x\in K_t,\ 0\le t\le1\}\). The body need not be a polytope. If \(\eta\in(0,1)\) is a common point of differentiability and \(u,v\) are respectively the numbers of positive and negative \(f_i'(\eta)\), then
\[
                   I(K)\ \le\ 2^{m-u}+2^{m-v}.
\]
Consequently \(I(K)\le3\cdot2^{d-2}\) unless every width is constant (when \(I(K)=2^d\)); the class bound is again sharp. If every nonconstant \(f_i\) is strictly monotone on \([0,1]\), the displayed count is exact, with \(u,v\) the number of increasing and decreasing profiles. In particular for two co-axial box bases it is exact, including equality cases in their widths.

These are results on specific families, not the general four-dimensional illumination conjecture. For a source comparison, [Wu–Zhou 2019, Theorem 3.5](https://doi.org/10.55016/ojs/cdm.v14i1.62685) already give \(I(K)\le I(B)+I(T)\) for arbitrary parallel bases, and their Theorem 3.13 gives the sharp value of the maximum when \(d=3\) without base restrictions. Combining their bound with the recent [Aiger–Har-Peled–Žužić three-dimensional theorem](https://arxiv.org/abs/2611.32334v2) gives \(16\) for all four-dimensional prismatoids. The improvements here are the sharp counts \(12\) and \(8\) for parallelotope bases, irrespective of orientation, and the bounds/monotone exact formula for the indicated box-width profiles. The parallelotope and strict-containment results already in Wu–Zhou are not claimed as new. The [Sun–Vritsiou 1-unconditional theorem](https://doi.org/10.4153/S0008414X25101260) assumes all coordinate reflection symmetries; the profiles here need not admit a reflection of the height coordinate, and the two parallelotope bases may even have unrelated orientations. These scope comparisons do not establish priority.

## 1. When one upward ray serves a whole Boolean face of a box base

In a two-base hull, the section at height \(s\) is \((1-s)B+sT\). For \(0<s<1\), a point in the relative interior of that section lies in \(\operatorname{int}K\), since a hypothetical supporting hyperplane could not cut the horizontal slice and could not itself be horizontal at an intermediate height. Conversely an ambient interior point there is interior in the section.

Normalize a parallelotope bottom base to \(B=\prod_i[-b_i,b_i]\) in horizontal affine coordinates. For a set \(J\) of free coordinates, choose the signs of the complementary coordinates; the resulting face has \(2^{|J|}\) vertices. Let \(B_J,T_J\) denote the coordinate projections to \(\mathbb R^J\). **A single direction illuminates all vertices of this face from height zero if and only if \(B_J\) has a translate strictly contained in the (ambient) interior of \(T_J\).** For \(J=\varnothing\), the condition is automatic.

To see necessity, the direction must have positive vertical component and can be scaled to \((w,1)\). Use a sufficiently small common step \(s>0\) to illuminate all these finitely many vertices; smaller positive steps along an illuminating ray remain interior by convexity. Projecting the resulting translated vertices onto \(J\) puts every vertex of \(B_J+sw_J\) in the interior of \((1-s)B_J+sT_J\). Their convex hull lies there too. In every nonzero direction \(a\) in \(\mathbb R^J\), the strict support-function inequality is
\[
 h_{B_J}(a)+s\,a\cdot w_J <(1-s)h_{B_J}(a)+s h_{T_J}(a).
\]
Canceling gives \(B_J+w_J\subset\operatorname{int}T_J\); the strict support inequalities are uniform on the compact unit sphere.

Conversely suppose \(B_J+w_J\subset\operatorname{int}T_J\). For each bottom vertex \(x\) of the face, pick \(y\in T\) whose projection differs from \(x_J+w_J\) by a small positive amount along every sign of \(x\) in \(J\). This exists since the projected center is interior. In coordinates outside \(J\), choose each \(w_i\) with sufficiently large magnitude of sign opposite to the common sign of that coordinate in the face. For \(s>0\) small,
\[
       x+s w=(1-s)z+s y,\qquad
       z=x+\frac{s}{1-s}(x+w-y)\in\operatorname{int}B.
\]
The displacement in each coordinate is strictly inward by construction. The section argument proves this direction illuminates all the selected vertices, even though the witness \(y\) may vary from vertex to vertex.

In particular if in any one box coordinate the projected interval \(T_{\{j\}}\) is wider than \(B_{\{j\}}\), pair all vertices of \(B\) in that coordinate to illuminate the bottom base with at most \(2^{m-1}\) upward directions. Illuminating its vertices is enough for the whole base by convexity: for any point in their convex hull, choose a vertex with positive coefficient and move that vertex inside \(K\) using its own direction, so that a smaller same-direction movement of your point goes inside as well. The same reasoning applies at the top and to all points of the two-base hull once both sets of vertices are covered.

## 2. Counts for arbitrary parallelotope orientations

A body \(T\) fits inside some translate of the box \(B\) if and only if each coordinate interval of \(T\) has width at most the respective interval of \(B\). The choices of the coordinates of a translating vector are independent. So failure of translate-containment gives a wider coordinate and a \(2^{m-1}\) budget for the bottom. For arbitrary full-dimensional parallelotope bases \(B,T\), apply this observation in each base's own affine box coordinates.

If each lies in a translate of the other, they have the same volume and are translates: a proper inclusion of full-dimensional convex bodies has strict volume inequality. Otherwise one base gets the \(2^{m-1}\) budget, or both do in the mutually noncontained case. The other base always needs at most one direction per vertex (a direction toward any interior point works). Thus the respective bounds are \(2^{m-1}+2^m\) and \(2^{m-1}+2^{m-1}\). A hull of translated parallelotope bases is a parallelotope itself; its \(2^d\) tangent open orthants at the vertices are disjoint in the direction sphere, so it needs \(2^d\) directions.

The sharp examples follow as well from the next section's exact formula. Change just one width of \(B\) to get \(T\), keeping all coordinate directions and other widths fixed, to attain \(2^{m-1}+2^m\). For noncontainment both ways increase exactly one width and decrease another, keeping their product and the other widths the same, to attain \(2^m\) with equal base volumes.

## 3. Continuous concave box profiles

First consider the lower bound from the two end faces. Let \(u_0\) count the indices where \(f_i(t)>f_i(0)\) somewhere in \((0,1]\), and let \(v_1\) count those where \(f_i(t)>f_i(1)\) somewhere in \([0,1)\). If a direction lights two bottom vertices with opposite signs in a coordinate \(i\), then at a sufficiently small common step the two moved points differ in that coordinate by \(2f_i(0)\) and are both strictly inside the new section. Necessarily \(f_i\) is larger than \(f_i(0)\) at that height. Therefore no direction can serve bottom vertices from two of the \(2^{m-u_0}\) sign classes in the other coordinates. The analogous top constraint gives \(2^{m-v_1}\). A direction cannot light both end faces since it would require opposite strict signs in its vertical component. It follows that
\[
                         I(K)\ \ge\ 2^{m-u_0}+2^{m-v_1}.       \tag{1}
\]

For the upper bound, let \(U,V\) be the coordinates with respectively positive and negative derivatives at \(\eta\), and write \(u=|U|\), \(v=|V|\). For each sign choice on the coordinates outside \(U\), use the direction with vertical component \(+1\), horizontal component zero on \(U\), and horizontal component of opposite sign and magnitude \(M\) in the other coordinates. A sufficiently large finite \(M\) works to illuminate every point of \(K\) at heights \(0\le t\le\eta\), choosing signs of its nonzero coordinates. Here are the reasons, which avoid assuming any finite endpoint derivatives.

For each \(i\in U\), concavity and the positive derivative at \(\eta\) imply strict increase up to and slightly beyond \(\eta\), with a positive lower slope bound on that shortened interval. Indeed select \(s>\eta\) with \(f_i(s)>f_i(\eta)\), then by continuity choose \(s'\in(\eta,s)\) close enough to \(\eta\) that \(f_i(s)>f_i(s')\); concavity gives the lower slope on \([0,s']\). For each remaining \(i\), choose a fixed \(s'\in(\eta,1)\) and \(s>s'\); the finite secant slope \((f_i(s)-f_i(s'))/(s-s')\) bounds all forward secants on \([0,s']\) from below by concavity. Thus forward widths cannot shrink faster than a common finite constant there. Choose \(M\) greater than that constant and use sufficiently small positive steps at each point. A coordinate already strictly inside its interval stays inside by continuity. An active coordinate in \(U\) becomes strictly inside because its interval expands; any other active coordinate is nonzero (all \(f_i>0\)), and its absolute value decreases initially at rate \(M\), more quickly than the interval can shrink. Thus every coordinate inequality and the height inequality become strict.

Use the reflected argument from height one down to \(\eta\), with vertical component \(-1\) and horizontal zero coordinates \(V\). Concavity of \(t\mapsto f_i(1-t)\) supplies the same bounds even if \(f_i'(1-)\) is unbounded. These two constructed sets of directions have total cardinality \(2^{m-u}+2^{m-v}\), and the split covers the entire side as well as the top and bottom.

If some width is nonconstant, either it takes a larger value than at height zero, or after reflecting height it does. In fact if both endpoints had the common maximum, concavity would force that profile constant. A width larger somewhere than at height zero has positive slope at an interior differentiability point, and the point can be chosen to be a differentiability point of all profiles: a positive secant above the endpoint bounds all slopes below a slightly earlier positive time strictly away from zero, and concave functions are differentiable almost everywhere. Hence \(u\ge1\) for a suitable orientation and cut, yielding \(2^{m-1}+2^m\). If every nonconstant profile is strictly monotone, its derivative at interior differentiability points is strictly positive or strictly negative according to that monotonicity, by concavity. Then \(u=u_0\), \(v=v_1\), and (1) and the upper bound agree. The affine profiles between co-axial box bases are a special case and give the sharp examples in Section 2.

All bounds here use strict directional entry into the interior. Neither a non-strict covering by unshrunk bodies nor a limit of unrelated illumination certificates is substituted for the required strict illumination.
