# Empty nonliteral native 339 stock: the surviving Hoffman inventory and a spread transfer

Zhang, Yongxian

Work on the rank-38 last-six support {016,020,125,127,226,337}. No condition on the negative triangles of any 337 is imposed. Here "native" means original seven-residue zero, not eligibility in one varying maximal extension or an averaged count. All charge-positive fields count only the positive-charge representative; neutral fields count both signs. Write
\[
 H=C222,\quad L=C339-231-22H.
\]
Exactly 231 native 339s are triangle stations \(D_T\). The other expressly subtracted class is \(d_p-1_C\) for a native 22-coclique \(C\) and a point \(p\in C\). They are exactly the 339s with a \(+2\): the defect \(\|b\|^2+\sum b=6\) leaves no other positive sites, and the row at \(p\) shows every neighbor is negative. Thus \(L\) counts all remaining native 339s (both unit and single-negative-double). Do not interpret \(L=0\) as all raw339s absent.

## Exact inventory under \(L=0\)

Two exact 138-axis identities give
\[
 \frac{43671209}{11683560}\le H\le\frac{673167514}{102566865}
 \quad\Longrightarrow\quad H\in\{4,5,6\}\quad (L=0).
\]
The two certificate rows have respectively 49 and 43 nonnegative terms and 40 and 25 signed equality terms. Both use neither a triangle-free inequality nor a \(\Theta=0\) hypothesis. They are global original-site counts.

Here are the supplementary rows and scopes. Use the canonical final 138-coordinate atlas described in the published [station-atlas package](../2026-12-21-rank38-five-support-54/README.md), and the already certified exact geometric rows from the [six-stock archive](../2026-12-21-rank38-final-six-stock-bounds/README.md) (same face and same normalization; the selected 41 geometry rows are reproduced as raw indexed atom combinations in certificate.json). The absent-family equations are native \(U=0\) at types 018,024,026,121,230 where used. The normalization is \(\mathbf o=1\). The ordinary global bounds used are \(G337\ge97150\) (`2026-12-21-rank38-last-six-337-high-joint/README.md`) and \(G014\le4\) (no 024/230, [original-site Fano-four table](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md)). \(C222,C339\) are actual native counts, not multiplied by 344. \(G337\) is the existing graph-wide actual normalization, not a native 337 count.

Set \(T=C123-99\), \(E=693\,\mathrm{atom770}\), \(I=C028-12T+2E\), \(R=693\,\mathrm{atom486}\). Thus \(T\) counts the native nonstation true123s, \(E\) counts their unordered positive edges, \(I\) counts oriented native unit028s and \(R\) counts unordered positive-single edges of all oriented native raw028s. In all these rows the base chart pair counts are per ordered graph edge, so multiply by 693 for an unordered-edge incidence. The identities and shape checks are in `2026-12-21-last-six-native28-unit/README.md` and `2026-12-21-last-six-native28-edge/README.md`. The two-station count used is
\[
 8316\,\mathrm{atom420}+1386\,\mathrm{atom784}
 =196I+1716T-372E;
\]
this is the published `2026-12-21-native137-028-atom420-demand.md` row, with ordered nonedge/edge factors 8316/1386. No scaled or averaged form of this identity is substituted.

The positive-edge transport in `2026-12-21-native028-positive-edge-high-shell-transport/README.md` shows \(L\ge T+E\): each true native123 has \(1+e(P)\) negative edges, and flipping on such an edge gives a native 339 with a unique positive edge and inverse. These images are disjoint from literal triangles and \(+2\)s. Hence \(T=E=0\) when \(L=0\). In particular below the D-rows only claim the stated validity under \(L=0\), which is all the certificate asserts.

Let \(D=99\,\mathrm{nonneg}(C,(-1,37,-1))\) in the atlas, the exact number of positive-single coordinate flags on native charge-one norm-37 fields (apply sign to the raw negative-charge atlas entry). For any oriented unit native028 \(f\), every \(j\) in its 14-positive shore gives \(d_j-f\), a native charge-one norm-37 field with its sole \(+2\) at \(j\). Every input is recovered from the output at this \(+2\). Its positive-single sites are exactly the f-negative sites missing \(j\), so its contribution is \(10-d_{P(f)}(j)\) because \(f\) has opposite-shore degree \(4+d_{P(f)}(j)\) there. Summing over \(j\) gives \(140-2e(P(f))\ge130\). Consequently \(D\ge140I-2R\) and \(D\ge130I\). Since \(T=E=0\), these are exactly the verifier's `tightdouble` and `doublesite` rows including their displayed zero additive terms. This step uses only the unit 028 stock, never an unproved entire raw-stock upper bound.

