# 2,022 disjoint pairs of 129s sharing two positive sites, with ordinary squared difference at most 36

Zhang, Yongxian

In the last rank-38 seven-type face (no genuine 018, 026, 024, 228, 230), let a vertex be a genuine charge-one norm-29 field. Join distinct f,g if at least **two sites are positive in both** and ||f−g||²≤36. There is no requirement of identical signed stars or of isolated positives. Every vertex cover has at least **4,043** fields; hence every maximal matching has at least **2,022** edges. This counts distinct field vertices, not distinct difference directions. It does not eliminate the face.

Use the previously certified genuine stock U≥197529, and the signed ordinary 014 count G014≤4 (equivalently 0,1,2 ordinary unoriented lines); the absolute true-129 positive shore is a matching on nine sites in this face. For the shell classification and stock, see the genuine-129 global-stock theorem; the Fano cap is the original-site Fano-four theorem for no024/no230. One can drop the latter cap and use the weaker direct nonedge polynomial at cutoff 80, still obtaining a positive result.

Let S be the complement of a vertex cover, of size |S|=U−c. Every two members of S with a fixed positive pair P have ordinary squared distance d≥38, an even integer. We count all 36 unordered positive pairs of each individual field.

### Nonadjacent positive pairs, with an actual 014 exception

For a nonedge P={p,q}, center v=f+1/9 in the 44-dimensional −4 eigenspace. Its square is 250/9. At p,q its prescribed entries are 10/9,10/9. The numerator Q=27I−9A+J of 63 times the projector has principal block with diagonal 28 and off-diagonal 1 there. Removing these two independent evaluations leaves a sphere in dimension 42, of squared radius s=250/9−63·2·(10/9)²/29=650/29. Its normalized pair products are 1−d/(2s).

The neutral field w=f+g−D_P is −1 at both p,q and has squared norm 94−d: ||f+g||²=116−d, ||D_P||²=50 and (f+g)·D_P=36. Thus w is nonzero and d≤80 by the neutral floor 14. At d=80, w is a signed-unit 014 with p,q both in its seven-site negative shore. For fixed signed w, P and f there is only one possible g, namely w+D_P−f.

For dimension 42 form the polynomial in d
\[
 H(d)=(38-d)(50-d)(52-d)(78-d)/a_0,
\]
where a_0 is the degree-zero term on expressing the numerator in normalized real spherical zonal polynomials in x=1−d/(2s). The verifier confirms exactly that a_0>0 and every other coefficient is nonnegative, so the standard spherical harmonic addition theorem yields Σ_{f,g}H(d(f,g))≥n² for a nonedge bin of size n. Each term for distinct pairs of even distance from 38 to 78 is nonpositive (50 and 52 are consecutive evens). The diagonal price is H(0)=9312768927/5621764<1657. The sole remaining value H(80)=72051422751/4750390580<16 is positive. Let b_P count signed ordinary 014s with both p,q negative. Ordered d80 pairs in the bin number at most n b_P by the fixed-(P,f,w) inverse above. Dividing by n when n>0 and rounding only the actual integer n gives n≤1656+16b_P; this also holds for n=0. Each signed 014 pays at most C(7,2)=21 positive-pair keys, so on the 4158 nonedges
\[
 \sum_{P\text{ nonedge}} |S_P| \le 4158\cdot1656+16\cdot21\cdot4=6886992 .
\]
This is a sum over the actual P and actual whole-graph 014 stock, not multiplication of a maximal cost for every P.

### Adjacent positive pairs: true reflection and missing partners

Let P be an edge and write D=D_p+D_q. Its unique third triangle vertex c0 is not positive in any field of this bin. The affine reflection f′=D−f is integral charge one of norm 29 and +1 at p,q. As in the physical positive-shore argument, a raw charge-one norm-29 field cannot have a negative double on this face: adding its station would give raw charge two of norm ≤28, which either is below the floor or is a missing 228 (a double at cost 28 reduces to charge one ≤15 or charge three ≤31, both impossible). Hence f(c0)=−1 (otherwise f′(c0)=−2); the cap is unchanged. Private neighbors of the two roots in f have values −1/0 by the positive matching, so their reflected values are −1/0. Outside the closed neighborhoods signs are reversed. Thus f′ is a true 129. Reflection is an involution without fixed fields because ||f−D/2||²=29−18+9=20, not zero.

The centered vectors u=f−D/2 have charge zero, squared norm 20 and vanish at p,q,c0. Those three evaluations are independent since Q on the triangle is 36I−8J, which is invertible. Thus the u lie in dimension at most 41 and f′ corresponds to −u. Consider the reflection pairs with both endpoints in S_P (a complete line). Between distinct such lines both signs of each vector occur, so every cross distance 40±2〈u,v〉 is ≥38. In particular |〈u,v〉|≤1. For m complete lines select one representative from each. Their Gram has trace 20m, rank at most 41, and trace of its square at most 400m+m(m−1). Cauchy on its nonnegative eigenvalues gives 400m²≤41[400m+m(m−1)], hence m≤floor(41·399/359)=45. There are at most 90 complete-line fields per edge. Every unpaired f in S_P maps injectively to the excluded partner f′ in this same bin. Each excluded field has at most four positive edges; on summing,
\[
 \sum_{P\text{ edge}} |S_P|\le 693\cdot90+4c.
\]

Finally 36(U−c)=Σ_P |S_P| ≤6886992+62370+4c; hence c≥ceil((36·197529−6886992−62370)/40)=4043. The endpoints of a maximal matching cover the graph. The accompanying standard-library verifier checks both the quartic expansion and the final arithmetic; it also verifies a weaker antipode-free version using a nonnegative cubic zonal price. These results do not assert any simultaneous compatibility with the different ≤40 near-star matching.

Independent exact replay: a separate rational JavaScript polynomial-coefficient elimination reproduced the positive zonal expansions for both quartics and the cubic, all three diagonal caps, the d=80 surcharge, and the 4,043 cover bound. The reflection argument and scope were checked independently.
