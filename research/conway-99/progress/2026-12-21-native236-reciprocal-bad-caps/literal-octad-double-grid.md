# Literal 339 folds, matching octads, and the double-grid price

Zhang, Yongxian

Work with actual signed-unit native fields in the Conway parameter graph. A saturated 236 here means a true charge-two cost-36 field with positive graph \(3K_2\sqcup K_1\), whose three positive edges have negative caps. For a vertex set or signed vector write \(D=(3I-A)\) applied to its characteristic or signed vector. The station identities are
\[
 \|D_s\|^2=21\|s\|^2-7s^\top As+2(\sum s)^2,\qquad
 f\cdot D_s=7f\cdot s+2a\sum s
\]
for an eigenfield \(f\) of charge \(a\).

## Literal fold equivalence

For a saturated \(g\) on \(P=X\sqcup\{q\}\), its fold \(w=D_P-2g\) has charge three and cost 39. Suppose it is literal \(w=D_{\{q,a,b\}}\) for a triangle. More generally the triangle's positive sites must all be old positive sites or old negative degree-one sites: at a non-positive point the fold equals \(2-d_P\) on old negatives and \(-d_P\) on old zeros, while it is zero at the endpoints in \(X\) and \(+1\) at the isolate \(q\). Thus \(q\) is one triangle point and \(a,b\) are old negative degree-one sites. Their common old positive is \(q\); they form an isolated negative edge in \(g\). Consequently \(Y=X\cup\{a,b\}\) induces \(4K_2\). The fold equation rearranges to \(g=\frac12D_Y-D_{\{a,b\}}\). Adding the edge to \(g\) gives a true 460: both endpoints become positive, \(q\) becomes negative, and every other contacted old site is zero because the two old negatives were isolated and had only the one positive cap. A true 460 has positive-edge endpoints with 13 old negative neighbors, so its eight positive sites exhaust \(8\cdot13/2=52\) common-positive slots, exactly the global budget \(2\binom82-4=52\). Every outer vertex consequently sees zero or two members of \(Y\). Call such a set a matching octad.

Conversely a matching octad gives a true 460 \(\tfrac12D_Y\). Every edge \(E\) in the octad has negative cap, because its unique triangle cap is outside \(Y\) and sees both edge endpoints. Subtracting \(D_E\) produces a true 236 with three positive edges (the other octad edges) and one positive isolate (the cap of \(E\)). Each surviving matched edge retains its negative cap: an outer cap sees exactly its own two octad points and hence is not adjacent to \(E\). Its fold is literal, with that cap and \(E\) as triangle. The reverse reads the two old negative vertices from the fold and hence reads \(Y,E\). Thus if \(L\) counts literal-fold saturated 236 fields and \(O\) matching octads, \(L=4O\).

## Oriented neutral grid incidence

For each matching octad \(Y\), take any of the six choices of two positive match edges, and make the other two match edges negative. The resulting signed eight-vector \(s\) gives a true native neutral 028 \(f=D_s/2\). (On \(Y\) the values are precisely the signs; outside \(Y\) there are zero or two contacts, producing a unit value or zero.) Call this an oriented grid. The two selected positive edges are good and each has precisely the other two selected negative edges in its anticomplete negative set (the fifth site is the cap of the other selected positive edge, and is isolated in that anticomplete set). Equivalently direct subtraction gives \(D_E-f\) equal to one of the literal-fold saturated 236 fields of the octad.

Conversely, in a true native 028 \(f\), suppose two distinct positive edges each give a literal-fold saturated 236 by \(D_E-f\). This is a grid pair whenever the two positive edges share their two anticomplete negative edges. In that case all four edges are pairwise anticomplete except the edge interiors, since the positive edges are isolated and the old anticomplete 5-set of a saturated source is \(2K_2\sqcup K_1\). Their signed eight-vector \(s\) satisfies
\[
 \|D_s-2f\|^2=112+112-2\cdot 2\cdot 56=0,
\]
so \(f=D_s/2\) and the same even-contact argument gives the octad. More directly the formula in the previous section reads the grid from any single literal-fold saturated flag. Thus distinct grids of the same \(f\) cannot share a positive edge. Applying the same argument to \(-f\), they cannot share a negative edge either.

Each shore of a true native 028 has at most five edges, so at most two grids can give the same oriented \(f\). Let \(I_{\rm grid}\) be the number of oriented unit 028 fields with at least one grid, \(I_2\) the number with two, and \(I\) the oriented unit 028 population. Their exact incidence relation is
\[
 6O=I_{\rm grid}+I_2,\qquad 3L=2I_{\rm grid}+2I_2\le2I+2I_2.
\]
This is a literal supply restriction, not a claim that all native 339 folds are nonliteral or that either \(O\) or \(I_2\) is small.

