# Weighted planar crossing parity and characteristic-two incidence lifts

This note concerns square-zero liftings of subspace incidences, and finite multigraded modules. It neither proves that all triples of matrices lift in characteristic two nor produces a characteristic-two nonlifting triple.

**Theorem A (incidence lifts).** Let \(R\twoheadrightarrow k\) be a commutative square-zero residue extension, where \(k\) is a field of characteristic two. Let \(V\) be a finite set, attach an arbitrary subspace \(U_v\subset k^d\) to each \(v\in V\), and prescribe finitely many inclusions \(U_v\subseteq U_w\), each of which holds over \(k\). Form the undirected graph of the prescribed nontrivial vertex pairs, ignoring orientation and repetitions. If this graph is a string graph, there exist free direct summands \(\widetilde U_v\subset R^d\) reducing to \(U_v\), simultaneously satisfying all the prescribed inclusions. This works with repeated subspaces or equal ranks. More generally it suffices that the graph admit a drawing in the plane in which every pair of edges with no shared endpoint and no adjacency between their endpoints crosses evenly (the vanishing of White's ordinary modified string obstruction).

**Theorem B (all three-direction graded modules).** Let \(k,R\) be as above. Every finite-dimensional \(\mathbb Z^3\)-graded \(k[x_1,x_2,x_3]\)-module has a \(\mathbb Z^3\)-graded lift to \(R[x_1,x_2,x_3]\) that is free of the same rank in each grade. Generator degrees may be incomparable. In particular this proves the positive possibility suggested in De Clercq's Remark 6.5: there is no finite-length \(\mathbb Z^3\)-graded counterexample over \(\mathbb F_2\) to lifting through \(\mathbb Z/4\). It is not a conclusion about the ungraded triple problem.

A string representation here is a finite collection of compact path-connected plane sets whose intersection graph is the stated graph; this includes the usual continuous strings. All occurrences of a basis vector are labelled separately when they come from different bases. Liftability of the stated incidences is not a general smoothness or higher-order claim.

## 1. Trace weights on edge crossings

Use the trace on \(M_d(k)\), and let \(\mathfrak s\) be its trace-zero subspace. Suppose a finite bipartite graph has a vector \(p_v\in k^d\) at each vertex of its first part and a covector \(\ell_w\in(k^d)^*\) at each vertex of its second part. Every edge \(e=(v,w)\) has \(\ell_w(p_v)=0\). Given edge weights \(s_e\in k\), say that they are balanced if
\[
 \sum_{w:\,vw\in E} s_{vw}\ell_w=0\quad\hbox{at each }v,\qquad
 \sum_{v:\,vw\in E} s_{vw}p_v=0\quad\hbox{at each }w.
\]
Set \(u_e=s_e p_v\ell_w\in\mathfrak s\), a rank-at-most-one outer product. The sum of the \(u_e\) on the star of every vertex is zero. Define the symmetric edge-pair weight
\[
 c(e,f)=\operatorname{tr}(u_eu_f).
\]
An explicit calculation gives, for \(f=(v',w')\),
\[
 c(e,f)=s_es_f\,\ell_w(p_{v'})\ell_{w'}(p_v).                     \tag{1}
\]
It vanishes when edges share an endpoint, and vanishes also if either cross containment in (1) holds.

For a generic polygonal drawing \(D\) of the graph, let
\[
 C_D=\sum_{\{e,f\}} c(e,f)\, [\,\#(D(e)\cap D(f))\bmod 2\,]\in k,    \tag{2}
\]
where each unordered pair of distinct edges with disjoint endpoints is taken once. This does not depend on the drawing. Here is the standard elementary edge-pair argument, with the weights kept explicit. In a generic piecewise-linear homotopy between drawings, a pair of crossings created or removed contributes zero in characteristic two. Triple crossings do not change the individual pair parities. When a vertex passes through the interior of another edge \(f\), the pair parity flips once for every edge of its star, except pairs sharing endpoints whose weights are already zero. The change of (2) is then the trace of \(u_f\) times the sum of the star's \(u_e\)'s, which is zero. Subdivide and perturb the drawings and homotopy so that these events occur individually; each temporary degree-two subdivision vertex still has zero star sum because its two segments carry the same matrix weight. Nonincident intersection parities away from events do not change. This is also the finger-move proof of the modified crossing invariant used by White, and uses only the star sum equation. We may therefore write \(C_*\) for (2).

For completeness the computation of \(C_*\) can be made without any topological search. Order both vertex parts arbitrarily, put the parts on two parallel lines in those orders, and join endpoints by straight arcs. Spacing can be chosen so that disjoint edges do not have coincident crossings; small generic perturbation is harmless. Edges that are in opposite orders at their two endpoints cross once; other disjoint pairs do not. Thus \(C_*\) is the weighted inversion sum for changing an edge list ordered by first vertex then second vertex to the list ordered by second then first vertex.

## 2. The inversion sum equals a quadratic arithmetic defect

The following identity holds for every balanced edge weighting:
\[
 C_*=\sum_{e=(v,w)} s_e^2\sum_{1\le i<j\le d}p_{v,i}p_{v,j}\ell_{w,i}\ell_{w,j}.    \tag{3}
\]
To prove it, use the bilinear map
\[
 B(U,W)=\sum_{i<j}\big(U_{ij}W_{ji}+U_{ii}W_{jj}\big)
       \quad(U,W\in\mathfrak s).
\]
In characteristic two, \(B(U,W)+B(W,U)=\operatorname{tr}(UW)\): the off-diagonal terms give their ordered trace sum, and the two diagonal cross-sums add up to the diagonal trace pairing because \(\operatorname{tr}U\,\operatorname{tr}W=0\). Use the auxiliary group on \(\mathfrak s\times k\) with product
\[
 (U,a)(W,b)=(U+W,a+b+B(U,W)).
\]
Bilinearity is exactly the associativity condition. Central coordinates are additive for elements with first coordinate zero. Swapping the factors \((U,0)\), \((W,0)\) changes the central coordinate by \(\operatorname{tr}(UW)\).

Now multiply the factors \((u_e,0)\) in the two orders used above. In the order grouped by the second vertices, each group's first-coordinate sum is zero by balance, and
\(B(p\ell,p'\ell)=0\) for a fixed covector \(\ell\): its two summands are equal for every \(i<j\). This product is thus \((0,0)\). In the order grouped by the first vertices, fix one such vertex with vector \(p\) and put \(z_e=s_e\ell_w\). The group's first coordinate sums to zero by balance. On a group of matrices \(p z_e\), \(B(p z,p z')\) is the polarization of the quadratic form \(Q_p(z)=\sum_{i<j}p_i p_j z_i z_j\), by substitution. Hence its accumulated central coordinate is
\[
 \sum_{e<f} B(pz_e,pz_f)=Q_p\Big(\sum_e z_e\Big)+\sum_eQ_p(z_e)
                       =\sum_e Q_p(z_e).
\]
The total central coordinate in this order is the right hand side of (3). A stable adjacent-swap sort interchanges precisely the inverted pairs once, with each interchange adding the corresponding \(c(e,f)\). This proves (3). The argument uses neither a parity count on unweighted edges nor a restriction on the dimension or the degrees of vertices.

## 3. The arithmetic of a square-zero edge defect

Write \(I=\ker(R\to k)\), \(I^2=0\). The ideal \(I\) is a \(k\)-vector space, and \(2_R\in I\). We explain why (3) yields the lifting assertion whenever the weighted crossing sum vanishes for every balanced weighting.

When necessary, pass to a finite purely inseparable extension \(k'\) obtained by adjoining square roots of each of the finitely many entries of the vectors and covectors. This field extension can be realized by successive monic free extensions \(R[T]/F\): at a step with no root present, \(T^2-a\) is the irreducible minimal polynomial over the current residue field, and \(F\) is any monic lift. The new kernel is the old kernel tensored with the new field and is still square zero. Solvability of the eventual linear correction system over \(k'\) descends to \(k\): making any initial lifts over \(R\) gives a system on \(I\)-valued corrections, and the system over the extended ring is its scalar extension. A \(k\)-linear projection \(k'\to k\) taking \(1\) to \(1\) applied to a solution yields a solution over \(R\). There is no descent claim for a nonlinear lifting problem. We may work over this extension and retain the same notation.

For the initial lift of any scalar entry of \(p\) or \(\ell\), choose the square of any lift of its square root. Thus on an incidence edge \(e=(v,w)\), its dot product defect \(D_e=\widehat\ell_w(\widehat p_v)\in I\) is a sum of squares \(\sum_i a_i^2\), where \(\overline{a_i}=\sqrt{p_{v,i}\ell_{w,i}}\). Since these residues sum to zero, \((\sum_i a_i)^2=0\). Thus
\[
 D_e=-2_R\,\delta_e,\qquad
 \delta_e=\sum_{i<j}\sqrt{p_{v,i}\ell_{w,i}}\sqrt{p_{v,j}\ell_{w,j}}\in k.   \tag{4}
\]
In (4), \(2_R\) is multiplied using the \(k\)-module structure of \(I\); the sign is immaterial there. This calculation does not assume a coefficient-field section, Witt coordinates, or that \(2_R\) generates \(I\). Squaring \(\delta_e\) gives exactly the quadratic inner sum in (3).

The linear system for corrections \(\Delta p_v,\Delta\ell_w\in I^d\) has equation
\[
 \ell_w(\Delta p_v)+(\Delta\ell_w)(p_v)=-D_e
\]
for each incidence. Its dual annihilator over \(k\) consists precisely of balanced vectors \(s\), by considering the correction coordinates at one vertex at a time. Equations (3) and (4) show that a zero crossing sum gives
\((\sum_e s_e\delta_e)^2=0\); as \(k\) is a field, \(\sum_e s_e\delta_e=0\). Thus every dual tester annihilates the defect vector in \(I^E\), which proves solvability. Exactness of tensoring finite-dimensional \(k\)-linear maps by \(I\) justifies this even if \(I\) has dimension greater than one.

## 4. General subspace ranks and the drawing supplied by the incidence graph

At each original vertex \(v\) choose a basis of \(U_v\) and a basis of its annihilator. Make an expanded bipartite graph whose vector vertices are the basis vectors (with labels retaining their parent \(v\)), and whose covector vertices are the annihilator basis (with their own parent labels). Impose the dot-product edges for every pair of bases across each prescribed arrow \(v\to w\). Include all corresponding edges for the internal identity \(v\to v\), so the lifted primal and dual data refer to the same lifted subspace. Each basis has full column or row rank, and retains a unit minor under any coordinate lifts.

If \(e\) has parents \(v\to w\) and \(f\) has parents \(v'\to w'\), a nonzero \(c(e,f)\) in (1) implies neither \(U_v\subseteq U_{w'}\) nor \(U_{v'}\subseteq U_w\). The parent sets \(\{v,w\},\{v',w'\}\) are therefore disjoint and have no adjacency between them in the original graph. To see this, use \(U_v\subseteq U_w,U_{v'}\subseteq U_{w'}\). Any equality or prescribed inclusion comparing one endpoint from each set forces one of the two indicated cross containments by transitivity, in either direction. For example \(U_{w'}\subseteq U_v\) forces \(U_{v'}\subseteq U_w\), and \(U_v\subseteq U_{v'}\) forces \(U_v\subseteq U_{w'}\). This uses the actual residue incidences only; the graph need not include their transitive closure.

If the original graph is a string graph, for each expanded edge joining different parents choose paths within the parents' two strings to a point in their intersection. An internal edge is drawn within its parent string. For every pair having nonzero weight, the two unions of parent strings are disjoint by the preceding paragraph. The chosen routes, after a small generic polygonal perturbation, are therefore disjoint for those pairs; compactness and finiteness let the perturbation be chosen at once. Consequently (2) is zero. No closure of string graphs under duplicating vertices is being invoked.

More generally, take the drawing of the original graph with even crossings for every pair having nonadjacent, disjoint endpoints. Draw the expanded edges following narrow bundles of their parent edges, or inside a small parent-vertex disk for an internal edge. For two edges with nonzero weight and both having distinct parents, their pair crossing parity equals that of the two corresponding parent edges: they have disjoint endpoint disks and each transverse crossing of the parent edges is replaced by one crossing between any chosen pair of strands. If one edge is internal, its parent-vertex disk is disjoint from the other's bundle. Thus (2) is still zero. This proves the second formulation in Theorem A. Applying §3 supplies exact lifted dot-product equations. The lifted primal basis spans a free direct summand of the prescribed rank, and exact orthogonality to the independent lifted annihilator basis identifies it with that basis's kernel. Indeed the inclusion into the free split kernel reduces to an isomorphism of equal-rank free spaces and hence is invertible over the local ring. The other equations then give all desired inclusions in \(R^d\).

## 5. Arbitrary generator births in three grading directions

The zero module lifts trivially. Otherwise choose any finite list of homogeneous generators in degrees \(s_1,\ldots,s_b\in\mathbb Z^3\), without an order assumption. In grade \(w\), the shifted free presentation has monomial basis indexed by
\[
 J(w)=\{i:s_i\le w\ \text{coordinatewise}\}.
\]
Let \(E_J\subset k^b\) denote the coordinate subspace spanned by the vectors \(e_i\) for \(i\in J\). The kernel in grade \(w\) is \(K_w\subseteq E_{J(w)}\subseteq k^b\). For \(w\le w'\), coordinate inclusion in the free module shows \(K_w\subseteq K_{w'}\). At a grade with zero module component, \(K_w=E_{J(w)}\). The support of nonzero components is finite.

### 5.1. Realize coordinate requirements at remote grade sites

Let \(S_0\) consist of all nonzero grades and their immediate neighbours in both directions along every axis. We need to lift all kernels at grades in \(S_0\), preserve the required adjacent inclusions, and enforce their original coordinate containments. The fixed-coordinate constraint at any \(w\in S_0\) is that the kernel must vanish on labels \(j\notin J(w)\). Instead of imposing this directly in the central region, create a remote test for each such pair \((w,j)\). Choose an axis \(a\) in which \(w_a<s_{j,a}\). Hold that coordinate fixed and increase the other two coordinates one at a time, alternately, starting from \(w\). All grades on this ray have \(j\) inactive. Proceed to an arbitrarily far endpoint \(z\) where the module is zero and both moving coordinates exceed the corresponding coordinates of all births. At that endpoint,
\[
 K_z=E_{J(z)},\qquad J(z)=\{i:s_{i,a}\le z_a\},\quad z_a=w_a<s_{j,a}.       \tag{5}
\]
For each such ray record the finite chain of adjacent steps from \(w\) to \(z\). Keep one globally shared covector variable \(\ell_j\) of residue \(e_j^*\) for each coordinate label \(j\), regardless of how many rays test it. Impose \(K_z\subseteq\ker\ell_j\) at that particular ray endpoint. The covectors are a basis in the residue and remain a basis under any lifting. After an ambient coordinate change using the lifted covectors, all chain inclusions will imply \(K_w\subseteq E_{J(w)}\) at the original recorded grades.

We express these requirements by the primal/annihilator basis variables of §4 at every recorded grade, with the internal orthogonality equations and the equations for adjacent inclusions in \(S_0\) and along the chains. At every zero-component grade take standard coordinate bases of \(K_w=E_{J(w)}\) and of its annihilator. The additional edges are the scalar equations between the standard coordinate basis at \(z\) and the single global covector \(\ell_j\). There is no basis or internal incidence attached to a global covector variable. All edges of this finite expanded graph are now either **kernel edges** (including the internal equations at their parent grade) or **coordinate edges** going to a global covector. Multiple requests for the same equation can be kept as parallel edges for the weighted argument, or merged by summing their weights; nothing hinges on the distinction.

### 5.2. A sector drawing for all the weighted crossings

Use the orthogonal projection \(\pi\) onto the plane perpendicular to \((1,1,1)\). A grade disk is centred at \(\pi(w)\) and has radius \(1/2\). Disks of adjacent grades intersect since \(\|\pi(e_i)\|=\sqrt{2/3}<1\). If two grades are incomparable, their difference has one coordinate at least one and another at most minus one. Projection preserves the difference of those coordinates, so its Euclidean norm is at least \(\sqrt2>1\); the disks are disjoint. Draw each kernel edge inside the union of the disks of its parent grades, with the internal edges inside their single disk. This is possible by the disk overlaps. Any intersection of disks of parent grades implies comparable kernels. Thus the transitivity argument of §4 implies that all intersecting pairs of kernel edges have zero trace weight. This conclusion does not require the full expanded graph to be a string graph.

The remote rays for axis \(a\) project towards the direction \(-\pi(e_a)\): each pair of steps adds \(\pi(e_b+e_c)=-\pi(e_a)\) for the other two axes \(b,c\). In particular each projected ray is a translate of that long vector sequence with one bounded alternating offset. The three limiting directions are separated by angles \(2\pi/3\). Choose three thin disjoint open angular sectors containing those directions, with a positive angular margin. Take a common large circle. Beyond it all relevant ray disks lie in the corresponding slightly narrower sector, the kernel is zero-component, and the active set is determined by that ray's held coordinate alone. This can be made uniform for all rays: there are finitely many starting pairs \((w,j)\), their finite exceptional portions lie in a bounded region, and after both moving coordinates are above all births and the support their projected directions approach the indicated limits. Enlarge the circle by a fixed margin so that if an adjacent-grade edge drawing meets the later routing region, both endpoint grade disks are in the same sector and both are in their single-axis region. Indeed adjacent centres differ by less than one, and beyond a sufficiently large radius the separated angular sectors are more than two units apart; any disk endpoint there is past all exceptional portions. Now take the terminal grade on each ray even farther out in its designated sector.

In an axis-\(a\) single-axis sector, every kernel-edge weight \(u_e\) is a scalar multiple of a matrix unit \(E_{ij}\) with
\[
                           s_{i,a}<s_{j,a}.                      \tag{6}
\]
For a kernel inclusion between its parent grades \(v\le v'\), its vector is \(e_i\) for an active index at \(v\) and its covector is \(e_j^*\) for an inactive index at \(v'\). The cut condition says \(s_{i,a}\le v_a\le v'_a<s_{j,a}\); the internal case is the same with equal grades. A coordinate edge from a terminal grade in that sector has exactly the same form by (5).

Choose a larger circle containing all recorded grade disks. Inside it, route the coordinate edges from their terminal points to separate ports on the circle, staying within their own sector and outside the previous radius and margin. Use one port for each sector-and-head pair \((a,j)\), allowing nearby strands in a small neighbourhood of that port. These sector paths exist without any avoidance requirement within the sector. Intersections between a coordinate edge and a kernel edge along this part have zero trace weight: (6) holds for both edges in the same sector and \(\operatorname{tr}(E_{ij}E_{uv})\) is zero unless \((i,j)=(v,u)\). Two coordinate edges of the same sector also have zero trace weight. Draw every global covector vertex \(\ell_j\) and the remainder of the coordinate edges outside the larger circle: use a narrow bundle for all edges from port \((a,j)\) to that head. Choose a generic representative path for each bundle; the portions inside and outside the circle may be joined in small neighbourhoods of their ports. For bundles with distinct sectors and distinct heads, their crossings can be made transverse and the crossing parity for any pair of strands equals the parity of the representative pair. Such pairs share neither port nor head. Since there are finitely many paths, a common sufficiently narrow arrangement and generic perturbation works for all. This outer region is disjoint from the kernel-edge drawings.

### 5.3. The three-sector cancellation and reconstruction

Let \(s_e\) be any balanced weights on this expanded graph. The only remaining possible contribution to (2) is between coordinate edges of opposite matrix-unit types \(E_{ij}\) and \(E_{ji}\) in distinct sectors. For such a pair of indices the former type can occur only in the sectors with \(s_{i,a}<s_{j,a}\) and the latter only in those with \(s_{j,a}<s_{i,a}\). These are disjoint subsets of three axes. If both are represented at all, at least one type is confined to a single sector. Assume it is \(E_{ij}\), in sector \(a\) (the symmetric case is identical). Every such edge terminates at the same auxiliary vertex \(\ell_j\) and has basis vector \(e_i\). Hence the \(i\)-th coordinate of the balance equation at that vertex is exactly the assertion
\[
              \sum_{e:\,\text{coordinate type }E_{ij}
                         \text{ in sector }a} s_e=0 .
\]
For any opposite-type sector \(a'\), the crossing parity in the outer region is constant between the two relevant bundles \((a,j)\) and \((a',i)\), independently of the individual tails. The weighted contribution is this parity multiplied by the product of the two sector weight sums; it is therefore zero. Summing over all sectors and unordered coordinate pairs proves \(C_*=0\) for each balanced weighting. This is the only step using the number three rather than just the availability of a plane projection.

Apply §3 to the finite expanded graph and the drawing just constructed. The lifted vector and annihilator bases yield split lifted kernels and all their recorded inclusions. Since the global covectors are a basis, the linear map having them as rows is an automorphism reducing to the identity on \(k^b\). Its coordinate change makes the tested covectors the standard coordinate functionals. By every ray chain, each initial kernel at \(w\in S_0\) now lies in \(R^{J(w)}\). At an initial grade with zero component it is equal to \(R^{J(w)}\): the inclusion reduces to an isomorphism of equal-rank free modules. The extra ray grades are not needed in the final module. Set the kernel to be \(R^{J(w)}\) at every unrecorded grade, whose residue component was zero. All adjacent inclusions hold: those where a component is nonzero involve two grades of \(S_0\), and when both are zero the standard coordinate inclusions suffice. A projection from the ambient free space \(R^b\) onto each split kernel restricts to a splitting in \(R^{J(w)}\). Thus the graded quotients \(R^{J(w)}/\widetilde K_w\), with the free monomial degree maps given by coordinate inclusions, are free of the required ranks and reduce to the original module with its maps. The three degree maps commute because the underlying coordinate maps do. This proves Theorem B.

## 6. Exact scope in the lifting problem

De Clercq's Remark 6.5 reports a computer search for a nonliftable finite-length module with the three independent \(\mathbb Z^3\) degrees over \(\mathbb F_2\), and suggests there may be none. Theorem B establishes that suggestion in its full graded scope, including shifts of all generator sites, and over any characteristic-two residue field with a square-zero target kernel. A finite-length module over a polynomial ring over a field is finite-dimensional over that field, since each simple constituent is a finite field extension by Zariski's lemma. It does not show that every commuting nilpotent triple admits such a grading, or settle lifting in the absence of a grading. It makes no assertion in four grading directions, where the known Fano counterexample applies, or for larger powers of the residue characteristic. Theorem A separately explains why the standard three-coordinate string-graph Quot method cannot give a contrary example in characteristic two.

For contrast, the nonlifting Fano incidence is consistent with (3): over \(\mathbb F_2\) the all-one stress on the Heawood graph is balanced, and exactly nine of its edge dot products have integral value two in the zero-one lifts. Its weighted crossing sum is one. White's Heawood result is an earlier specified example of a nonzero topological obstruction; the point here is the general equality of the weighted crossing invariant and the square of the arithmetic stress defect, and its uniform lift consequences.
