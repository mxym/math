# Local log canonical polytopes at marked column configurations

## 1. An anchored forest polytope

Let \(m\ge2\), let \(G_i=(V,E_i)\) for \(1\le i\le r\) be finite simple graphs on a common vertex set, and write \(I_i\) for the ideal of all two-row minors on each pair of \(m\)-row columns joined by an edge in \(E_i\). We assume each graph has an edge. Let \(z=(z_v)_{v\in V}\) be a point over an algebraically closed field. For the local threshold problem discard each \(I_i\) having a generator nonzero at \(z\): it is a unit ideal near \(z\), so its exponent is an unconstrained nonnegative coordinate of the answer. Let \(E\) be the union of the remaining edge sets, retaining the labels \(i\) of each edge. Let \(Z=\{v:z_v=0\}\), and call the other vertices **anchors**, each carrying its direction \([z_v]\in\mathbb P^{m-1}\). Any retained edge joining two anchors joins anchors of the same direction.

Call \(U\subseteq V\) admissible if the anchors it contains have at most one distinct direction. Define
\[
 P_z=\{x\in\mathbb R_{\ge0}^{E}:\ x(E(U))\le (m-1)(|U|-1)
 \text{ for every admissible }U,\ |U|\ge2,\quad
 \deg_x(v)\le m\text{ for }v\in Z\}.
\tag{1}
\]
Here \(E(U)\) is the set of edges induced by \(U\) and \(\deg_x(v)\) the sum of incident weights. An edge that is shared across colors has one mass \(x_e\), which may be divided as \(x_e=\sum_{i:e\in E_i}u_{ie}\), \(u_{ie}\ge0\).

**Theorem A (local mixed threshold).** In characteristic zero the local log canonical region at \(z\) for \(\prod_i I_i^{c_i}\) is precisely the set of nonnegative vectors
\[
 c_i=\sum_{e\in E_i} u_{ie},
 \qquad u_{ie}\ge0,\qquad \left(\sum_{i:e\in E_i}u_{ie}\right)_{e\in E}\in P_z,
\tag{2}
\]
on the retained coordinates, with the other coordinates free. For a single retained ideal its threshold is \(\max_{x\in P_z}x(E)\). Both the effective local region and the individual threshold depend only on the zero pattern and the equality pattern of the nonzero directions. Exact rational queries to (2) take deterministic polynomial bit time in the graph and direction-label input, \(\log m\), and the rational query data. If rational point coordinates rather than direction labels are provided, the labels and discarded colors are computable by exact minors. No numerical algebraic-closure computations are needed by this algorithm.

**Theorem B (fixed residue count and closure).** Given independent edge thresholds \(b_e\) and a truncation length \(L\ge\max(1,\max_e b_e)\), let \(d_v\in\{0,\ldots,L\}\) be the length left after removing the minimum column valuation, with \(d_v=0\) for a zero column. At level \(t\) take the graph with vertices \(d_v\ge t\) and edges \(b_e-2L+d_u+d_v\ge t\), and let \(c_t\) be its number of components, including isolates. A valuation stratum of the geometric contact locus has irreducible closure, and this closure meets the fibre of residue \(z\) if and only if:
1. \(d_v=L\) at every nonzero anchor;
2. every first-level component containing anchors has just one anchor direction.

