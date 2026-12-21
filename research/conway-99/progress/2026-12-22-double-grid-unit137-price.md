# Price of nonregular or cubic double-grid 028s in unit native137

Zhang, Yongxian

Let \(f\) be an oriented true native028 whose four positive and four negative edges are two disjoint literal grids and whose remaining six sites of each sign are isolated. A grid \(A\sqcup B\) consists of two positive and two negative isolated edges, across which all contacts vanish, with \(2f=D_A-D_B\). Count a double-grid **once per sign-pair** \(\{f,-f\}\). It is regular when all relevant two-by-two cross blocks between the two different grids are perfect matchings. It is bad if it is not regular, or if it is regular but one of its cubic crossed components is a cube. Let \(L_{\mathrm{bad}}\) count these sign-pairs. Then
\[
                 L_{\mathrm{bad}}\le 6U_{137}.
\]
Here \(U_{137}\) is the graph-wide unit native137 population. The argument is physical, and does not require \(Q=0\) elsewhere or a premise on negative triangles of 337.

## Reverse a grid and read back its octad

Write the original grid as \(S=E_i\sqcup E_j\sqcup B\), where \(E_i,E_j\) are the positive edges. The half station vector \(v=D_S/2\) is integral and native; it has charge four and norm 60 with eight positive singles exhausting its signed defect. On every exterior vertex the octad degree is zero or two. For the mark \(E_i\),
\[
 g=D_{E_i}-f=D_X-v,\qquad X=E_i\sqcup B.
\]
Its positive graph is the three edges of \(X\), plus the unique isolate \(q_j\), the old cap of omitted \(R=E_j\). Indeed the only possible exterior positive touches both omitted endpoints and no other octad roots. These two omitted endpoints become negative and form the permanent negative-negative link axis \(R\) at \(q_j\). The fold is explicitly literal:
\[
 D_{P(g)}-2g=D_R+d_{q_j}=D_{R\cup\{q_j\}} .
\]
Thus \(g\) recovers \(q_j\) as its unique positive isolate, reads the omitted matched edge \(R\) from the other two positive sites of the fold triangle, and reads \(S=R\sqcup(P(g)\setminus\{q_j\})\). No \(g\)-zero sees two positives, since it would give \(-2\) in this literal fold. In particular this inverse does not ask for absence of false native339s elsewhere.

Every good edge in a literal grid recovers its grid by this reverse and fold. Hence if two literal grids use the given four edges, the unordered pair of grids is unique. There is no additional choice of grid pair for the count above.

A \(g\)-negative vertex in \(N(q_j)\) other than the two ends of \(R\) is outside \(S\) and misses \(R\): each edge joining \(q_j\) to an end of \(R\) has its unique cap at the other end. By \(g=D_X-v\), the vertex sees exactly two members of \(X\). They may be two ends of one edge, or one end of each of two of the three edges. We do not assume that the four physical octad caps are mutually nonadjacent.

## Two kinds of bad grids, and disjoint inverse flags

First suppose a literal grid's negative cap \(q_i\) of \(E_i\) is not old isolated. It then lies in a matched edge of the other negative grid, say \(q_iq_j\), since the two negative edges of its own grid miss \(E_i\). The vertex \(q_j\) misses \(E_i\): the edge from \(q_i\) to either end of \(E_i\) already has the other end as its unique cap. As an old negative root of the second octad, \(q_j\) has exactly two contacts among the first grid's four positive roots, hence is exactly the cap of \(E_j\). The physical cap \(t\) of \(q_iq_j\) is old positive by the literal station identity of the second grid. It lies in neither grid: the second octad induces \(4K_2\), and \(q_i,q_j\) have disjoint first positive neighborhoods. Therefore \(t\) is an old positive isolate, and misses either marked positive edge.