Run `python3 verify.py PATH/TO/rank38-135040-transfer-reduced.json.gz` with the supplied `certificate.json` adjacent to it; the standard library check recovers both exact target vectors. To replay geometric row provenance independently use the six-stock archive's `geometry.py 016-020-125-127-226-337` and compare its named raw combinations to `certificate.json`. The earlier numerical witness at \(L=0\) was a continuous relaxation, not an existence proof or an integer solution.

## The one-intersection graph and the conditional four-way transfer

Two distinct native \(C_i\) meet in one or eight (their signed difference has squared norm \(44-2|C_i\cap C_j|\) divisible by 14, and native norm 14 is empty). Draw the edge for intersection one. Suppose this graph contains a triangle. For its three cocliques \(C_1,C_2,C_3\), the field \(g=1_{C_1}+1_{C_2}+1_{C_3}-1\) has charge three and norm 39, and is native. If the three pairwise intersection sites are distinct, these are the three positive sites, pairwise independent because any two lie in a common coclique. This is a unit nonliteral native 339, contrary to \(L=0\). Thus all three meet in the same point \(p\); their known unique fourth block completes the far 84 into four independent 21-sets (see `../../unpublished-neighbor-sieve/shared-norm-18/hoffman-bisection.md`). The fourth coclique is native by that completion's exact level-seven addition identity, or directly by subtracting \(d_p\) from \(g\) at its \(+2\).

If there is an additional native coclique \(C\) missing \(p\), it has exactly four neighbors of \(p\), so its 18 other sites in the four far blocks split into two intersections of size eight and two of size one. The latter two original cocliques together with \(C\) would give a one-intersection triangle at three distinct points, forbidden. Thus every additional native coclique contains \(p\), and its four overlaps with the tetrahedron are necessarily \(8,8,8,1\) by summing the 21 far contacts. This does not force the one-intersection graph to contain a triangle.

Now fix any actual charge-three 337 \(b\) and one actual native completing quartet through \(p\). (This part no longer requires \(L=0\) once the quartet exists.) For a native \(C_i\) the allowed intersections \((|P_b\cap C_i|,|N_b\cap C_i|)\) are \((0,5),(0,12),(1,6),(2,7),(2,0)\) by the prior `2026-12-21-native-hoffman-337-to-135-fives.md`. Their \(b(C_i)\) values are respectively \(-5,-12,-5,-5,2\). Let \(n_{12}\) and \(n_{\rm ext}\) count the second and fifth cases across the four members. On physical coordinates
\[
 \sum_i 1_{C_i}=1+d_p,\qquad \sum_i b(C_i)=7b(p)-27.
\]
It follows that \(n_{12}-n_{\rm ext}=1-b(p)\). Moreover \(n_{12}\le2\): for three such members \(S_1,S_2,S_3\), the field \(v=-b-\sum_i1_{S_i}\) has charge \(3\) and squared norm \(37+66+6-72=37\), yet \(v(p)=-3-b(p)\le-2\), impossible for a raw337, which is always unit. Thus the quartet supplies at least two (exactly two) \(N=12\) flags when \(b(p)=-1\), at least one when \(b(p)=0\), and none is forced when \(b(p)=1\). Each is the genuine unit135 transfer \(b+1_C\). This is a per-mark physical forcing condition, not a uniform-cover assumption and not a graph exclusion.

## Three exact consequences of an actual native Hoffman four-spread

Let \(C_1,\ldots,C_4\) be four **actual original-native-zero** Hoffman cocliques through \(p\), meeting only there, so their far 21-sets partition the 84 sites outside \(N[p]\) and \(\sum_i1_{C_i}=1+d_p\). These conclusions are conditional on the four-spread, not on \(C222=4\) alone. The empty-extra-native339 hypothesis is only one way to reduce the one-intersection graph to seeking such a spread. Once the spread exists, none of the consequences below requires the raw nonliteral339 inventory to vanish.