An actual tuple with fixed residue \(z\) is counted differently: require \(d_v=L\) **exactly** at the anchors, in addition to condition 2. Over a finite commutative chain ring of length \(L\) and residue field size \(q\), in a satisfying stratum the exact count with that residue is
\[
 (q-1)^{s-|V\setminus Z|}
 (1+q+\cdots+q^{m-1})^{c_1-j}
 q^{\sum_v d_v-s+(m-1)\sum_{t=2}^L c_t},
\tag{3}
\]
where \(s=\#\{v:d_v>0\}\) and \(j\) is the number of first-level components containing anchors. The count in other strata is zero. This assertion uses all specified edges, regardless of whether they would be discarded for the local threshold problem. There is no Frobenius threshold inference from (3).

## 2. The closure and residue distinction

In an arbitrary chain ring of length \(L\), write \(\pi\) for a maximal-ideal generator. A column of valuation \(a_v=L-d_v<L\) uniquely factors as \(\pi^{a_v}\) times a primitive column of length \(d_v\). This follows from \(\operatorname{ann}(\pi^{a_v})=(\pi^{L-a_v})\). At an edge with \(b_e>a_u+a_v\), the vanishing of all two-row minors is equivalent to equality of the two primitive directions modulo \(\pi^{b_e-a_u-a_v}\). Indeed a primitive column has a unit coordinate, and using all row minors with that coordinate shows that the other column is a multiple by a unit. No depth beyond \(d_u,d_v\) is needed since \(b_e\le L\). Other edges impose nothing. Thus directions at level \(t\) are constant on each component of the stated graph. Components at higher levels refine those at lower ones, and two different components are never required to have different directions.

Over \(k[t]/t^L\), consider the product of direction spaces \((\mathbb P^{m-1})^{c_1}\) at the first level. Cover it by the standard open charts given by a chosen nonzero coordinate for each direction; do not require any earlier coordinate to vanish on these charts. For every component descended from a first-level component use the same chosen coordinate, normalized to one. Higher layers then have \(m-1\) free coefficients per component. At each nonzero column the primitive representatives are indexed by independent unit scalars, which in a length-\(d_v\) ring have a nonzero leading coefficient and \(d_v-1\) free later coefficients. These are algebraic parameterizations on the open charts, with regular inverses: divisions use an invertible leading coefficient and finite truncation. Each chart is irreducible and all chart preimages meet over a chart where every projective coordinate is nonzero. Hence the entire stratum is irreducible, including the trivial zero-only case. Its dimension is
\[
  D(d)=\sum_v d_v+(m-1)\sum_{t=1}^L c_t .
\tag{4}
\]
It is enough here to work with the reduced locally closed variety of a stratum; the entire contact locus still comes from the original equations.

If its closure meets the residue fibre at \(z\), then \(d_v=L\) is necessary at any anchor, since the zero-residue condition is closed. Two such columns in one first-level component are proportional already before taking the closure, as ordinary nonzero residue columns. Their residue two-row minors are polynomial equations and still vanish at points of that closure, proving condition 2. Conversely prescribe the residue direction of every anchored component and choose all other directions and higher lifts freely. Choose every anchor's residue unit scalar so that its entire residue column is exactly prescribed. Some vertices with \(d_v=L\) may nevertheless have \(z_v=0\); at the selected jet they temporarily have a nonzero residue. Scale each such column by a common new parameter \(s\) independent of the jet variable, keeping all other columns fixed. The scaling preserves every edge equation, and for \(s\ne0\) lies in the same stratum. At \(s=0\) it realizes residue \(z\), proving the closure assertion.

For an actual fixed residue there are no temporarily nonzero columns. A permitted direction in \(\mathbb P^{m-1}\) of the residue field has \(q^{m-1}\) lifts at each next level, using a residue unit coordinate. The first-level choices drop from \(1+q+\cdots+q^{m-1}\) to one in each of the \(j\) anchored components. The scalar representative of length \(d_v>0\) has \((q-1)q^{d_v-1}\) choices except at an anchor, where the exact prescribed residue fixes its scalar modulo \(\pi\), leaving \(q^{d_v-1}\). All higher coefficients remain free, proving (3). The pointwise dependence is on labels for compatibility, not on any field of coefficients of the finite chain ring.

## 3. Local joint codimension and direction assignments

For fixed edge precisions \(b\), let \(g_z(b)=mnL-\dim_{\{z\}} C_L(b)\), where \(C_L(b)\) is the length-\(L\) contact locus and the subscript takes the maximum dimension of a component meeting the residue fibre over \(z\). We use this meaning of dimension along a point, not dimension of the fibre itself. A finite stratification with irreducible strata computes this dimension by taking the largest dimension of a stratum whose closure meets that fibre. Indeed the contact locus is a finite union of their irreducible closed closures, every component is one of those closures, and any meeting closure is contained in a component that also meets. Thus Theorem B characterizes exactly the strata allowed in this optimization.

Set \(a_v=L-d_v\) and \(B=\max_e b_e\) (zero if there are no edges). The usual forest-rank formula [C] expresses the stratum codimension \(mnL-D(d)\) as
\[
 m\sum_v a_v+(m-1)\max_F\sum_{uv\in F}(b_{uv}-a_u-a_v).
\tag{5}
\]
Here \(F\) ranges over all forests. For completeness, threshold \(t\) of the positive weights has rank \(\#\{v:d_v\ge t\}-c_t\), and descending-weight greedy forest selection attains all these ranks simultaneously. Summing these integers and using (4) gives (5); nonpositive weights can always be deleted.

Consequently \(g_z(b)\) is the minimum of (5) over integral \(a_v\in[0,B]\), with \(a_v=0\) at anchors and no component of the positive-weight graph containing unlike anchors. Reducing \(a_v>B\) to \(B\) cannot make any incident edge weight positive, so this bound does not lose feasibility or optimality. It also shows that higher truncation has no effect on the normalized codimension. Such a vector can assign a direction label to each zero column: assign every positive-weight component the direction of its anchors, if any, and an arbitrary existing direction otherwise. If there are no anchors, use one dummy label. Thus the condition on \(a\) is the union, over assignments \(\mathcal W\) of zero vertices to direction blocks containing their prescribed anchor classes, of the linear conditions
\[
 a_u+a_v\ \ge b_{uv}\quad\text{for every edge crossing blocks of }\mathcal W .
\tag{6}
\]
Conversely nonpositive crossing weights imply the same component condition. There is no assumption that two components assigned the same label must have any additional congruence.

For fixed \(\mathcal W\), let \(P_{\mathcal W}\) have the degree bounds at zero vertices in (1), but forest inequalities only on subsets contained in one direction block. No forest bounds are imposed on cross edges. Each \(P_{\mathcal W}\) is bounded: within-block edges satisfy pair bounds and any cross edge has a zero endpoint, which supplies a degree cap. The real relaxation of (5) subject to (6) has value \(h_{P_{\mathcal W}}(b)\). To see this directly, take an unrestricted variable upper bounding the maximum forest sum on the internal edges, and add one inequality per internal forest, including the empty forest (whose row forces nonnegativity). Since cross weights are nonpositive, this does not change the objective. By linear programming duality the signed weights on internal edges are maximized over \((m-1)\) times the internal graphic forest hull (the subgraph is a disjoint union of blocks). The multipliers of (6) are unrestricted nonnegative cross-edge masses. Minimizing the resulting linear expression in \(a_v\ge0\) enforces the degree bounds on \(Z\) and none on the anchors. Equivalently, in the LP with one upper-bound variable, the sum of multipliers of its forest inequalities is \(m-1\), and their average gives precisely the scaled internal forest hull. Bounds \(a_v\le B\) are not needed in this duality computation because capping to \(B\) preserves (6) and cannot increase the minimum. The primal has a feasible value, obtained by setting all zero-column valuations to \(B\), and is bounded below, so finite LP duality applies.

By rounding the zero-column coordinates upward, (6) is preserved and the forest term cannot increase. Thus
\[
 \min_{\mathcal W}h_{P_{\mathcal W}}(b)\ \le\ g_z(b)\
 \le\ \min_{\mathcal W}h_{P_{\mathcal W}}(b)+m|Z|.
\tag{7}
\]
In particular for a fixed ray \(b\), integer dilates have normalized codimension tending to the minimum support in (7). The family of assignments is finite, possibly exponential; the next section removes any need to enumerate it.

## 4. Uncrossing in the presence of incompatible anchors

We show for every nonnegative edge weight \(b\) that
\[
                 \min_{\mathcal W}h_{P_{\mathcal W}}(b)=h_{P_z}(b).
\tag{8}
\]
As a set \(P_z=\bigcap_{\mathcal W}P_{\mathcal W}\): a subset can lie in some block if and only if its anchors are all the same direction, or absent. Thus one inequality is immediate, but equality of support minima does not follow for arbitrary intersections of polytopes.

Take an optimal nonnegative dual solution to the maximization defining \(h_{P_z}(b)\). It consists of a multiplier \(\alpha_v\) for a degree bound at \(v\in Z\) and a multiplier \(\eta_U\) for each admissible nontrivial subset row. Their weighted rows must dominate \(b\) entrywise; their cost is
\[
 m\sum_{v\in Z}\alpha_v+(m-1)\sum_U(|U|-1)\eta_U .
\]
Among optimal solutions first minimize \(\sum_U|U\cap Z|\eta_U\), and then maximize \(\sum_U |U|^2\eta_U\). These extrema exist since the dual optimum set is nonempty and all its variables are bounded by the objective divided by their positive costs. We prove its positive subset rows form a laminar family.

Suppose two positive rows \(U,V\) have different anchor directions and intersect in \(S\ne\varnothing\). Because both are admissible, \(S\subseteq Z\), and \(U\setminus S,V\setminus S\) each retain their own anchors. Replace equal amounts \(\epsilon>0\) of the two row multipliers by the rows \(U\setminus S,V\setminus S\) and by the degree row at each \(v\in S\). They dominate the original rows coefficientwise: within \(S\) each edge is paid twice by degrees, an edge from \(S\) to either difference is paid at least once, and the other counted edges remain. Singletons may be suppressed since their edge row and cost are both zero. The cost difference per unit \(\epsilon\) is
\[
                   [m-2(m-1)]\,|S|\le0 .
\]
If strict this contradicts optimality; if equal the first tie-breaking objective strictly decreases by \(2\epsilon |S|\). Thus positive subsets of unlike directions are disjoint.

For two intersecting incomparable positive rows whose union is admissible, use equal multipliers on their union and intersection in their place. The familiar set union/intersection dominance for induced edge rows ensures feasibility, and the cost is preserved since the intersection is nonempty. The first tie-break is unchanged or decreases if a singleton zero-row is suppressed. If it is unchanged, the second tie-break strictly increases: for \(r=|U\cap V|\), the gain per unit is \(2(|U|-r)(|V|-r)>0\), and suppressing a singleton subtracts one, still leaving a positive gain. This contradicts the tie breaks. Every crossing case is one of these two, since incompatible means each set has a different actual anchor direction. Hence the family is laminar.

Its inclusion-maximal sets are disjoint. Assign each set's zero vertices to that set's own anchor direction when present, and an arbitrary block when absent. Finish the assignment arbitrarily on all remaining zeros. Every positive dual subset row now lies in a single block, since it is contained in a maximal positive set. The unchanged dual solution is feasible for \(h_{P_{\mathcal W}}(b)\) and has cost \(h_{P_z}(b)\), proving the missing inequality in (8). This is where the degree cost at a zero vertex pays for discarding overlap of two incompatible forest inequalities. Ordinary compatible uncrossing alone would not establish it.

**Sharp capacity for the polyhedral identity.** The proof of (8) works with any positive forest coefficient \(\rho\) in place of \(m-1\) and separate positive degree caps \(D_v\) on the zero vertices, provided \(D_v\le 2\rho\) everywhere. In the incompatible replacement the cost difference is then \(\sum_{v\in S}(D_v-2\rho)\); all tie breaks remain valid. This bound is sharp as a universal condition for the support identity. Use a two-edge path whose middle vertex is zero and whose two endpoint anchors have different labels. For \(D>2\rho\) at the middle vertex, \(P_z\) has the two individual edge bounds \(\rho\), giving unweighted total \(2\rho\). In either assignment of the middle vertex, one of its edges is crossing and can itself carry all of \(D\); the branch maximum is \(D\). Thus the corresponding support identity fails. This is a statement about auxiliary polytopes, not an additional hypothesis on the geometric columns.

## 5. Mixed local thresholds and the polynomial algorithm

Relabel the retained colors if necessary and write \(r\) for their number in this section. If there are none, the product is locally a unit and the assertion is immediate. For retained colors and integer contact-order vector \(\ell\ge0\), their joint contact locus has edge thresholds \(b_e(\ell)=\max_{i:e\in E_i}\ell_i\). At the point \(z\), these loci have codimensions \(g_z(b(\ell))\), not the dimensions of their fixed-residue fibres. To recover a rational mixture, take \(p\in\mathbb Z_{\ge0}^{r}\) not identically zero and the ordinary product \(J=\prod I_i^{p_i}\). In length \(L\) its contact locus at order \(L\) is the finite union over \(0\le\ell_i\le L,\ p\cdot\ell\ge L\) of the joint contacts. This follows by adding orders of products and truncating each contributing order at \(L\); a positive \(p_i\) is at least one. The dimension along \(z\) of this finite closed union is the largest such dimension among the constituents, by the same irreducible-component argument as in §3.

Mustaţă's local jet formula [M, Corollary 3.4] then gives
\[
 \operatorname{lct}_z(J)
 =\inf_{\ell\in\mathbb Z_{\ge0}^r,\ p\cdot\ell>0}
                 \frac{g_z(b(\ell))}{p\cdot\ell}.
\tag{9}
\]
Indeed the index is \(L-1\), and in a constituent for order \(L\), \(p\cdot\ell\ge L\), giving the lower bound on the infimum formula; conversely use \(L=p\cdot\ell\) and discard inactive \(\ell_i\) with \(p_i=0\) to get an admissible constituent of no larger codimension. Combine (7) and (8) and dilate \(\ell\) to replace \(g_z\) by \(h_{P_z}\) in (9). Rational approximation and homogeneity allow real nonnegative directions \(\ell\). Allocating an edge's mass to a maximizing eligible color shows this support value is the support in direction \(\ell\) of the projected region (2). As for any downward closed compact convex subset of the nonnegative orthant, only nonnegative support directions are needed; a separating direction can be replaced by its positive part. Then a rational \(c=p/D\) is log canonical exactly when the product threshold is at least \(1/D\), equivalently \(c\) belongs to (2). The zero vector is automatic. For real \(c\), both sets are closed and coordinatewise downward closed (for the log canonical set use the local log-resolution inequalities [LM]). Approximation from below by nonnegative rational vectors gives equality. Subject to the unit colors already distinguished, this proves Theorem A.

For polynomial strong separation in (1), every admissible subset is contained in the zero vertices plus one anchor class (or just all vertices when there are no anchors). Work successively on these at most \(n\) induced subgraphs. Test any proposed nonnegative \(x\) by maximizing \(x(E(U))-(m-1)|U|\) over nonempty subsets of the subgraph, for example by one maximum-weight closure computation with each possible vertex forced in turn. Give edge nodes benefits \(x_e\), vertex nodes costs \(m-1\), and force selected edge nodes to include their endpoints. A source/sink cut with implication capacities larger than the sum of finite capacities computes this closure; force membership of a vertex by another such arc from the source. Maximization above \(-(m-1)\) finds precisely a violated subset. Nonnegativity and the degree caps are checked directly. All edge boxes hold since every retained edge's two-end subset is admissible. Thus a bounded allocation extension of (2) admits rational polynomial strong separation, and standard separation/optimization computes membership, optimization and witnesses. In the full local region, inactive color coordinates are free, so any linear support query with positive coefficient there is immediately unbounded; otherwise those coordinates can simply be set to zero.

For example, in the two-row \(K_{2,2}\) let the two vertices in one bipartition class be nonzero and the other two zero. If the two anchored directions coincide, \(P_z\) has every forest constraint and a spanning path is feasible; the local threshold is three. If they are distinct, assign each zero vertex either label. Its edge to the oppositely labelled anchor is a cross edge, and can take mass two independently of the other zero vertex's cross edge. Thus every \(P_{\mathcal W}\) has support four in the all-ones direction, which is also the bound given by the two zero-vertex degree caps. By (8) the local threshold is four. The zero pattern and graph are unchanged. This example and the fixed-residue calculation originate in the exploratory local-checkpoint argument; the mixed anchored polytope and the incompatibility uncrossing remove the assignment search.

## References

[C] [Mixed log canonical polytopes of generalized binomial edge ideals](https://github.com/mxym/math/tree/71b10a3f06479606b4888bdd10fb2771e2852879/research/euclidean-tensor-geometry/theoretical-cryptography/mixed-binomial-edge-lct-polytopes), fixed accompanying dossier. This computes the global/origin contacts, where all vertices are zero and there are no distinct anchors.

[M] Mircea Mustaţă, [Singularities of pairs via jet schemes](https://arxiv.org/pdf/math/0102201v1), J. Amer. Math. Soc. 15 (2002), 599–615, Definition 3.2 and Corollary 3.4 on dimensions along closed subsets.

[LM] Anatoly Libgober and Mircea Mustaţă, [Sequences of LCT-polytopes](https://arxiv.org/pdf/1002.4163v3), Math. Res. Lett. 18 (2011), 733–746, §2, especially the equations including precisely the divisors whose images contain the local point.
