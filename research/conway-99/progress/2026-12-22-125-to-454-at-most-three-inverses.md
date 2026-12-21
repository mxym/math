# A 125-to-454 field has at most three saturated inverse fields

Zhang, Yongxian

Let \(A_G\) be the adjacency matrix of an \(\operatorname{SRG}(99,14,1,2)\), let \(d_x=3e_x-A_Ge_x\) be its station vector, and put \(D_U=\sum_{x\in U}d_x\). For a field \(b\) of charge \(c\), use
\[
\sum b=-11c,\qquad A_Gb=-4b-2c\mathbf1,\qquad \langle d_x,b\rangle=7b(x)+2c .
\]
A unit field has all coordinates in \(\{-1,0,1\}\). In charge \(c\ge0\) the norm excess over \(11c\) is \(\sum_y b(y)(b(y)+1)\).

**Claim.** Let \(a\) be a true unit field of charge one and squared norm 25 whose positive graph is \(2K_2+3K_1\). Write \(X\) for its four matched positives and \(S\) for its three isolated positives. For the actual field
\[
w=2a-D_{S\cup X}-\mathbf1
\]
there are at most **three** inverse fields \(a\) of this type. The proof uses the previously published eight-site binary lemma ([proof and verifier](https://github.com/mxym/math/commit/80c9039ea4a30c4e97a983388df768eec88efdfe)). It does **not** require absence of raw230, a 125 population estimate, or an assumption about the two positive sites of \(w\).

## Recovering the isolates and four marked sets

At an \(a\)-negative site, the eigenvector equation gives \(d_N=d_P-2\), so \(d_P\ge2\). The three old isolated positives give \(w=-2\); the four old matched positives give \(w=-1\). At all other sites \(y\), \(w(y)=2a(y)+d_{S\cup X}(y)-1\ge-1\), by the old-negative inequality or the old-zero value. Thus \(w\) reads \(S\) exactly. The seven-station sum has norm-square 217, pairing 63 with \(a\), and sum \(-77\), so \(w\) has charge four and squared norm \(100+217+99-252+44-154=54\).

Suppose four inverse fields \(a_i\) exist, and write their matched sets \(X_i\), \(i=1,2,3,4\). From the common \(w\),
\[
2(a_i-a_j)=D_{X_i}-D_{X_j}.
\]
The binary lemma gives disjoint and anticomplete \(X_i,X_j\): their symmetric difference is a nonzero even-station support of size at most eight, and at size eight its induced graph is \(4K_2\). Each \(D_{X_i}-a_i\) has charge three and norm \(88+25-72=41\); the four marked signs \(+1\) spend all its excess eight, so it is a true unit 341. In particular exterior degrees into \(X_i\) are at most two, because otherwise \(D_{X_i}-a_i\) has a value at most \(-2\).

Outside \(X_*=\bigcup_iX_i\) the four degrees \(d_{X_i}\) have the same parity, by the even-station differences. For a fixed group \(X_i\), its exterior incidence count is 52. The exterior sum of \(\binom{d_{X_i}}{2}\) is \(2+4\cdot2=10\), from its two edges and four nonedges; there are no internal witnesses in the four matching groups. Thus 32 exterior sites form a set \(O\) meeting every group once, and there are ten double-contact sites for each group. For \(i\ne j\) the sixteen nonadjacent cross-pairs between \(X_i,X_j\) contribute a total of 32 common neighbors with multiplicity. The sites in \(O\) already spend all 32. Hence the sets \(E_i\) of ten double-contact sites are disjoint, and every member of \(E_i\) misses all other groups. There are eleven remaining exterior sites \(Z\), blind to \(X_*\).

At \(y\in E_i\), \(a_i(y)\) is one less than each \(a_j(y)\) for \(j\ne i\), so is \(-1\) while the other fields are zero. All fields coincide on \(O\cup Z\). Each has eighteen negative sites, so their common negative set \(K\subset O\cup Z\) has size eight, and
\[
a_i=\mathbf1_{S\cup X_i}-\mathbf1_{K\cup E_i}.
\]

## Two incidence sums force the four \(E_i\) independent

The vectors
\[
(A_G+4I)(\mathbf1_{X_i}-\mathbf1_{E_i})
\]
are identical. At \(y\in E_i\), comparing \(i\) with \(j\ne i\) gives \(d_{E_j}(y)=2+d_{E_i}(y)\). There are two neighbors in \(X_i\), and the degree in the union of the \(E_j\) is \(6+4d_{E_i}(y)\), so \(d_{E_i}(y)\le1\). The cross edge count between \(E_i,E_j\) is \(20+2e(E_i)=20+2e(E_j)\), making \(e=e(E_i)\) independent of \(i\). At each \(y\in O\cup Z\), the same field comparison gives a common value \(r_y=d_{E_i}(y)\) independent of \(i\).

Counting all neighbors from the ten sites of \(E_i\), the contacts to \(X_*\), to its own group, and to the three other groups are \(20,\ 2e,\ 3(20+2e)\), respectively. Thus
\[
\sum_{O\cup Z}r_y=60-8e .
\]
The 100 cross pairs in \(E_i\times E_j\) have \(200-(20+2e)=180-2e\) common neighbors with multiplicity. Witnesses in \(X_*\) contribute zero. The witnesses in \(E_i\) and \(E_j\) contribute \(6e\) each because \(\sum d_{E_i}(2+d_{E_i})=6e\). Each other \(E_k\) contributes \(\sum_{y\in E_k}(2+d_{E_k}(y))^2=40+10e\). Therefore
\[
\sum_{O\cup Z}r_y^2=100-34e .
\]
Since \(r_y^2\ge r_y\), \(e\ge2\) is impossible. If \(e=1\), integrality gives \(r_y^2\ge3r_y-2\); over 43 sites this gives a square sum at least \(3\cdot52-2\cdot43=70>66\). Thus \(e=0\).

## The root with only one neighbor in each \(E_i\) cannot serve the five roots

Each exterior site has \(4r_y\le14\), so \(r_y\in\{0,1,2,3\}\). Let \(n_t\) count the exterior sites with \(r_y=t\). From \(\sum n_t=43,\ \sum t n_t=60,\ \sum t^2 n_t=100\) we get \(n_0=3-n_3\).

For any of the four unit 125 fields the positive-to-negative edge count is \(6\cdot7+2\cdot2=46\). Its 18 negatives satisfy \(d_N=d_P-2\), so the negative shore has exactly \((46-36)/2=5\) edges. Since \(E_i\) is independent,
\[
e(K)+\sum_{y\in K}r_y=5 .
\]
The eight sites of \(K\) have sum at least \(8-n_0=5+n_3\). Hence \(n_3=0\), \(K\) is independent, all three zero-\(r\) sites lie in \(K\), and the other five form \(K_1=\{y\in K:r_y=1\}\).

Compare the above four vectors at a site \(x\in X_i\). Every \(j\ne i\) contribution is zero, while the \(i\)-contribution is \(1-d_{E_i}(x)+4\), so \(d_{E_i}(x)=5\). As an \(a_i\)-matched positive, \(x\) has negative degree seven, giving \(d_K(x)=2\). There are thus 32 contacts between \(K\) and \(X_*\). An exterior site in \(O\) contributes four, and a blind site zero, so \(K\subset O\). For \(y\in K\), its negative degree in \(a_i\) is \(r_y\), its positive degree is \(r_y+2\), and it sees one \(X_i\) vertex. Consequently \(d_S(y)=1+r_y\), and the \(K\)–\(S\) edge total is 13. Every \(s\in S\) has negative degree six, so \(d_K(s)+r_s=6\) and \(\sum_{s\in S}r_s=5\). With \(n_3=0\), the three root degrees must be \((1,2,2)\).

For \(y\in E_i\), its negative degree in \(a_i\) is \(d_K(y)\) and its positive degree is \(2+d_S(y)\). Therefore \(d_K(y)=d_S(y)\), and every such \(K\)-neighbor belongs to \(K_1\). Each \(u\in K_1\) sees exactly two of the three \(S\) roots, so its total number of common-neighbor incidences with those roots is \(\lambda+\lambda+\mu=4\). It has one neighbor in each of the four \(E_i\); each such neighbor sees at least one \(S\) root because \(d_K=d_S\). The four distinct witnesses exhaust its entire common-neighbor budget with \(S\). If an \(E_i\) site saw two or more \(S\) roots, it would have a \(K_1\)-neighbor, which would then spend at least five, impossible. Thus every \(E_i\) site sees at most one \(S\)-root and at most one \(K_1\)-site.

Take the root \(s\in S\) with \(r_s=1\). Its four neighbors in the four \(E_i\) yield at most four common-neighbor incidences with \(K_1\). But for every one of the five vertices of \(K_1\), all its common neighbors with \(S\), including those with this \(s\), have already been accounted for in the \(E_i\). Each of the five must supply at least one incidence for \(s\), a contradiction.

Thus four inverse fields are impossible. If there were more than four, choosing four would give the same contradiction. In particular \(m\) actual oriented charge-one squared-norm-25 fields with two positive edges give at least \(\lceil m/3\rceil\) distinct actual 454 images. This is an inverse-capacity result, not an exclusion or a scalar interval improvement on its own.