### Genuine 135 in all three site layers

Write \(B_s\) for the actual genuine337 count with \(b(p)=s\), and \(U_s\) for the actual true unit135 count with \(f(p)=s\). The already proved five-type intersections give \(n_{12}-n_{\rm ext}=1-b(p)\) for the four \(C_i\)'s, with \(n_{12}\) counting intersections \((0,12)\) and \(n_{\rm ext}\) counting \((2,0)\). The former flag maps to the unit135 \(f=b+1_C\).

This map, counting just the fixed quartet, is injective across all input flags: any inverse \(C\) contains 10 of the 12 positive sites of the output, so two distinct inverse \(C\)'s would intersect in at least eight instead of one. It follows that \(U_0\ge2B_{-1}\) and \(U_{+1}\ge B_0\).

There is a second map for \(b(p)=-1\). Its \(n_{12}=2\), since \(n_{12}\ge2\) and the earlier raw337 argument forbids three. Write \(C,D\) for these two. The field \(g=-b-1_C-1_D\) has charge one and cost \(37+44+2-48=35\). On \(C\cup D\) both original positive sites are absent, so all coordinates except possibly \(p\) are unit, and \(g(p)=-1\) as well. It obeys \(g(C)=g(D)=12-22-1=-11\). No third member \(E\) can give the same value: \(g+1_C+1_D+1_E\) would have charge \(-5\) and cost \(35+66+6-66=41<55\). Thus \(g\) uniquely recovers the unordered pair \(\{C,D\}\) inside the fixed quartet and then \(b\). This proves \(U_{-1}\ge B_{-1}\), giving the total \(U_{135}\ge3B_{-1}+B_0\). It is not assumed that the positive or negative site population is uniform.

For \(b(p)=1\), no \(N12\) can occur because all four \(C\)'s contain \(p\), hence \(n_{\rm ext}=0\). For \(b(p)=0\), two \(N12\)'s really remain possible at this level: they require one extreme \(C_0\), which holds both positive roots and misses all negatives. In that case the same \(g\) is **raw135 with unique negative double at \(p\)**, not a unit135. Its positive ordinary sites follow from the previous formula; it has no negative-single neighbor of \(p\), since both original positive roots lie in \(C_0\) and miss \(p\). Thus \(g+d_p\) is a true unit234 with \(+1\) at \(p\) (and no positive neighbor of \(p\)).

### Exact 444 intersections and the exceptional 234 transport

Let \(R\) be the 44-negative shore of any genuine pure \(444=-1_R\). For each native \(C_i\), the seven-pairing of centered fields gives
\[
 |R\cap C_i|-88/9\equiv0\pmod7.
\]
Because \(|R\cap C_i|\le22\), write \(k_i=|R\cap C_i|\in\{2,9,16\}\). Also
\[
 \sum_i k_i = 36+7\,\mathbf1_{p\in R}
\]
by \(1+d_p\) and the charge-four row. If \(k_i=2\), then \(b=1_R+1_{C_i}-1\) is charge three, squared cost \(|R\cap C_i|+|V\setminus(R\cup C_i)|=33+2k_i=37\), hence a true337. Its two positives are \(R\cap C_i\) and it misses \(C_i\) on its negative side, so it is an extreme flag. If \(p\in R\), this would give \(b(p)=+1\), excluded for an extreme above. There cannot be two \(k_i=2\) in any case: forming \(b\) from one gives \(b(C_j)=2+1-22=-19\) on the other, contrary to the five-type list.

It follows that the complete possible overlap signatures are:
* if \(p\in R\), \((16,9,9,9)\);
* if \(p\notin R\), either \((9,9,9,9)\) or \((2,9,9,16)\).

In the second \(p\)-outside signature the unique two-intersection \(C_0\) gives \(b(p)=0\) with its one extreme and its two \(N12\)'s at precisely the two nine-intersections, since their \(b(C)=9+1-22=-12\). Conversely any \(b(p)=0\) with two \(N12\)'s gives the pure444 \(R\) by \(1_R=b+1-1_{C_0}\); indeed this is binary, has size 44, and is an affine field with the required type. Thus the exceptional 337 flags and the \(444\)'s of the \((2,9,9,16)\) profile correspond exactly.

