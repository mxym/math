# Native Hoffman intersections of 337 and a priced byway to true 135

Zhang, Yongxian

Work on the rank-38 six-type face \(\{016,020,125,127,226,337\}\). An independent 22-set \(C\) is a Hoffman set: every exterior vertex has exactly four neighbors in \(C\), and \(-1_C\) is charge two and norm22. Call it native if its centered 7-residue is zero. All counts below are physical, with charge-\(+3\) 337s and charge-\(+1\) true135s counted in those orientations. There is no assumption about the negative triangles of 337 unless explicitly said.

**Five types.** For every such \(C\) and true337 \(b\), with positive pair \(P\) and negative shore \(N\),
\[
 (|C\cap P|,|C\cap N|)\in\{(0,5),(0,12),(1,6),(2,7),(2,0)\}.
\]
For each \(p\in C\), the field \(h_p=d_p-1_C\) is native charge three of cost39 and has a positive double at \(p\). In fact its cost is \(23+22+2(-7+4)=39\); \(C\) being independent, all other entries are zero or negative single. Its center \(u_p=h_p+\mathbf1/3\) belongs to \(Y_{28}\). Let \(x=b+\mathbf1/3\) have squared norm 26 and \(S=\sum_{i\in C} b_i\). The angle is an integer height
\[
 \frac{x\cdot u_p}{7}=b_p-\frac{S+5}{7}.
\]
Cauchy bounds the absolute integer height by three; absolute height three would give a nonzero centered \(K'\)-vector of norm \(26+28-42=12\) after translating by the appropriate sign of \(u_p\), below the minimum 14. Absolute height two on this face is excluded: a positive angle would give a neutral norm-26 field \(b-h_p\), forbidden by no026 and no121, while the negative angle would give a true337 \(b'=-\mathbf1-b-h_p\) with \(b'_p\le-2\). Thus every height is \(0,\pm1\). In particular \(S\equiv2\bmod7\), so \(S=-19,-12,-5,\) or \(2\). The first value would force all 22 sites to be negative (as its common offset is \(-2\)), a contradiction; \(-12\) forbids positive sites, \(-5\) permits 0, 1, or 2, and \(2\) requires exactly both positives and no negative. These are precisely the five stated types.

**The twelve-negative bridge.** If the second type occurs, \(f=b+1_C\) is a true unit135 of charge one and norm \(37+22-24=35\), since \(C\) avoids the old positives. Its residue agrees with the old field after accounting for the changed charge because \(C\) is native. Conversely at a true unit135 choose any native Hoffman \(C\) containing ten of its twelve positive sites and twelve of its 64 zero sites. Then \(b=f-1_C\) is genuine337 of cost \(35+22-20=37\); it has exactly twelve negative sites and no positive site on \(C\). Thus the maps are exact on physical flags.

For two distinct native Hoffman sets \(C,C'\) the neutral difference \(1_C-1_{C'}\) has squared norm \(2r\), where \(r=22-|C\cap C'|\). The 7-residue of the difference is zero, so \(2r\) is a multiple of fourteen (native dual vectors have even norm in the metric divided by seven). Since \(1\le r\le22\) and the native norm-14 shell is empty, \(r\) is 14 or 21. Hence \(|C\cap C'|\le8\). If both give flags over one \(f\), their two ten-subsets of its twelve positives already intersect in at least eight, so they intersect in exactly eight and their two twelve-subsets of its zero shore are disjoint. The 64 zeros allow at most \(\lfloor64/12\rfloor=5\) such flags per \(f\). The argument gives a preliminary price of five; the sharper upper bound of two is proved below. This is an upper price for the flag count, not a lower bound on the existence of a twelve-negative intersection.

## Conditional ways to force the bridge

If a finite weighted family of native Hoffman sets with positive weights covers every original vertex with the same total weight, then each \(b\) meets some member in exactly twelve negatives. Indeed, normalized over that family, the mean of \(S\) is \((22/99)\sum_i b_i=-22/3\). If \(p_{12}\) is the weight fraction of the twelve-negative type and \(p_0\) of the type containing both positives but no negative, the five-type list gives mean \(-5-7p_{12}+7p_0\), whence \(p_{12}-p_0=1/3\). For example, if such a family consisted of \(H_0\) equally weighted sets, all \(b\) together would give at least \(H_0N_{337}/3\) flags, against the inverse cap \(2N_{135}^{\rm unit}\) proved below.