## Structure of a double grid

Write the two disjoint octads as \(Y=A\cup B\), \(Y'=C\cup D\), with \(A,C\) positive and \(B,D\) negative in \(f\). Each of the four blocks is \(2K_2\). The same-shore edge quota leaves no edges between \(A,C\) or \(B,D\) (four already used), and the octads omit \(A\)-\(B\) and \(C\)-\(D\). The four 4-point blocks therefore induce two disjoint cubic 8-site graphs, on \(A\cup D\) and \(B\cup C\): each vertex sees precisely two sites of the other octad by even contacts and the actual sign of \(f\). Each cubic graph is connected because two components would be two \(K_4\)'s, forbidden by \(\lambda=1\).

Put \(r=f-1_A-1_C+1_B+1_D\). Subtracting the two grid identities from \(D_f=7f\) gives \(D_r=3f\). On the 12-site support of \(r\) this means \(Ar=0\). Each sign's residual graph has at most one edge. Hence either the residual support is independent (the original shores each have four edges), or both residual shores have one edge and their cross edges match the four endpoints in a square (the original shores each have five edges). In either case every old \(f=0\) point sees equal numbers of residual sites of each sign.

A fixed pair of octads determines at most one *unordered* double-grid split: the two cubic connected components determine the signs up to reversal. A fixed octad has only three sign splits up to reversal, and each has at most one partner. If it has partners for two distinct splits, their intersection lies among its four match-edge caps, because any shared outside point has exactly two contacts to the fixed octad, and its contact pair must lie in the same half under both partitions. This forces both contacts to be the endpoints of a single edge of the fixed octad. In the half corresponding to a pair of match edges, a partner uses either both of their caps or neither: the four outside partner sites each have two label contacts in that half, and each old half-vertex receives two contacts, forcing equal internal-label counts for the two old edges. If caps are used, they must be paired to one another, since a cap of an old match edge is anticomplete to all sites labeled by an endpoint of that edge (its only common neighbor with an endpoint is the other endpoint).

It remains to price or exclude multiple partner splits. In particular, partner degree at most one would imply \(5O\le I\) and \(L\le4I/5\); the present argument does not prove that degree bound.

## Productive-path competition (with Layout)

If \(p(f)\) counts the positive \(P_3\) components in an oriented true native 028, then an oriented grid uses two isolated positive edges, a disjoint pair from each other grid and from the two edges of every counted \(P_3\) component. Thus \(2k(f)+2p(f)\le e_P(f)\le5\), giving \(k(f)+p(f)\le2\) by integrality. Sum across orientations: \(\sum k=3L/2\). If \(P_{\rm prod}\) counts any injectively marked subset of those actual positive \(P_3\) components (in particular the productive native 339 path lifts), then
\[
 \boxed{3L+2P_{\rm prod}\le4I.}
\]
Do not substitute all raw path atoms for this actual-unit count unless separately proved. In particular the displayed row is not by itself a lower bound on graph-wide nonliteral saturation; it prices it jointly with a separately verified saturated-source requirement.

## A 151 inventory for double grids

In the double-grid notation let \(U=A\cup D\) and \(V=B\cup C\) be the two anticomplete cubic eight-site components. The two grid representations give \(D_U=D_V\). Any outside site touches \(U\) and \(V\) equally often, at most twice: in a single octad it has at most two contacts and, if two, the signed label is prescribed by \(F\); applying the two grid labels gives either two contacts across distinct components, one in each component, or four contacts divided two and two. Thus \(h=-1-D_U\) is a true native 151, with \(U,V\) as isolated cubic negative components. It has 20 positive sites (two contacts to each block), 48 zero sites (one to each), and 31 negative sites. The counts follow from \(\sum_{\rm outside} d_U=88\) and \(\sum_{\rm outside}\binom{d_U}{2}=20\).

A fixed \(h\) and pair of cubic components \(U,V\) determine \(\pm F\) at most once. Each of the 48 one-touch exterior sites gives an edge in a bipartite multigraph between its one \(U\) and one \(V\) neighbor. Each vertex has degree six in this multigraph: its positive degree in \(h\) is five from its three negative neighbors and the charge-one row, leaving six one-touch neighbors. Each pair has multiplicity at most two, so simple degree at least three. The prescribed sign sectors \(A,B\) and \(D,C\) each have size four plus four, with cross relations only within each sector (even contact into either octad). Within a sector simple degree at least three forces connectedness, so these sectors, and therefore \(F\) up to reversal, are read by components. At most three cubic eight-site components can fit in the 31 negative sites of \(h\), yielding \(I_2\le6\,U_{151}^{\rm two\ cubic}\) where the right side counts only actual true native 151s with two such components. This without an upper bound on that narrow 151 stock is not an exclusion.