In either profile that has a 16-intersection, let \(C_3\) be that unique member. The map \(R\mapsto -1_R+1_{C_3}\) is the genuine unit234 of norm \(44+22-32=34\), with six positive sites in \(C_3\). This is injective among all \(R\) in these profiles: two quartet members containing all six positives would intersect in more than one. The output has \(p=0\) for \(p\in R\) and \(p=+1\) for exceptional \(p\notin R\). In the exceptional case it is exactly the earlier \(g+d_p\), because \(b=1_R+1_{C_0}-1\) and \(\sum_i1_{C_i}=1+d_p\).

### No true Fano 014 anywhere if the native four-spread exists (rank 38)

A physical true014 belongs to at least one maximal seven-extension \(H\). Every native \(C_i\) is eligible in that same \(H\). The [exact Fano–coclique intersection table](../2026-12-21-222-fano-gram-populations.md) says that the only two endpoint cocliques have seven-classes \(3F,-3F\), while every other eligible coclique meets each Fano shore in one point. In rank 38 native true014 is absent, so none of the original-native \(C_i\) is an endpoint. Therefore for the positive shore \(S\) of seven points,
\[
 4=\sum_i |C_i\cap S|=\langle1+d_p,1_S\rangle
   =7+3\,\mathbf1_{p\in S}-d_S(p).
\]
The same table gives \(d_S(p)=0\) on \(S\) and on its 15 zero-height points, \(4\) on the negative Fano shore, and \(1\) on the other 70 sites. These leave \(10,7,3,6\), not 4. This exclusion uses only the actual native four-spread and rank 38, not \(L=0\) nor \(\theta=0\). The scalar 138 model with both \(L=0,G014=0\) still admits continuous controls at each \(C222=4,5,6\) even with \(\theta=0\); no exact feasible graph or whole H branch is claimed.

## A three-coclique constraint without a four-spread

Assume the extra native stock \(L\) is zero. Suppose three distinct native cocliques \(A,B,C\) have \(|A\cap B|=1\), \(|A\cap C|=|B\cap C|=8\), and let \(p\) be the point in \(A\cap B\). Then \(p\in C\). To prove this, put \(d=1_B-1_C\), a genuine native neutral norm-28 field with independent signed shores, and \(h=d_p-1_A\), a native raw339 with a positive double at \(p\). If \(p\notin C\), then \(h\cdot d=7(1)-(1-8)=14\), and \(h-d\) is another native raw339 of squared norm 39 with value \(+1\) at \(p\). Under \(L=0\) it must be a literal triangle station \(D_T\), since the only other class has a single positive double and no positive singles. But \(D_T\cdot d=(h-d)\cdot d=-14\) is impossible: the independent shores give \(|D_T\cdot d|=7|\sum_{v\in T}d(v)|\le7\) for any triangle \(T\). This constrains the one-intersection graph even when it has no triangle, without asserting that this entire branch is empty.

## All three spread transfers preserve absence of negative triangles

Work under no unit026 with an actual native four-spread and its root \(p\), as in the Hoffman spread theorem. Count \(B_s^{(0)}\) true337s with \(b(p)=s\) and triangle-free negative shore. Let \(U_s^{(0)}\) count true unit135s of the corresponding root value and with triangle-free negative shore. The three earlier physical injections in fact give
\[
 U_0^{(0)}\ge2B_{-1}^{(0)},\qquad
 U_1^{(0)}\ge B_0^{(0)},\qquad
 U_{-1}^{(0)}\ge B_{-1}^{(0)}.
\]
The two direct images \(f=b+1_C\) have negative shore \(N_b\setminus C\). For the second image \(g=-b-1_C-1_D\) at \(b(p)=-1\), the negative sites are exactly \(p\), the ten old zero sites in each of \(C,D\), and the two old positive sites. A negative triangle through \(p\) cannot occur: \(p\) misses the other sites in both cocliques, and the two old positives are nonadjacent. Elsewhere the zero sites in \(C\) and in \(D\) are each independent and the two old positives are nonadjacent, so any such triangle would use one site of each of these three groups. It would be a PZZ triangle in \(b\), forbidden by no unit026. Thus the second image also has no negative triangle. All injections remain the physical inverse maps from the earlier theorem. The three populations on the left are disjoint as their \(p\)-values differ.