For a fixed native \(C\), if no 337 in the graph meets \(C\) in twelve negatives, every \(S\) equals \(-5\) or \(2\). If a 337 prism switch \(b'=D_T+D_U-b\) on two opposite triangular prism faces actually applies, the two \(C\)-sums add to \(7(|C\cap T|+|C\cap U|)-24\). Since a Hoffman set meets each face at most once, the five-type list then forces sum \(-10\), and \(C\) must meet **both** faces. This is a conditional obstruction to avoiding the bridge; neither a uniform covering family nor a prism switch missing one face of \(C\) has been assumed or proved to exist.

## Native N=12 Hoffman transfer: at most two physical preimages

Work with the original-native 22-cocliques of a rank-38 hypothetical Conway graph. Distinct such cocliques meet in one or eight, as in the original five-type transfer. No condition on the total number of these cocliques, no four-spread assumption, and no empty-native339 assumption is used.

An N=12 transfer starts with a true337 \(b\), a native \(C\) containing twelve negative and no positive sites of \(b\), and gives the actual unit135 \(f=b+1_C\). Each inverse coclique must contain exactly ten of the twelve positive sites of \(f\), all its twelve other sites being \(f\)-zeros. These conditions also suffice: \(f-1_C\) is a charge-three norm-37 field, or directly a true337 by its signs and charge. It is recovered uniquely once \(C\) is known.

Suppose \(C,D\) are distinct inverses of one \(f\). Their two ten-point positive subsets intersect in at least eight, so the intersection size of the two cocliques is exactly eight, all of it positive in \(f\). Thus their omitted pairs of positive sites are disjoint, and their twelve chosen zero sites are disjoint. If there were three inverses, all three omitted pairs would be pairwise disjoint. Six positive sites would then belong to every inverse. This contradicts the [exact three-Hoffman theorem](2026-12-21-native339-empty-Hoffman-four-six/README.md#a-reverse-bound-for-the-resulting-236), under which three cocliques meeting pairwise in eight have a triple intersection of size 3 or 4. Hence the full physical inverse price is **two**, improving the earlier five.

In the two-inverse case both original 337s have the same 23 negatives of \(f\) and have disjoint twelve-point further negative sets. Their positive pairs are disjoint, and a positive in either is zero in the other (it lies in the other inverse coclique). Hence their ordinary dot product is 23. Their exchange is the independent-shore native unit028 direction \(1_C-1_D\) (with the orientation chosen to agree with the crossing).

If true026 is absent, the \(f\)-positive graph in a two-inverse case is eight isolated positives plus a **matching** between the two omitted positive pairs. Indeed every edge must cross those pairs by the independence of \(C,D\). A degree-two positive on one pair would be a shared zero neighbor of the other pair in the 337 for which that other pair is positive, which forces 026. Every matching edge has its physical triangle cap in the negative shore of \(f\): in the \(337\) where precisely one endpoint is positive, the other endpoint is zero. A zero cap of \(f\) would have to be in the subtracted coclique to avoid a forbidden PZZ triangle there, but that coclique already contains the zero endpoint of this edge and is independent. A positive cap is impossible in a matching. Thus the optional edges are isolated negative-capped edges.

Finally, let \(I=C\cap D\) be the eight isolated positive sites, \(O=V\setminus(C\cup D)\) the 63 exterior sites, and \(N\subset O\) the 23 negatives of \(f\). At \(y\in O\) put \(h(y)=|N_\Gamma(y)\cap I|\). The positive row at each \(x\in I\) has six negative neighbors and all its neighbors lie in \(O\). It gives \(\sum_{N}h=48\) and \(\sum_{O\setminus N}h=64\), while common-neighbor counts for pairs of \(I\) give a total \(\sum_O\binom h2=56\). Hence the exact defect is
\[
 \sum_{y\in N}\frac{(h(y)-2)(h(y)-3)}2+
 \sum_{y\in O\setminus N}\frac{(h(y)-1)(h(y)-2)}2=5.
\]
These terms are nonnegative at integral heights. This is a further necessary profile condition, not an exclusion of the two-inverse case.

Let \(A\) be the total number of actual \(N12\) flags over a family of original-native 22-cocliques. The number of distinct actual unit135 images is at least \(\lceil A/2\rceil\). The same holds with the images restricted to triangle-free negatives if all sources have \(\theta=0\), since each image's negative shore is a subset of the old negative shore. No fixed-extension average is used.