In the reversal at \(E_i\), the isolate is \(q_j\); the pair \(q_i,t\) is a negative-negative axis at \(q_j\), additional to \(R=E_j\). In the other reversal \(E_j\) gives the distinct axis \(q_j,t\) at isolate \(q_i\), additional to \(R=E_i\). These are different \(g\)'s, since the distinct disjoint matching edges give distinct station sums. In each of these two additional slots at least one endpoint has its two contacts in \(X\) on the single marked edge that was reversed.

Conversely if every opposite grid cap is old isolated, all the blocks are regular. For a marked \(E\), the only two old opposite matched edges wholly missed are those in its own opposite grid (the five opposite sites missing \(E\) are those four ends plus an isolate). If in the other grid one end is touched and the other misses, the touched end is not the old cap and so meets \(E\) only once. It becomes \(g\)-zero and sees its retained mate plus an end of \(E\), a contradiction to the literal fold. Thus both ends are touched; symmetrically both ends of \(E\) are touched by the other edge. These contacts form a perfect matching, since three contacts would give two triangles sharing an edge. Consequently every nonregular double grid pays the two additional axes just described.

Now suppose the grid is regular but has a cube component. By the [exact cube/cube and mixed cube/Möbius exclusion](2026-12-22-pure-double-grid-mixed-core/README.md) **conditional on distinct old hats per shore**, the two grids have a common physical cap \(q\) for two good edges of a sign. Use the orientation in which those good edges are positive. Mark the other edge of one of the grids. Its reversal \(g\) has \(q\) as its isolate, and the capped edge from the other grid is an additional negative-negative axis \(ab\) at \(q\). Here **each** end of \(ab\) has its two contacts in \(X\) on two different matched edges: it lies in the other grid, and the two original opposite edges of the first grid both meet it through the full cross blocks. Thus this slot does not have the contact profile of any of the two selected nonregular slots.

For a fixed additional slot \((g,q,ab)\) of the latter regular-cube type, the two-contact profile recovers the marked \(E\): either endpoint misses exactly one edge of \(X\), and they must miss the same \(E\). Hence \(f=D_E-g\) is unique. For a slot of the nonregular type, at least one endpoint contacts both ends of the chosen edge \(E\). Each endpoint can do this for at most one edge since it has exactly two contacts into \(X\). There are at most two distinct possible \(E\), hence at most two sign-pairs. Regular cube sign-pairs pay one slot with multiplicity one; nonregular sign-pairs pay two distinct slots with multiplicity at most two. Their two contact profiles are disjoint. This proves that \(L_{\mathrm{bad}}\) is at most the number of additional slots, with no extra factor from choosing signs or grid edges.

## Unit137 inverse at the zero-zero axis

At the unique \(g\)-isolated positive \(q\), the link has eight negative and six zero vertices. Each vertex belongs to a single link axis, so the number of negative-negative axes minus the number of zero-zero axes is one. After removing the single permanent \(R\), the additional negative-negative axes are in bijection with the zero-zero axes. This is a bijection on physical marked slots, not a reflection or a claim about adjacencies: order both finite sets arbitrarily in the same fixed vertex-labeling and match them. Keep \(g,q\) in the key.

For a zero-zero axis \(a,b\) at \(q\), set \(u=D_{\{q,a,b\}}-g\). The triangle has charge three and norm 39; its inner product with \(g\) is \(11+4+4=19\). This gives native charge one and norm \(39+36-38=37\). The marked endpoints \(a,b\) become \(+1\), and \(q\) becomes zero. Every exterior point sees the triangle at most once. All other old positives of \(g\) miss it, since \(q\) is isolated and each of \(a,b\) is a zero seeing no other positive. Thus \(u\) is genuinely unit. Its positive edge \(ab\) is isolated, because every exterior new positive is an old negative missing the whole triangle. Given \((u,ab)\), the unique physical cap recovers \(q\), then the station reflection recovers \(g\), and thus the marked zero-zero axis. There are at most six marked isolated positive edges of a unit137, since its positive shore has 13 sites. This proves the asserted coefficient. In an oriented field census the corresponding bound is \(12U_{137}\).