For \(T_{135}=\sum_f t_3(f)\) over all true unit135s, each \(t_3(f)\le6\), and it vanishes on the three used populations. Indeed \(e(P_f)\le6\) by the positive pair budget and \(e(N_f)=13+e(P_f)\le19\); the unique cap of each edge then allows at most six negative triangles. This is the earlier 135 edge-budget argument in the [earlier 135 edge-budget argument](../2026-12-21-337-negative-pentagon-135-flags.md). Hence the union price is
\[
 3B_{-1}^{(0)}+B_0^{(0)}+\tfrac16 T_{135}\le U_{135}.
\]
Under global \(\theta=0\), \(B_s^{(0)}=B_s\). No claim that the quartet exists or that the sum violates already known global stocks.

### A reverse bound for the resulting 236

For any three native cocliques meeting pairwise in eight sites, let their three-way intersection have size \(t\). It is independent, and every edge from it ends beyond their union, on \(57-t\) sites. Their \(t\) neighbor sets each have size 14 and intersect pairwise in exactly two sites. Bonferroni gives \(14t-2\binom t2\le57-t\), or \(t^2-16t+57\ge0\), which fails for \(t=6,7,8\). Hence \(t\le5\). In particular no set of six sites belongs to three distinct native cocliques: all three pairwise intersections would necessarily be eight, contrary to the triple bound.

The same three-way intersection also satisfies \(t\ge3\), without the empty-stock assumption. Put \(V=(B\cap C)\setminus A\), \(X=A\setminus(B\cup C)\), and \(W\) outside the three cocliques. There are \(8-t\) vertices in \(V\), each seeing four points of \(X\) and ten of \(W\). The \((8-t)(7-t)\) common-neighbor slots for pairs from \(V\) all lie in \(X\cup W\). At \(t=0\), 32 contacts on six points of \(X\) use at least 70 slots, exceeding 56. At \(t=1\), 28 on seven points already use all 42 slots, while 70 on 56 points of \(W\) still require repeats. At \(t=2\), 24 contacts on eight \(X\)-points use at least 24 slots, leaving at most six for \(W\). Writing \(u=d_V\) there, its 60 contacts on 55 points give at most one point with \(u=0\), by \(\binom u2\ge u-1\) on positive \(u\). For the two central points \(I=A\cap B\cap C\), put \(h=d_I\). Its 28 contacts lie in \(W\), with \(h\le2\), so \(\sum_W hu\ge26\). Yet every one of the 12 nonadjacent pairs in \(I\times V\) has exactly two common neighbors, giving only 24. It remains to exclude \(t=5\). Let \(I\) be the triple intersection; let \(D_1,D_2,D_3\) be the three pair-only sets of size three; and \(W\) the 52 sites outside the union. Let \(h=d_I\) on \(W\), \(u_i=d_{D_i}\), and \(U=u_1+u_2+u_3\). We have \(\sum h=70\) and \(\sum_W \binom{h}{2}=20\). Each double-only set sees 30 points of \(W\) with multiplicity, so \(\sum_W U=90\), while \(\sum_W hU=90\) counts the two common neighbors of each pair from \(I\) and one of the \(D_i\). For \(i\ne j\), \(\sum_W u_i u_j=18\): such pairs share a coclique and are nonadjacent, and their other neighbors outside \(W\) lie in distinct singleton-occupancy sets. Inside a fixed \(D_i\), its three pairs supply six slots; at least one is spent outside \(W\) since its 12 exterior contacts land in the corresponding 11-point singleton-occupancy set. Thus \(\sum_W\binom{U}{2}\le3\cdot5+3\cdot18=69\). But \(\binom{U+2h-4}{2}\ge0\) for every integer value (including negative values). Its sum expands exactly to \(\sum_W\binom{U}{2}-70\), contradiction. The only remaining three-way sizes are \(3\) and \(4\).

For the preceding \((1,8,8)\) triple under \(L=0\), \(v=1_C-1_A-1_B\) is a genuine native unit236. Its seven positive sites lie in \(C\), allowing at most two choices of \(C\) for any prescribed \(v\). For fixed \(v,C\), the indicator sum \(1_A+1_B=1_C-v\) identifies the common point and the union of the exclusive shores. The shores induce a 4-regular bipartite graph: each exclusive site is outside the other Hoffman coclique and misses their common point. This graph is connected, since two components would give second adjacency eigenvalue 4 on an induced subgraph, violating interlacing with the full graph's second eigenvalue 3. Its bipartition therefore uniquely recovers the unordered pair \(\{A,B\}\). Each genuine target can thus serve at most two physical \((1,8,8)\) triples. This is a reverse count, not a claim that such triples must exist.

## A forbidden four-block overlap and the height of a four-point core

These two statements are graph-theoretic: they do not need rank 38, seven-native membership, or an empty shell. Suppose four 22-cocliques meet pairwise in eight, every three meet in four, and their common intersection is empty. Let \(I_i\) consist of the four sites in the three blocks other than \(i\). These four groups are disjoint. There are no double-only sites: each pair's eight positions are already accounted for by two triple cores. Thus there are ten sites \(X_i\) in block \(i\) alone, and 43 exterior sites \(W\). A point of \(I_i\) sees four of \(X_i\) and ten of \(W\): an outsider sees exactly four points of a maximum coclique, while a member sees none.

On \(W\) put \(u_i(w)=|N(w)\cap I_i|\). Then \(\sum u_i=40\). The six unordered pairs in \(I_i\) have twelve common-neighbor slots. The sixteen contacts into ten sites \(X_i\) use at least six of them, so \(\sum {u_i\choose2}\le6\). For \(i\ne j\), all common neighbors of \(I_i,I_j\) lie in \(W\) because their other allowed neighbor groups are different; each pair from \(I_i,I_j\) shares a block and is nonadjacent, so \(\sum u_i u_j=32\). Write \(U=\sum_i u_i\). Thus \(\sum_W U=160\), while \(\sum_W {U\choose2}\le4\cdot6+6\cdot32=216\). The integer minimum at 43 sites is \(31{4\choose2}+12{3\choose2}=222\). This excludes the four blocks.

Consequently if three 22-cocliques \(A,B,C\) meet pairwise in eight with common core \(I\) of size four, no site sees all four core points. Indeed set \(F=1_A+1_B+1_C-1\), of charge 3 and cost 81, and \(b=D_I-F\). The core is independent, \(F=2\) there, \(\|D_I\|^2=21\cdot4+2\cdot4^2=116\), and \(F\cdot D_I=4(14+6)=80\); thus \(b\) has charge 1 and cost 37. A site \(w\) seeing all four necessarily lies outside the old union and has \(b(w)=-3\). Then \(b+d_w\) has charge 2 and cost \(37+23+2(-21+2)=22\), so its negative set is a 22-coclique. The point \(w\) already sees the full four-point quota of each old block, hence no other old member. On the old union the new block contains exactly the twelve double-only sites: on the four core sites the intermediate \(b\) is \(+1\), and on single-only sites it is zero. The resulting four blocks have the forbidden pattern.

## A triangle-free six-vertex Hoffman intersection graph excluded

Here the empty extra original-native339 hypothesis and its \((1,8,8)\) concurrence theorem do enter. Consider a one-intersection graph induced by \(C_4\sqcup K_2\). The four cycle blocks are \(A_0,A_1\) versus \(B_0,B_1\), all cross overlaps one and same-part overlaps eight. The two other blocks \(U,V\) meet in a singleton \(p\), and meet each cycle member in eight. Apply \((1,8,8)\) concurrence to each \(A_i,B_j\) with \(U\) and with \(V\): all four cross singletons lie in \(U\cap V=\{p\}\). Remove \(p\); the two unions of cycle parts are now disjoint. The 21 remaining sites of \(U\) include seven from each cycle member. Within either part the two seven-sets have overlap at most three: the three original blocks meet pairwise in eight, so their triple overlap is at most four, including \(p\). Thus \(U-\{p\}\) contains at least \(11+11=22\) sites, impossible.

More generally, a square with all four one-intersections at the same physical \(p\) has no fifth block meeting all four of its blocks in eight. The case where \(p\) belongs to the fifth block was just counted. If \(p\) does not belong, the two contributions are already disjoint inside it, each of size at least \(8+8-4=12\); this gives \(24>22\). This common-root implication itself is independent of empty-extra339 once the common root and the actual overlap data are given. None of this excludes every six-block graph.

